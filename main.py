from storage.store_service import json_exists
from services.actions import handle_action
#Léeon Albert, Leonid kaup
def run():
    print()
    print("=" * 64)
    print("FILM COLLECTION MANAGER".center(64))
    print("=" * 64)
    print("Welcome! This app helps you keep track of films you have watched.")
    print("Save ratings and watch dates, then search or manage your collection.")

    collection_exists = json_exists()
    if not collection_exists:
        print("\n" + "=" * 64)
        print("GETTING STARTED".center(64))
        print("=" * 64)
        print("  new_film     Add your first film.")
        print("  import_file  Load a film collection from a JSON file.")
        print("  end          Exit the program.")
        print("-" * 64)

    while True:
        if collection_exists:
            #clear
            handle_action("help")
            action = input(
                "\nCommand (type 'help' for options, 'end' to quit) > "
            )
            if action == "end":
                print("See you next time!")
                break
            handle_action(action)
            continue
        action = input("Command (use lowercase letters and underscores) > ")
        if action == "end":
            break
        if action not in ("new_film", "import_file"):
            print(
                "\n[!] Invalid command. Choose 'new_film', "
                "'import_file', or 'end'."
            )
            continue

        handle_action(action)
        collection_exists = json_exists()
run()
