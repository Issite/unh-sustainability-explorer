"""MenuItem class for navigation menus."""


class MenuItem:
    """
    Represents a selectable menu item.

    Can have an action (function to execute) or link to a submenu.
    """

    def __init__(self, label, action=None, submenu=None):
        """
        Initialize a menu item.

        Args:
            label (str): Display text for the menu item
            action (callable): Optional function to execute when selected
            submenu (Menu): Optional submenu to navigate to
        """
        self.label = label
        self.action = action
        self.submenu = submenu

    def execute(self):
        """
        Execute the menu item's action.

        Returns:
            Any: Result of action function, or None if no action
        """
        if self.action:
            return self.action()
        return None
