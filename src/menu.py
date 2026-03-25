"""Menu class for displaying navigation options."""

from models.menu_item import MenuItem


class Menu:
    """
    Represents a navigation menu with items and parent reference.

    Displays menu items, handles user input, and manages menu hierarchy.
    """

    def __init__(self, title, parent=None):
        """
        Initialize a menu.

        Args:
            title (str): Menu title to display
            parent (Menu): Optional parent menu for navigation
        """
        self.title = title
        self.items = []
        self.parent = parent

    def add_item(self, item):
        """
        Add a menu item to this menu.

        Args:
            item (MenuItem): Item to add
        """
        self.items.append(item)

    def display(self):
        """Display the menu title and items to the user."""
        print(f"\n=== {self.title} ===")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.label}")
        if self.parent:
            print("0. Back")
        print("q. Quit")

    def get_selection(self):
        """
        Display menu and get user selection.

        Returns:
            MenuItem: Selected menu item, or None if user quits
        """
        while True:
            self.display()
            choice = input("\nEnter your choice: ").strip().lower()

            if choice == 'q':
                return None
            elif choice == '0' and self.parent:
                return MenuItem("Back", lambda: "back")
            else:
                try:
                    index = int(choice) - 1
                    if 0 <= index < len(self.items):
                        return self.items[index]
                    else:
                        print("Invalid choice. Please try again.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
