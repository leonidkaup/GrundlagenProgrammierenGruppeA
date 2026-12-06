# GrundlagenProgrammierenGruppeA
This program is intended to become a personal movie manager. Movies should be able to be rated and filtered and displayed according to specific criteria.

# Rate my movies

This Python console application provides an easy way to manage a list of movies that you want to watch or have watched and want to rate. A dedicated search and filter mechanism allows you to get an overview of the films you need. You will also have the possibility to share your lists with others.

## Authors
- Leonit Kaup
- Jonathan Engel
- Léon Albert

<details>
<summary><h2>User Stories</h2></summary>

### Filter and Sort Movies
**As a user,**
I want to search, filter and sort my movie list
so that I can quickly find the movies I am interested in.

Link to User Story: [Filter and Sort Movies](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/13)
### Rate a Movie
**As a user,**
I want to rate a movie
so that I can keep track of how much I liked it.
I want to search, filter and sort my movie list
so that I can quickly find the movies I am interested in.

Link to User Story: [Rate a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/12)
### Read a Movie
**As a user,**
I want to view my movie list
so that I can see all currently stored movies.

Link to User Story: [Read a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/11)
### Update a Movie
**As a user,**
I want to update an existing movie
so that I can keep my movie data accurate.

Link to User Story: [Update a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/10)
### Delete a Movie
**As a user,**
I want to delete a movie
so that I can remove movies that are no longer relevant from my list.

Link to User Story: [Delete a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/9)
### Create a Movie
**As a user,**
I want to create a new movie
so that my movie list is up to date.

Link to User Story: [Create a Movie](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/8)
### Export a Movie List
**As a user,**
I want to export my current movie list
so that I can use or share the movie data outside the application.

Link to User Story: [Export a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/7)
### Persist Current Movie List
**As a user,**
I want to persist the current status of the list
so that my movie data is available after restarting the application.

Link to User Story: [Persist the Current Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/6)
### Import Movie List
**As a user,**
I want to import a movie list
so that I can add multiple movies without entering them manually in the console.
- **Data model:** See [Film Data Model](#film-data-model) for the required fields and a JSON example.

Link to User Story: [Import a Movie List](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/5)
### Movie List Gets Imported
**As a user,**
I want to load my persisted movie list
So that my movie data is available after restarting the application.

Link to User Story: [Movie List Gets Imported](https://github.com/leonidkaup/GrundlagenProgrammierenGruppeA/issues/4)

</details>
<details>
<summary><h2>Functionalities</h2></summary>

If a collection already exists, the app displays all available commands at startup. Otherwise, it shows the options for adding or importing the first films. 

#### New movie
- **What you can do:** Create a new movie and add it to your collection.
- **How to access it:** 
```bash
new_film
```

#### Read movies
- **What you can do:** Get all movies currently stored.
- **How to access it:**
```bash
 get_all_films 
```

#### Rate a film
- **What you can do:** Rate a ilm u've watched from 1-10.
- **How to access it:**
```bash
 rate_film 
```

#### Edit the details of an existing film.
- **What you can do:** Movie data is not always correct the first time: a title can contain a typo, the release date can be wrong, or I want to add more actors or a better description. Instead of deleting the movie and entering everything again, I can change only the fields I need. The current values are shown in brackets and can be kept by pressing Enter. A preview before saving makes sure that no data is changed by accident.
- **How to access it:**
```bash
 update_film 
```

#### Delete a film from your collection
- **What you can do:** Over time my list can contain movies that are no longer relevant, for example duplicates, wrongly imported entries or movies I am no longer interested in. Deleting them keeps the list clear and the search and filter results meaningful. Because a deleted movie cannot be restored, the application asks for confirmation before removing it.
- **How to access it:**
```bash
 delete_film
```

#### Import films from a JSON file
- **What you can do:** Import a JSON file to add movies without entering each title manually. The app checks the data before saving it. You can test valid and invalid imports with **`import_files/validimport.json`** and **`import_files/corruptedfilms.json`**. After a successful import with **`import_file`**, the movies are added to your collection and can be found using the search menu.

- **How to access it:**
```bash
import_file
```

#### Export Movie list
- **What you can do:** Save your film collection as a JSON file for sharing or re-importing, or create a PDF that is easy to read, print, or share.
- **How to access it:** 
```bash
export_films
```

#### Browse movies
- **What you can do:** Search for movies by title or actor, sort the collection by rating, display a chosen number of top- or lowest-rated movies, or view unrated movies.
- **How to access it:**
```bash
browse_films
```

#### Help
- **What you can do:** Get a overview from all the possible commands.
- **How to access it:**
```bash
help
```

#### End
- **What you can do:** Ends the program.
- **How to access it:**
```bash
end
```

</details>
<details>
<summary><h2>Installation & Usage</h2></summary>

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

You have differnt commands to use the tool. See them in the Functionalities
</details>
<details>
<summary><h2>Implementation Documentation</h2></summary>

### Film Data Model
A collection is a JSON array of film objects. Every object must contain exactly these fields:

| Field | Type | Rules |
|---|---|---|
| `title` | String | Must not be empty |
| `dateOfRelease` | String | Valid date in `dd.mm.yyyy` format |
| `genre` | String | Must not be empty |
| `rating` | Integer or `null` | Integer from 1 to 10 |
| `description` | String | May be empty |
| `actors` | Array of strings | May be empty |
| `watchdate` | String or `null` | Valid date or `null` |

Example:

```json
[
  {
    "title": "Example Film",
    "dateOfRelease": "15.06.2020",
    "genre": "Drama",
    "rating": null,
    "description": "Example description.",
    "actors": [],
    "watchdate": null
  }
]
```

The same structure is used by the services and in `storage/films.json`.

### Data Validation
The `validate_film` function in `utils/film_validation.py` checks that each dictionary has exactly the expected keys and that each value has the correct type and format. The same function is used when importing, loading, and saving films. Invalid data raises a `ValueError`.

Here is an example of title validation:
```
if type(data["title"]) is not str or not data["title"]:
    raise ValueError("title must be a non-empty string")
```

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
├── img/
├── import_files/
├── services/
├── storage/
├── user-stories/
├── utils/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
```

- `.github/`: GitHub issue templates.
- `docs/`: Diagrams and other project documentation.
- `img/`: Images used by the project documentation and README.
- `import_files/`: Sample JSON files for importing films.
- `services/`: Film operations, search, import/export, and menu actions.
- `storage/`: The saved film data (`films.json`) and code for reading and writing it.
- `user-stories/`: The project's user stories in different formats.
- `utils/`: Shared helper functions, such as validation and sorting.

At the project root, `main.py` starts the application and `requirements.txt` lists the external packages.

</details>
<details>
<summary><h2>Team & Project-Management</h2></summary>

### Branches
We used separate branches for our user stories to keep each feature's work organized.

### GitLab Issues
We used GitLab Issues to organize our user stories and tasks. Each issue followed a shared template. Labels helped us group issues, track progress, and see what was done or still needed to be done.

#### Labels
We used the "User Story" label for user stories and the "Setup Init" label to identify and assign setup work that differed from them:
![alt text](img/image.png)

#### Issue Template
Our template followed the pattern "As a …, I want to …, so that …" and included clear acceptance criteria.
![alt text](img/image-1.png)

### Pull Requests and Issues
We used pull requests to review and approve each other's code before merging it into the main branch. Linking GitLab issues in a pull request helped us track progress and made the link visible on the issue page. For GitHub issues, adding a closing reference such as `Closes #13` automatically closes the issue when the pull request is merged.
</details>

<details>
<summary><h2>Additional Documentation</h2></summary>

The following flow diagrams represent the original planning concept and do not necessarily reflect the application's current technical state:

- [Basic application flow](docs/basic_programm_flow.png)
- [Persistence and action flow](docs/Persistance_Actions_Flow.png)

The detailed user stories describe the project's requirements in a .md and pdf format and remain relevant:

- [User stories as Markdown](user-stories/user-stories.md)
- [User stories as PDF](user-stories/user-stories.pdf)

</details>
