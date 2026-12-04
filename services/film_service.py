# All services/functions related to films

import json
from datetime import datetime

from services import import_export_service, search_filter_service
from storage.store_service import (
    append_and_store_films,
    get_all_persisted_films,
    store_films,
)
from utils.film_validation import validate_film
from utils.helper import validate_date


ACTIONS = {
    "new_film": "Add a film to your collection.",
    "get_all_films": "Display saved films.",
    "rate_film": "Rate a film and record when you watched it.",
    "update_film": "Edit the details of an existing film.",
    "delete_film": "Delete a film from your collection.",
    "import_file": "Import films from a JSON file.",
    "export_films": "Export your collection to JSON or PDF.",
    "search_filter_sort_movie": (
        "Search, sort by rating, or browse top, lowest-rated, and unrated films."
    ),
    "help": "Show this command list.",
    "end": "Exit the program.",
}


def import_file():
    return import_export_service.import_file()


def export_films():
    return import_export_service.export_films()


def search_filter_sort_movie():
    return search_filter_service.search_filter_sort_movie()


# writes a new film to the JSON file
# Léon ALbert
def new_film():
    film = {
        "title": _read_required_text("Title: "),
        "dateOfRelease": _read_date("Date of release (dd.mm.yyyy): "),
        "genre": _read_required_text("Genre: "),
        "rating": _read_rating(),
        "description": input("Description: "),
        "actors": [
            actor.strip()
            for actor in input("Actors (comma-separated): ").split(",")
            if actor.strip()
        ],
        "watchdate": _read_watch_date(),
    }
    validate_film(film)
    append_and_store_films(film)
    print("Film saved.")


def _read_required_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Please enter a value.")


# Léon ALbert
def _read_date(prompt):
    while True:
        date_text = input(prompt)

        if validate_date(date_text):
            return date_text
        else:
            print("Please enter a valid date in dd.mm.yyyy format.")

# Léon ALbert
def _read_rating():
    while True:
        rating_text = input("Rating (1-10, press Enter to skip): ").strip()
        if rating_text == "":
            return None

        try:
            rating = int(rating_text)
        except ValueError:
            print("Please enter a whole number from 1 to 10.")
            continue

        if not 1 <= rating <= 10:
            print("Rating must be between 1 and 10.")
            continue
        return rating


def _format_rating(rating):
    return "Not rated" if rating is None else rating


def _format_watch_date(watch_date):
    return "Not watched" if watch_date is None else watch_date


def get_all_films():
    films = _load_films()

    if films is None:
        return
    if not films:
        print("No films found.")
        return

    print("------------------------------------------------------------------------------")
    print("Films:")

    for film in films:
        print(f"Title: {film['title']}")
        print(f"Release date: {film['dateOfRelease']}")
        print(f"Genre: {film['genre']}")
        print(f"Rating: {_format_rating(film['rating'])}")
        print(f"Description: {film['description']}")
        print(f"Actors: {', '.join(film['actors'])}")
        print(f"Watch date: {_format_watch_date(film['watchdate'])}")
        print("------------------------------------------------------------------------------")

#Jonathan  Engel
# rates a film and stores the rating together with the watch date
def rate_film():
    films = _load_films()
    if films is None:
        return
    index = _select_film(films, "rate")
    if index is None:
        return

    film = films[index]
    print(
        f"Rating \"{film['title']}\" "
        f"(current rating: {_format_rating(film['rating'])})"
    )
    film["rating"] = _read_rating()
    film["watchdate"] = _read_watch_date()

    if _save_films(films):
        rating_status = (
            "has no rating"
            if film["rating"] is None
            else f"rated {film['rating']}/10"
        )
        watch_date_status = (
            "watch date not recorded"
            if film["watchdate"] is None
            else f"watched on {film['watchdate']}"
        )
        print(
            f"\"{film['title']}\" {rating_status}; {watch_date_status}."
        )

#Jonathan  Engel
def _read_watch_date():
    while True:
        date_text = input(
            "Watch date (dd.mm.yyyy, press Enter to skip): "
        ).strip()
        if date_text == "":
            return None

        if not validate_date(date_text):
            print("Please enter a valid date in dd.mm.yyyy format.")
            continue

        if datetime.strptime(date_text, "%d.%m.%Y") > datetime.now():
            print("The watch date cannot be in the future.")
            continue
        return date_text
#Jonathan  Engel
# Loads and validates the persisted list of film dictionaries.
def _load_films():
    try:
        return get_all_persisted_films()

    except (json.JSONDecodeError, KeyError, TypeError, PermissionError, ValueError) as error:
        print(f"The films could not be read: {error}")
        return None


def _save_films(films):
    try:
        for film in films:
            validate_film(film)
        store_films(films)
        return True
    except (OSError, ValueError) as error:
        print(f"The films could not be saved: {error}")
        return False


#Jonathan  Engel
# shows all films numbered and lets the user pick one, returns the index
def _select_film(films, action):
    if not films:
        print("There are no films yet. Use \"new_film\" or \"import_file\" first.")
        return None

    for number, film in enumerate(films, start=1):
        print(
            f"{number}. {film['title']} ({film['dateOfRelease']}) "
            f"- Rating: {_format_rating(film['rating'])}"
        )

    while True:
        choice = input(f"Number of the film to {action} (or \"q\" to cancel): ").strip()

        if choice.lower() == "q":
            print("Cancelled.")
            return None
        if not choice.isdigit() or not 1 <= int(choice) <= len(films):
            print(f"Please enter a number from 1 to {len(films)}.")
            continue
        return int(choice) - 1
#Jonathan  Engel
# asks a yes/no question, only "y" counts as yes
def _confirm(question):
    answer = input(f"{question} (y/n): ").strip().lower()
    return answer == "y"

#Jonathan  Engel
# changes the data of an existing film, rating and watch date are changed by rate_film
def update_film():
    films = _load_films()
    if films is None:
        return
    index = _select_film(films, "update")
    if index is None:
        return

    old_film = films[index]
    print("Press Enter to keep the value shown in [brackets].")
    updated_film = old_film.copy()
    updated_film.update(
        {
            "title": _read_title_or_keep(old_film["title"], films, index),
            "dateOfRelease": _read_date_or_keep(
                "Date of release (dd.mm.yyyy)", old_film["dateOfRelease"]
            ),
            "genre": _read_text_or_keep("Genre", old_film["genre"]),
            "description": _read_text_or_keep(
                "Description", old_film["description"]
            ),
            "actors": _read_actors_or_keep(old_film["actors"]),
        }
    )

    print("\nPreview:")
    _print_film(updated_film)
    if not _confirm("Save changes?"):
        print("Changes discarded.")
        return

    films[index] = updated_film
    if _save_films(films):
        print(f"\"{updated_film['title']}\" has been updated.")

#Jonathan  Engel
def _read_text_or_keep(prompt, current):
    text = input(f"{prompt} [{current}]: ").strip()

    if text == "":
        return current
    return text
#Jonathan  Engel
# the title must not be used by another film in the list
def _read_title_or_keep(current, films, index):
    while True:
        title = _read_text_or_keep("Titel", current)
        duplicate = False

        for number, film in enumerate(films):
            if number != index and film["title"].lower() == title.lower():
                duplicate = True

        if duplicate:
            print(f"A film called \"{title}\" already exists.")
            continue
        return title
#Jonathan  Engel
def _read_date_or_keep(prompt, current):
    while True:
        date_text = input(f"{prompt} [{current}]: ").strip()

        if date_text == "":
            return current
        if validate_date(date_text):
            return date_text
        else:
            print("Please enter a valid date in dd.mm.yyyy format.")
#Jonathan  Engel
def _read_actors_or_keep(current):
    actors_text = input(f"Actors (comma-separated) [{', '.join(current)}]: ").strip()

    if actors_text == "":
        return current
    return [actor.strip() for actor in actors_text.split(",") if actor.strip()]

def _print_film(film):
    print(f"Titel: {film['title']}")
    print(f"Date of release: {film['dateOfRelease']}")
    print(f"Genre: {film['genre']}")
    print(f"Rating: {_format_rating(film['rating'])}")
    print(f"Description: {film['description']}")
    print(f"Actors: {', '.join(film['actors'])}")
    print(f"Watch date: {_format_watch_date(film['watchdate'])}")

#Jonathan  Engel
# removes a film from the list after the user confirmed it
def delete_film():
    films = _load_films()
    if films is None:
        return
    index = _select_film(films, "delete")
    if index is None:
        return

    film = films[index]
    if not _confirm(f"Really delete \"{film['title']}\"?"):
        print("Deletion cancelled.")
        return

    films.pop(index)
    if _save_films(films):
        print(f"\"{film['title']}\" has been deleted.")
