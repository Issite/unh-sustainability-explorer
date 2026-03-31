"""Category class for organizing sustainability programs."""


class Category:
    """
    Represents a sustainability category (e.g., Food & Dining).

    Organizes programs, calculates aggregated statistics, and provides
    filtering capabilities by subcategory.
    """

    def __init__(self, name, description=""):
        """
        Initialize a sustainability category.

        Args:
            name (str): The category name (e.g., "Food & Dining Systems")
            description (str): Optional category description
        """
        self.name = name
        self.description = description
        self.programs = []

    def get_name(self):
        """Return the category name."""
        return self.name

    def get_description(self):
        """Return the category description."""
        return self.description

    def get_program_count(self):
        """
        Return the total number of programs in this category.

        Returns:
            int: Number of programs
        """
        return len(self.programs)

    def add_program(self, program):
        """
        Add a program to this category.

        Args:
            program (SustainabilityProgram): Program to add
        """
        self.programs.append(program)

    def get_all_programs(self):
        """
        Return all programs in this category.

        Returns:
            list: List of all SustainabilityProgram objects
        """
        return self.programs

    def get_program_by_id(self, program_id):
        """
        Find and return a specific program by its ID.

        Args:
            program_id (str): The program identifier

        Returns:
            SustainabilityProgram: The program object, or None if not found
        """
        for program in self.programs:
            if program.program_id == program_id:
                return program
        return None

    def get_programs_by_subcategory(self, subcategory):
        """
        Return all programs in a specific subcategory.

        Args:
            subcategory (str): The subcategory name to filter by

        Returns:
            list: Programs matching the subcategory
        """
        return [p for p in self.programs if p.subcategory == subcategory]

    def get_aggregated_metrics(self):
        """
        Calculate aggregated metrics across all programs.

        Returns:
            dict: Aggregated metrics (placeholder for now)
        """
        # TODO: Implement actual aggregation logic
        return {
            'total_programs': len(self.programs),
            'categories_represented': len(set(p.subcategory for p in self.programs))
        }

    def __str__(self):
        """Return string representation for printing."""
        return f"{self.name} ({len(self.programs)} programs)"
