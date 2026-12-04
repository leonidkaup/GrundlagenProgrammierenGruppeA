from typing import Any

from utils.helper import validate_date, validate_list


FILM_FIELDS = {
    "title",
    "dateOfRelease",
    "genre",
    "rating",
    "description",
    "actors",
    "watchdate",
}


def validate_film(data: Any):
    if not isinstance(data, dict):
        raise ValueError(f"Expected a film dictionary, got {type(data).__name__}")

    if set(data) != FILM_FIELDS:
        raise ValueError(
            f"Expected film fields {FILM_FIELDS}, got {set(data)}"
        )

    if type(data["title"]) is not str or not data["title"]:
        raise ValueError("title must be a non-empty string")

    release_date = data["dateOfRelease"]
    if type(release_date) is not str or not validate_date(release_date):
        raise ValueError("dateOfRelease must be a valid date in dd.mm.yyyy format")

    if type(data["genre"]) is not str or not data["genre"]:
        raise ValueError("genre must be a non-empty string")

    rating = data["rating"]
    if rating is not None and (type(rating) is not int or not 1 <= rating <= 10):
        raise ValueError("rating must be an integer from 1 to 10 or null")

    if type(data["description"]) is not str:
        raise ValueError("description must be a string")

    if not validate_list(data["actors"], str):
        raise ValueError("actors must be a list of strings")

    watch_date = data["watchdate"]
    if watch_date is not None and (
        type(watch_date) is not str or not validate_date(watch_date)
    ):
        raise ValueError(
            "watchdate must be null or a valid date in dd.mm.yyyy format"
        )
