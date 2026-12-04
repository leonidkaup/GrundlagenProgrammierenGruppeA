# GrundlagenProgrammierenGruppeA
This program is intended to become a personal movie manager. Movies should be able to be rated and filtered and displayed according to specific criteria.

# Rate my movies

This Python console application provides an easy way to manage a list of movies that you want to watch or have watched and want to rate. A dedicated search and filter mechanism allows you to get an overview of the films you need. You will also have the possibility to share your lists with others.

## Authors
- Leonit Kaup
- Jonathan Engel
- Léon Albert

## Functionalities / User Stories
At startup, the app displays the available commands. Enter a command at the main prompt to open that feature. Type `help` to display the command list again.

### Filter and Sort Movies
- **What it does:** Search for movies by title or actor, sort the collection by rating, display a chosen number of top- or lowest-rated movies, or view unrated movies.
- **How to access it:** Enter **`search_filter_sort_movie`** at the main prompt.

Link to User Story: [Filter and Sort Movies](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/13)
### Rate a Movie
- **What it does:** As a user, I should not only be able to print my entire movie list, as this can become difficult to navigate when it contains many entries. Filtering and sorting help me identify the highest and lowest rated movies or find a specific movie when deciding whether to recommend it to a friend.
- **How to access it:** Enter **`rate_film`**, select a movie, then provide its rating and watch date.

Link to User Story: [Rate a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/12)
### Read a Movie
- **How to access it:** Enter **`search_filter_sort_movie`** and search by title or actor.
- **How to access it:** Enter **`get_all_films`** and get all films and their details.

Link to User Story: [Read a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/11)
### Update a Movie
- **What it does:** Movie data is not always correct the first time: a title can contain a typo, the release date can be wrong, or I want to add more actors or a better description. Instead of deleting the movie and entering everything again, I can change only the fields I need. The current values are shown in brackets and can be kept by pressing Enter. A preview before saving makes sure that no data is changed by accident.
- **How to access it:** Enter **`update_film`**, select a movie, change its details, and confirm the update.

Link to User Story: [Update a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/10)
### Delete a Movie
- **What it does:** Over time my list can contain movies that are no longer relevant, for example duplicates, wrongly imported entries or movies I am no longer interested in. Deleting them keeps the list clear and the search and filter results meaningful. Because a deleted movie cannot be restored, the application asks for confirmation before removing it.
- **How to access it:** Enter **`delete_film`**, select a movie, and confirm its deletion.

Link to User Story: [Delete a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/9)
### Create a Movie
- **How to access it:** Enter **`new_film`** and follow the prompts to add a movie.

Link to User Story: [Create a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/8)
### Export a Movie List
- **What it does:** Save your film collection as a JSON file for sharing or re-importing, or create a PDF that is easy to read, print, or share.
- **How to access it:** Enter **`export_films`**, choose JSON or PDF, and select where to save the file.

Link to User Story: [Export a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/7)
### Persist the Current Movie List
- **How it works:** Movies are saved automatically in **`storage/films.json`** when they are added, rated, updated, deleted, or imported. No separate command is needed.

Link to User Story: [Persist the Current Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/6)
### Import a Movie List
- **What it does:** Import a JSON file to add movies without entering each title manually. The app checks the data before saving it. You can test valid and invalid imports with **`valid_import.json`** and **`invalid_import.json`**.
- **How to access it:** Enter **`import_file`** and select the JSON file in the file dialog.

Link to User Story: [Import a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/5)
### Movie List Gets Imported
- **What happens:** After a successful import with **`import_file`**, the movies are added to your collection and can be found using the search menu.

Link to User Story: [Movie List Gets Imported](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/4)

### Organisation of User Stories
We have created and organized our user stories as GitHub Issues and added a dedicated label and a uniform template to use GitHub as our centralized project organization platform. In addition it helped us also to track the progress of each Story.

#### Labels
In addition to the "User Story" label, we created a "Setup Init" label to identify and assign work that differs from the user stories:
![alt text](image.png)

#### Template
Our user story template follows the pattern "As a …, I want to …, so that …" and includes clearly defined acceptance criteria.

#### Pull Requests and Issues
When a pull request is linked to an issue, the link appears on the issue page. If the pull request includes a closing reference such as `Closes #13`, GitHub automatically closes the issue when the pull request is merged.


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
### Reportlab
ReportLab is used to create PDF exports. It provides the page layout, text styles, and paragraph elements used to format the film information.


## Usage

Start the application with:

```bash
python main.py
```
The application is controlled through an interactive console menu.

You have differnt commands to use the tool.

Add a film to your collection.
```bash
new_film
```

Display saved films.
```bash
 get_all_films 
```

Rate a film and record when you watched it.
```bash
 rate_film 
```

Edit the details of an existing film.
```bash
 update_film 
```

Delete a film from your collection.
```bash
 delete_film
```

Import films from a JSON file.
```bash
import_file
```

Export your collection to JSON or PDF.
```bash
export_films
```

Search, sort by rating, or browse top, lowest-rated, and unrated films.
```bash
search_filter_sort_movie
```

```bash
help
```

```bash
end
```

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
