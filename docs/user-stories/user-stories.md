# User Stories – Movie List Application

- This document contains all GitHub issues labelled **User Story**. 
(This is an export from the github Issues we have defined in our project.)
- Team Members: Lèon Albert, Jonathan Engel & Leonid Kaup

---

## Filter and Sort Movies

**Issue #13**  
**Status:** Open  
**Assignee:** Leonid Kaup

As a user  
I want to search, filter and sort my movie list  
so that I can quickly find the movies I am interested in.

AC:
- [ ] Movies can be searched by movie title.
- [ ] Movies can be filtered by genre.
- [ ] Movies can be filtered by contributor.
- [ ] Movies can be sorted by rating.
- [ ] The user can display the top X highest-rated movies.
- [ ] The user can display the bottom X lowest-rated movies.
- [ ] Invalid inputs or searches with no matching movies are handled without crashing the application.

---

## Rate a movie

**Issue #12**  
**Status:** Open  
**Assignee:** Jonathan Engel

As a user  
I want to rate a movie  
so that I can keep track of how much I liked it.

AC:
- [ ] A movie can be selected for rating through the console.
- [ ] A rating can be entered for the selected movie.
- [ ] The rating is validated before being saved.
- [ ] Invalid ratings are handled without crashing the application.
- [ ] The rating as well as the watch date is stored with the selected movie.

---

## Read Movie

**Issue #11**  
**Status:** Open  
**Assignee:** Léon Albert

As a user  
I want to view my movie list  
so that I can see all currently stored movies.

AC:
- [ ] All movies in the current movie list can be displayed in the console.
- [ ] All relevant movie information is shown for each movie.
- [ ] An empty movie list is handled without crashing the application.
- [ ] The user receives a clear message if no movies are available.

---

## Update a movie

**Issue #10**  
**Status:** Open  
**Assignee:** Jonathan Engel

As a user  
I want to update an existing movie  
so that I can keep my movie data accurate.

AC:
- [ ] An existing movie can be selected for editing through the console.
- [ ] The movie data can be changed.
- [ ] A console Dialog containing the current values as editable Preview is available to make the edit for the user possible
- [ ] Updated movie data is validated before being saved.
- [ ] Invalid input is handled without crashing the application.
- [ ] The updated movie replaces the previous version in the current movie list.

---

## Delete a movie

**Issue #9**  
**Status:** Open  
**Assignee:** Jonathan Engel

As a user  
I want to delete a movie  
so that I can remove movies that are no longer relevant from my list.

AC: 
- [ ] A movie can be selected for deletion through the console.
- [ ] The selected movie is removed from the current movie list.
- [ ] Invalid selections are handled without crashing the application.
- [ ] The user receives confirmation that the movie was deleted.

---

## Create a Movie

**Issue #8**  
**Status:** Closed  
**Assignee:** Léon Albert

As a user  
I want to create a new movie  
so that my movie list is up to date.

AC:
- [ ] A new movie can be created through a console dialog.
- [ ] The entered movie data is validated before the movie is created.
- [ ] The new movie is added to the current movie list.
- [ ] Invalid input is handled without crashing the application.

---

## Export a Movie list

**Issue #7**  
**Status:** Open  
**Assignee:** Leonid Kaup

As a user,  
I want to export my current movie list  
so that I can use or share the movie data outside the application.

AC:
- [ ] The current movie list can be exported to a file.
- [ ] The user can choose between a visual export and a structured data export.
- [ ] The exported file contains all movies currently stored in the list.
- [ ] The export uses a predefined and readable format.
- [ ] Export errors are handled gracefully without crashing the application.

---

## Persist current movie list

**Issue #6**  
**Status:** Open  
**Assignee:** Léon Albert

As a User
I want to persist the current status of the list
so that my movie data is available after restarting the application.

AC:
- [ ] Movie data is saved in a format that can be read when the application starts.
- [ ] The current movie list can be saved to a file.
- [ ] Existing persisted data is updated with the current state of the movie list.
- [ ] Saving errors are handled without crashing the application.


---

## Import Movie List

**Issue #5**  
**Status:** Open  
**Assignee:** Leonid Kaup

As a User
I want to import a movie list
so that I can add multiple movies without entering them manually in the console.

AC:
- [ ] Movie data can be read from a file.
- [ ] Movie data gets added to existing film list or empty list
- [ ] Loaded movie data is validated before being added.
- [ ] Invalid movie records are handled without crashing the application.



---

## Movie List gets imported

**Issue #4**  
**Status:** Closed  
**Assignee:** Léon Albert

As a user
I want to load my persisted movie list
So that my movie data is available after restarting the application.

Acceptance Criteria:
- [ ] Movie data can be read from a file.
- [ ] Movie data is loaded automatically when the application starts.
- [ ] Loaded movie data is validated before being used.
- [ ] Invalid movie records are handled without crashing the application.


---

