# All services/functions related to films

from datetime import datetime
from utils.helper import validate_date
import json

from models.film_model import Film
from storage.store_service import append_and_store_films
from storage.store_service import get_films_from_json
from storage.store_service import get_all_persisted_films
from storage.store_service import store_films
from storage.store_service import get_films_from_json, get_all_persisted_films
from services import import_export_service, search_filter_service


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
    film = Film(
        title=input("Title: "),
        date_of_release=_read_date("Date of release (dd.mm.yyyy): "),
        genre=input("Genre: "),
        rating=_read_rating(),
        description=input("Description: "),
        actors=[
            actor.strip()
            for actor in input("Actors (comma-separated): ").split(",")
            if actor.strip()
        ],
        watch_date=_read_date("Watch date (dd.mm.yyyy): "),
    )
    append_and_store_films(film.to_dict())
    print("Film saved.")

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
        rating_text = input("Rating (1-10): ").strip()
        try:
            rating = int(rating_text)
        except ValueError:
            print("Please enter a whole number from 1 to 10.")
            continue

        if not 1 <= rating <= 10:
            print("Rating must be between 1 and 10.")
            continue
        return rating

def get_all_films():
    films = get_all_persisted_films()

    if not films:
        print("No films found.")
        return

    print("------------------------------------------------------------------------------")
    print("Films:")

    for film in films:
        print(f"Title: {film['title']}")
        print(f"Release date: {film['dateOfRelease']}")
        print(f"Genre: {film['genre']}")
        print(f"Rating: {film['rating']}")
        print(f"Description: {film['description']}")
        print(f"Actors: {', '.join(film['actors'])}")
        print(f"Watch date: {film['watchdate']}")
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
    print(f"Rating \"{film.title}\" (current rating: {film.rating})")
    film.rating = _read_rating()
    film.watch_date = _read_watch_date()

    if _save_films(films):
        print(f"\"{film.title}\" rated {film.rating}/10, watched on {film.watch_date}.")

#Jonathan  Engel
def _read_watch_date():
    while True:
        date_text = _read_date("Watch date (dd.mm.yyyy): ")

        if datetime.strptime(date_text, "%d.%m.%Y") > datetime.now():
            print("The watch date cannot be in the future.")
            continue
        return date_text
#Jonathan  Engel
# loads all persisted films as Film objects, returns None if the file is not valid
def _load_films():
    try:
        films = get_all_persisted_films()

        if not isinstance(films, list):
            raise TypeError("expected a list of films")
        return [Film.from_dict(film) for film in films]

    except (json.JSONDecodeError, KeyError, TypeError, PermissionError, ValueError) as error:
        print(f"The films could not be read: {error}")
        return None
#Jonathan  Engel
# writes all films back to the JSON file, returns True if it worked
def _save_films(films):
    try:
        store_films([film.to_dict() for film in films])
        return True
    except OSError as error:
        print(f"The films could not be saved: {error}")
        return False
#Jonathan  Engel
# shows all films numbered and lets the user pick one, returns the index
def _select_film(films, action):
    if not films:
        print("There are no films yet. Use \"new_film\" or \"import_file\" first.")
        return None

    for number, film in enumerate(films, start=1):
        print(f"{number}. {film.title} ({film.date_of_release}) - Rating: {film.rating}")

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
    updated_film = Film(
        title=_read_title_or_keep(old_film.title, films, index),
        date_of_release=_read_date_or_keep("Date of release (dd.mm.yyyy)", old_film.date_of_release),
        genre=_read_text_or_keep("Genre", old_film.genre),
        rating=old_film.rating,
        description=_read_text_or_keep("Description", old_film.description),
        actors=_read_actors_or_keep(old_film.actors),
        watch_date=old_film.watch_date,
    )

    print("\nPreview:")
    _print_film(updated_film)
    if not _confirm("Save changes?"):
        print("Changes discarded.")
        return

    films[index] = updated_film
    if _save_films(films):
        print(f"\"{updated_film.title}\" has been updated.")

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
            if number != index and film.title.lower() == title.lower():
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
    print(f"Titel: {film.title}")
    print(f"Date of release: {film.date_of_release}")
    print(f"Genre: {film.genre}")
    print(f"Rating: {film.rating}")
    print(f"Description: {film.description}")
    print(f"Actors: {', '.join(film.actors)}")
    print(f"Watch date: {film.watch_date}")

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
    if not _confirm(f"Really delete \"{film.title}\"?"):
        print("Deletion cancelled.")
        return

    films.pop(index)
    if _save_films(films):
        print(f"\"{film.title}\" has been deleted.")

