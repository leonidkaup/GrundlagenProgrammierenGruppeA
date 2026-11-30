from services import film_service

# Available commands and simple descriptions for the user.
ACTIONS = {
    "new_film": "Add a film to your collection.",
    "list_films": "Show all saved films (not available yet).",
    "rate_film": "Rate a film and record when you watched it.",
    "update_film": "Edit the details of an existing film.",
    "delete_film": "Delete a film from your collection.",
    "import_file": "Import films from a JSON file.",
    "export_films": "Export your collection to JSON or PDF.",
    "search_filter_sort_movie": (
        "Search, sort by rating, or browse top, lowest-rated, and unrated films."
    ),
    "help": "Show this command list.",
    "end": "Exit the program.",
}


# handles action and redirects to the appropriate service function
# Léon Albert
def handle_action(action):
    if action == "help":
        show_available_actions()
    elif action in ACTIONS:
        service_action = getattr(film_service, action, None)
        if callable(service_action):
            service_action()
        else:
            print(
                f"\n[!] '{action}' is not available yet. "
                "Type 'help' to see the other commands."
            )
    else:
        print(
            f"\n[!] Unknown command: '{action}'. "
            "Type 'help' to see the available commands."
        )

#Leonid Kaup
def show_available_actions():
    print("\n" + "=" * 78)
    print("AVAILABLE COMMANDS".center(78))
    print("=" * 78)
    print(f"  {'COMMAND':<30} DESCRIPTION")
    print("-" * 78)
    for name, description in ACTIONS.items():
        print(f"  {name:<30} {description}")
    print("-" * 78)
    print("Commands are case-sensitive. Type them in lowercase as shown.")
