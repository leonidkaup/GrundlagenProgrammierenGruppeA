# GrundlagenProgrammierenGruppeA
This program is intended to become a personal movie manager. Movies should be able to be rated and filtered and displayed according to specific criteria.

# Rate my movies

This Python console application provides an easy way to manage a list of movies that you want to watch or have watched and want to rate. A dedicated search and filter mechanism allows you to get an overview of the films you need. You will also have the possibility to share your lists with others.

## Authors
- Leonit Kaup
- Jonathan Engel
- Léon Albert


## Organisation of User Stories
We have created and organized our user stories as GitHub Issues and added a dedicated label and a uniform template to use GitHub as our centralized project organization platform. In addition it helped us also to track the progress of each Story.

### Labels
In addition to the "User Story" label, we created a "Setup Init" label to identify and assign work that differs from the user stories:
![alt text](image.png)

### Template
Our user story template follows the pattern "As a …, I want to …, so that …" and includes clearly defined acceptance criteria.

### Acceptance Criteria
GitLab issues let us list acceptance criteria as checkboxes and tick them off as each requirement is completed.
![alt text](image-1.png)

### Pull Requests and Issues
When a pull request is linked to an issue, the link appears on the issue page. If the pull request includes a closing reference such as `Closes #13`, GitHub automatically closes the issue when the pull request is merged.


### User Stories 
#### [Filter and Sort Movies](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/13)
*Explanation:* As a user, I should not only be able to print my entire movie list, as this can become difficult to navigate when it contains many entries. Filtering and sorting help me identify the highest and lowest rated movies or find a specific movie when deciding whether to recommend it to a friend.
#### [Rate a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/12)
*Explanation:*
#### [Read a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/11)
*Explanation:*
#### [Update a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/10)
*Explanation:*
#### [Delete a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/9)
*Explanation:*
#### [Create a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/8)
*Explanation:*
#### [Export a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/7)
*Explanation:* This feature allows users to share their current movie list with a friend, eliminating the need to enter every movie manually. It can also be used to provide a friend with a ready-made watchlist or print the list as a PDF, allowing users to share it in a readable format or keep it as a semi-structured personal record. also you can print it as a pdf in order shre it in a way another person can actually read it or yourself wiith beeing in a semi structured format.
#### [Persist the Current Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/6)
Explenation:
#### [Import a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/5)
Explenation: Importing lists from friends or the internet allows users to add movies without entering every title manually and helps build a comprehensive movie library.
You can test the import feature and its validation using the provided `valid_import.json` and `invalid_import.json` files. One contains valid film data; the other contains invalid data.
#### [Movie List Gets Imported](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/4)
Explanation:
## Implementation Documentation
### Data Model and Film Object
We created a `Film` class to represent each film. It stores the title, release date, genre, rating, description, actors, and watch date. The class keeps the data organized and helps check that each film is valid.
### Data Validation
When importing films, the `Film.from_dict` class method checks each film dictionary before it is added to the film list. It checks that the dictionary(json is a list of dicts) has the expected attribute names and that each value has the correct type and format. It also checks whether empty or `null` values are allowed. The method returns a `Film` object when the data is valid.

Here is an example of title validation:
```
 if type(data["title"]) != str or len(data["title"]) < 1:
            raise ValueError(
                f"Validation failed: title is {data['title']}; "
                "expected a non-empty string"
            )
```

**Class method:** A class method (`@classmethod`) belongs to the `Film` class rather than to one specific film object. It receives the class as `cls`(construction plan). We use `from_dict` to validate a dictionary and create a `Film` object from it, without needing an existing film object.

### Error Handling
The service functions handle errors when something goes wrong during an action. They show a clear message instead of an unexplained Python error.

For example:
- When an imported file is not valid JSON, `import_file()` tells the user and shows the line and column where the problem was found.
- When a film has invalid data, `import_file()` reports that the film data is invalid.
- When a search cannot read the saved film list, the search service tells the user that the saved data is not valid JSON.

These messages help the user understand what failed and how to fix it.

### File Processing

The application saves the film collection in `storage/films.json`. It reads and writes this file by design for each action the user does, so that the films are still available when the application is started again.

To read JSON, `get_films_from_json()` opens the file and uses `json.load()`. This turns the JSON data into Python data, such as a list of film dictionaries:

```python
with file.open("r", encoding="utf-8") as file:
    films = json.load(file)
```

To save films, `store_films()` opens the file in write mode and uses `json.dump()` to write the Python data as JSON:

```python
with FILMS_FILE.open("w", encoding="utf-8") as file:
    json.dump(films, file, indent=2, ensure_ascii=False)
```

We wrote `append_and_store_films()` ourselves. It reads the films already saved, adds the new film to the list, and saves the updated list:

```python
persisted_films = get_all_persisted_films()
persisted_films.append(films)
store_films(persisted_films)
```

## Team & Contribution
### Branches
We used separate branches to develop our user stories and keep each feature's work organized.

### Pull Requests
We used pull requests to review and approve each others code before merging it into the main branch. Referencing GitLab issues in pull requests also helped us track their progress.


## Installation

### Requirements

- Python 3.x
- Required Python packages are listed in `requirements.txt`

### Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Start the application with:

```bash
python main.py
```
The application is controlled through an interactive console menu.

## Data
A default set of data is already delivered under `storage/films.json`. It gets imported automatically when starting up the application.

## Syntax
- Variables and functions: lowercase_with_underscores
- Classes: CamelCase
- Constants: UPPERCASE_WITH_UNDERSCORES
- Catch the most specific exceptions possible; avoid 'except:' without type

## Project Structure

```text
project/
├── .github/
├── docs/
├── models/
├── services/
├── storage/
├── user-stories/
├── utils/
├── search_filter_service_test.py
├── image.png
├── invalid_import.json
├── main.py
├── README.md
├── requirements.txt
└── valid_import.json
```

- `.github/`: GitHub issue templates.
- `docs/`: Diagrams and other project documentation.
- `models/`: The film data model and its validation.
- `services/`: Film operations, search, import/export, and menu actions.
- `storage/`: The saved film data and code for reading and writing it.
- `user-stories/`: The project's user stories in different formats.
- `utils/`: Shared helper functions, such as validation and sorting.

At the project root, `main.py` starts the application, `search_filter_service_test.py` contains tests, and `requirements.txt` lists the external packages. The two import JSON files are sample files.
