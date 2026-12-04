import json
from pathlib import Path

from utils.film_validation import validate_film

FILMS_FILE = Path(__file__).resolve().with_name("films.json")


# get films from the defined persistent JSON-file
# Leonid Kaup
def get_all_persisted_films():
    films = get_films_from_json(FILMS_FILE)
    if not isinstance(films, list):
        raise TypeError("films must be a list")
    for film in films:
        validate_film(film)
    return films

#Leonid Kaup / Léon Albert
# get films from a json file in general
def get_films_from_json(file):                                                      
    if not file.exists():
        return []
    with file.open("r", encoding="utf-8") as file:
            films = json.load(file)
    return films

# Leonid Kaup
# Read persisted films, Append to current list and Store films in persistent JSON-file
def append_and_store_films(films):
    persisted_films = get_all_persisted_films()
    persisted_films.append(films)
    store_films(persisted_films)

# Leonid Kaup
# Store input list of this function in json
def store_films(films):
    if films is None:
        print("An error occured while persiting the films to json. No action taken")
        return

    if not isinstance(films, list):
        raise TypeError("films must be a list")
    for film in films:
        validate_film(film)

    with FILMS_FILE.open("w", encoding="utf-8") as file:
        json.dump(films, file, indent=2, ensure_ascii=False)
        file.write("\n")

#Léon Albert
# Check if the JSON file exists
def json_exists():
    if not FILMS_FILE.is_file():
        print(
            "\nNo film collection was found yet.\n"
            "You can add your first film or import a collection from a JSON file."
        )
        return False

    try:
        get_all_persisted_films()
    except (json.JSONDecodeError, TypeError, ValueError) as error:
        print(
            "The persistent JSON data is invalid or corrupted "
            f"({error}). Please correct it manually or delete the file to reset it."
        )
        exit()
        
    return True
