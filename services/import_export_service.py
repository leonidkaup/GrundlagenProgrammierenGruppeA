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
    try:
        print("Please select a .json File you want to import.")
        #Get file path from user to file
        import_file_path = filedialog.askopenfilename(
            title="Select a File",
            filetypes=[("All files", "*.json")],
        )
        #If no input received, cancel
        if not import_file_path:
            print("Import cancelled.")
            return

        #import films from json file
        imported_films = get_films_from_json(Path(import_file_path))

        #check if import was list
        if not isinstance(imported_films, list):
            raise TypeError

        #validate data
        for film in imported_films:
            validate_film(film)

        # if list is not empty append to current list
        if imported_films:
            for film in imported_films:
                append_and_store_films(film)

        print("Import was successfull!")
    #can result from json.load()
    except json.JSONDecodeError as error:
        print(
            "Import failed: The selected file does not contain valid JSON "
            f"(line {error.lineno}, column {error.colno})."
        )
    #import is not a list
    except TypeError as error:
        print(f"Import failed: The data has an unexpected type: {error}.")
    #no permission to the file that has been provided
    except PermissionError as error:
        print(f"Import failed: You do not have permission to read or write the file: {error}.")
    #If validation fails
    except ValueError as error:
        print(f"Import failed: A film contains invalid data: {error}.")

#Leonid Kaup
def export_films():
    try:
        persisted_films = get_all_persisted_films()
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
        try:
            print("Please select where the JSON export should be saved.", end="\n")
            #ask for export location
            export_file_location = filedialog.asksaveasfilename(
                title="Save film export",
                defaultextension=".json",
                filetypes=[("JSON files", "*.json")],
            )
            if not export_file_location:
                print("Export cancelled.")
                return

            with open(export_file_location, "w", encoding="utf-8") as file:
                json.dump(persisted_films, file, indent=2, ensure_ascii=False)
                #convention/formatting
                file.write("\n")
            print("Export was Successful!")
            #no permission for selected location
        except PermissionError:
            print("Export failed: You do not have permission to save the file.")
            # error during the export, for example when destination does not exist
        except OSError as error:
            print(f"Export failed: The file could not be saved: {error}")
            # error from json.dump()
        except (TypeError, ValueError) as error:
            print(f"Export failed: The film data could not be written as JSON: {error}")
            # error while opening the file dialog
        except TclError as error:
            print(f"Export failed: The save dialog could not be opened: {error}")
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
            if not export_file_location:
                print("Export cancelled.")
                return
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
            #filedialog error
        except TclError as error:
            print(f"Export failed: The save dialog could not be opened: {error}")
        except OSError as error:
            print(f"Export failed: The PDF file could not be saved: {error}")
        except KeyError as error:
            print(f"Export failed: A required film field is missing: {error}.")
        except TypeError as error:
            print(f"Export failed: A film field has an unexpected type: {error}.")
        except ValueError as error:
            print(f"Export failed: A film field contains invalid data: {error}.")
        except LayoutError as error:
            print(f"Export failed: The content could not be laid out in the PDF: {error}.")
