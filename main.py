from storage.store_service import json_exists
from services.actions import handle_action


print()
print("=" * 64)
print("FILM COLLECTION MANAGER".center(64))
print("=" * 64)
print("Welcome! This app helps you keep track of films you have watched.")
print("Save ratings and watch dates, then search or manage your collection.")

def run():
    #Léon Albert
    if json_exists():
        handle_action("help")
        prompt = (
            "\nCommand (type 'help' for options, 'end' to quit) > "
        )
        while True:
            action = input(prompt)
            if action == "end":
                break
            handle_action(action)
            prompt = (
                "\nCommand (type 'help' for options, 'end' to quit) > "
            )
    #Leonid Kaup
    else:
        print("\n" + "=" * 64)
        print("GETTING STARTED".center(64))
        print("=" * 64)
        print("  new_film     Add your first film.")
        print("  import_file  Load a film collection from a JSON file.")
        print("  end          Exit the program.")
        print("-" * 64)
        prompt = (
            "Command (use lowercase letters and underscores) > "
        )
        while True:
            action = input(prompt)
            if action == "end":
                break
            elif action == "import_file":
                handle_action(action)
                run()
                break
            elif action == "new_film":
                handle_action(action)
                run()
                break
            else:
                print(
                    "\n[!] Invalid command. Choose 'new_film', "
                    "'import_file', or 'end'."
                )
run()