import json
from pathlib import Path
from tkinter import filedialog, TclError
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.platypus.doctemplate import LayoutError

from storage.store_service import (
    append_and_store_films,
    get_all_persisted_films,
    get_films_from_json,
)
from utils.film_validation import validate_film

#import films from a .json file
#Leonid Kaup
def import_file():
    print("Please select a .json File you want to import.")
    try:
        import_file_path = filedialog.askopenfilename(
            title="Select a File",
            filetypes=[("All files", "*.json")],
        )
    # filedialog error
    except TclError as error:
        print(f"Import failed: The file dialog could not be opened: {error}")
        return

    if not import_file_path:
        print("Import cancelled.")
        return

    try:
        imported_films = get_films_from_json(Path(import_file_path))
    # invalid JSON
    except json.JSONDecodeError as error:
        print(
            "Import failed: The selected file does not contain valid JSON "
            f"(line {error.lineno}, column {error.colno})."
        )
        return
    # no permission to read file
    except PermissionError as error:
        print(f"Import failed: You do not have permission to read the file: {error}.")
        return
    # file read error
    except OSError as error:
        print(f"Import failed: The file could not be read: {error}")
        return

    try:
        if not isinstance(imported_films, list):
            raise TypeError("expected a list of films")

        for film in imported_films:
            validate_film(film)
    # unexpected data type
    except TypeError as error:
        print(f"Import failed: The data has an unexpected type: {error}.")
        return
    # invalid film data
    except ValueError as error:
        print(f"Import failed: A film contains invalid data: {error}.")
        return

    try:
        for film in imported_films:
            append_and_store_films(film)
    # file save error
    except (OSError, ValueError) as error:
        print(f"Import failed: The films could not be saved: {error}")
        return

    print("Import was successfull!")

#Leonid Kaup
def export_films():
    try:
        persisted_films = get_all_persisted_films()
    # error reading saved films
    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        print(f"Export failed: The saved film data could not be read: {error}")
        return

    if not persisted_films:
        print("No Films available to export")
        return

    export_option = input("Please type 1 for JSON and 2 for PDF\n").strip()
    if export_option not in ("1", "2"):
        print("Please selecte a valid option")
        export_films()
        return
    # export as a json file
    if export_option == "1":
        print("Please select where the JSON export should be saved.", end="\n")
        try:
            export_file_location = filedialog.asksaveasfilename(
                title="Save film export",
                defaultextension=".json",
                filetypes=[("JSON files", "*.json")],
            )
        # filedialog error
        except TclError as error:
            print(f"Export failed: The save dialog could not be opened: {error}")
            return

        if not export_file_location:
            print("Export cancelled.")
            return

        try:
            with open(export_file_location, "w", encoding="utf-8") as file:
                json.dump(persisted_films, file, indent=2, ensure_ascii=False)
                #convention/formatting
                file.write("\n")
            print("Export was Successful!")
        # no permission for selected location
        except PermissionError:
            print("Export failed: You do not have permission to save the file.")
        # file save error
        except OSError as error:
            print(f"Export failed: The file could not be saved: {error}")
        # error from json.dump()
        except (TypeError, ValueError) as error:
            print(f"Export failed: The film data could not be written as JSON: {error}")
    #works with reportlab library
    elif export_option == "2":
        try:
            print("Please select where the PDF export should be saved.")
            # ask for location to save
            export_file_location = filedialog.asksaveasfilename(
                title="Save film export",
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")],
            )
        # filedialog error
        except TclError as error:
            print(f"Export failed: The save dialog could not be opened: {error}")
            return
        if not export_file_location:
            print("Export cancelled.")
            return

        try:
            #get some styles from the library reportlab
            styles = getSampleStyleSheet()
            content = [Paragraph("Meine film collection", styles["Title"]), Spacer(1, 16)]

            for film in persisted_films:
                #from a list [1,2] to a string 1, 2
                actors = ", ".join(film["actors"])

                rating = film["rating"] if film["rating"] is not None else "No Rating"
                #append to content created above
                content.extend([
                    #escpae() Escapes special characters so they are not interpreted as part of the file structure
                    Paragraph(f"<b>{escape(str(film['title']))}</b>", styles["Heading2"]),
                    Paragraph(f"Genre: {escape(str(film['genre']))}", styles["BodyText"]),
                    Paragraph(f"Release Date: {escape(str(film['dateOfRelease']))}", styles["BodyText"]),
                    Paragraph(f"Rating: {escape(str(rating))}", styles["BodyText"]),
                    Paragraph(f"Watch Date: {escape(str(film['watchdate']))}", styles["BodyText"]),
                    Paragraph(f"Actors: {escape(actors)}", styles["BodyText"]),
                    Paragraph(f"Description: {escape(str(film['description']))}", styles["BodyText"]),
                    Spacer(1, 12),
                ])
            #initializes pdf object
            pdf = SimpleDocTemplate(export_file_location, pagesize=A4)
            #add previously build content to the pdf object
            pdf.build(content)
            print("Export was Successful!")
        # file save error
        except OSError as error:
            print(f"Export failed: The PDF file could not be saved: {error}")
        # missing film field
        except KeyError as error:
            print(f"Export failed: A required film field is missing: {error}.")
        # wrong film field type
        except TypeError as error:
            print(f"Export failed: A film field has an unexpected type: {error}.")
        # invalid film field value
        except ValueError as error:
            print(f"Export failed: A film field contains invalid data: {error}.")
        # layout error from reportlab
        except LayoutError as error:
            print(f"Export failed: The content could not be laid out in the PDF: {error}.")
