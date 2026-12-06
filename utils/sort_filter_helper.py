#Leonid Kaup
def search_by_title(filmlist, title):
    result = []
    for film in filmlist:
        film_title = film["title"]
        if title.lower().strip() in film_title.lower().strip():
            result.append(film)
    return result

#Leonid Kaup
def search_by_genre(filmlist, genre):
    result = []
    for film in filmlist:
        if film["genre"].lower().strip() == genre.lower().strip():
            result.append(film)
    return result

#Leonid Kaup
def search_by_actors(filmlist, actors):
    result = []
    for actor in actors:
        for film in filmlist:
            for filmactor in film["actors"]:
                if actor.lower().strip() in filmactor.lower().strip():
                    result.append(film)
    return result

#Leonid Kaup
def sort_list_by_rating(filmlist): 
    sortedList=sorted(filmlist, key=rating, reverse=True)
    return sortedList

#Leonid Kaup
def rating(film):
    return film["rating"] if film["rating"] is not None else 0

#Leonid Kaup
def top_films(filmlist, top_number):
    # sort out unrated films
    rated_films = [
        film for film in filmlist
        if film["rating"] is not None
    ]
    if not rated_films:
     return []

    sorted_list = sort_list_by_rating(rated_films)
    if top_number > len(sorted_list):
        top_number = len(sorted_list)
    return sorted_list[:top_number]

#Leonid Kaup
def flop_films(filmlist, flop_number):
    # sort out unrated films
    rated_films = [
        film for film in filmlist
        if film["rating"] is not None
    ]
    if not rated_films:
     return []

    sorted_list = sort_list_by_rating(rated_films)
    if flop_number > len(sorted_list):
        flop_number = len(sorted_list)
    return sorted_list[-flop_number:]

#Leonid Kaup
def unrated_films(filmlist):
    result = []
    for film in filmlist:
        if film["rating"] == None:
            result.append(film)
    return result

#Leonid Kaup
#used by top and flop
def _read_result_count(prompt):
    while True:
        count_text = input(
            f"\n{prompt}, or enter B to go back: "
        ).strip()
        if count_text.lower() == "b":
            return None
        try:
            count = int(count_text)
            if count < 1:
                raise ValueError
            return count
        except ValueError:
            print("Please enter a whole number greater than 0.")

#Leonid Kaup
def _print_search_results(films):
    if not films:
        print("No matching movies found.")
        return

    print("\nMovies:")
    for index, film in enumerate(films):
        if index > 0:
            print("\n" + "-" * 60)

        title = film["title"]
        date_of_release = film["dateOfRelease"]
        genre = film["genre"]
        rating_value = film["rating"]
        description = film["description"]
        actors = film["actors"]
        if actors:
            actors = ", ".join(actors)
        else:
            actors = "Unknown"
        watch_date = film["watchdate"]

        if rating_value is None:
            rating_value = "Not rated"
        if watch_date is None:
            watch_date = "Not watched"

        print(
            f"- {title}\n"
            f"  Date of release: {date_of_release}\n"
            f"  Genre: {genre}\n"
            f"  Rating: {rating_value}\n"
            f"  Description: {description}\n"
            f"  Actors: {actors}\n"
            f"  Watch date: {watch_date}"
        )
