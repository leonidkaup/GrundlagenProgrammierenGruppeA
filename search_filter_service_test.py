from utils.sort_filter_helper import (
    search_by_title,
    search_by_genre,
    search_by_actors,
    sort_list_by_rating,
    top_films,
    flop_films,
    unrated_films,
)

# Test data
movies = [
    {
        "title": "The Matrix",
        "dateOfRelease": "31.03.1999",
        "genre": "Science Fiction",
        "rating": 9,
        "description": "A hacker discovers the truth about reality.",
        "actors": ["Keanu Reeves", "Laurence Fishburne"],
        "watchdate": "10.10.2026"
    },
    {
        "title": "Gladiator",
        "dateOfRelease": "05.05.2000",
        "genre": "Action",
        "rating": 8,
        "description": "A Roman general becomes a gladiator.",
        "actors": ["Russell Crowe", "Joaquin Phoenix"],
        "watchdate": "11.10.2026"
    }
]


# Test 1: Search by title
result = search_by_title(movies, "the matrix")
assert len(result) == 1
assert result[0]["title"] == "The Matrix"
print("Test 1 passed: Search by title")


# Test 2: Search by genre
result = search_by_genre(movies, "action")
assert len(result) == 1
assert result[0]["title"] == "Gladiator"
print("Test 2 passed: Search by genre")


# Test 3: Search by actor
result = search_by_actors(movies, ["Keanu Reeves"])
assert len(result) == 1
assert result[0]["title"] == "The Matrix"
print("Test 3 passed: Search by actor")


# Test 4: Sort by rating
result = sort_list_by_rating(movies)
assert result[0]["rating"] == 9
assert result[1]["rating"] == 8
print("Test 4 passed: Sort by rating")


# Test 5: Get the top-rated film
result = top_films(movies, 1)
assert len(result) == 1
assert result[0]["title"] == "The Matrix"
print("Test 5 passed: Get the top-rated film")


# Test 6: Get the lowest-rated film
result = flop_films(movies, 1)
assert len(result) == 1
assert result[0]["title"] == "Gladiator"
print("Test 6 passed: Get the lowest-rated film")


# Test 7: Search for a title that does not exist
result = search_by_title(movies, "Titanic")
assert result == []
print("Test 7 passed: No matching title")


# Test 8: Get top films from an empty list
result = top_films([], 5)
assert result == []
print("Test 8 passed: Empty film list")


# Test 9: Request more top films than are available
result = top_films(movies, 10)
assert len(result) == 2
print("Test 9 passed: Request more films than available")


# Test 10: Sorting does not change the original list
original_movies = movies.copy()
sort_list_by_rating(movies)
assert movies == original_movies
print("Test 10 passed: Original list remains unchanged")

# Test 11: Unrated films are sorted last
unrated_movie = {"title": "Unrated Film", "rating": None}
movies_with_unrated = [unrated_movie, movies[0]]
result = sort_list_by_rating(movies_with_unrated)
assert [movie["title"] for movie in result] == ["The Matrix", "Unrated Film"]
print("Test 11 passed: Unrated films are sorted last")

# Test 12: Search for unrated films
result = unrated_films([movies[0], unrated_movie, movies[1]])
assert result == [unrated_movie]
print("Test 12 passed: Search for unrated films")


print("\nAll 12 tests passed!")
