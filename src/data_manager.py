"""Data manager  to load and manage sustainability data from JSON files."""
import json
from pathlib import Path
from sqlalchemy import inspect
from src.models.data_models import db, SustainabilityProgram

from src.category import Category
from src.programs.food_program import FoodProgram
from src.programs.energy_program import EnergyProgram
from src.programs.waste_program import WasteProgram
from src.programs.transportation_program import TransportationProgram
from src.programs.academic_program import AcademicProgram
from src.programs.campus_program import CampusProgram

DATA_PATH = Path(__file__).resolve().parents[1] / "data"


class DataManager:
    """Handles loading and accessing sustainability data."""

    def __init__(self):
        """Initialize the data manager."""
        self.categories = {}

    def load_data(self):
        """
        Load all JSON data into Category and Program objects.

        This should hopefully be obsolete at some point when database is done.
        I'll leave it in for posterity, might be useful for updating data.

        :return: None
        """
        
        inspector = inspect(db.engine)
        if inspector.get_table_names():
            print("Database already has tables. Skipping data loading.")
            return
        
        files = {
            "dining": ("food-dinning.json", FoodProgram),
            "power": ("energy-climate.json", EnergyProgram),
            "recycling": ("waste-recycling.json", WasteProgram),
            "transit": ("transportation.json", TransportationProgram),
            "library": ("academics-research.json", AcademicProgram),
            "community": ("campus-community.json", CampusProgram),
        }

        for category_id, (filename, program_class) in files.items():
            file_path = DATA_PATH / filename

            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            category_info = data.get("category", {})

            if isinstance(category_info, dict):
                name = category_info.get("name", category_id)
                description = category_info.get("description", "")
            elif isinstance(category_info, str):
                name = category_info
                description = ""
            else:
                name = category_id
                description = ""

            category = Category(name, description)

            for program_dict in data.get("programs", []):
                program = SustainabilityProgram(program_dict)
                # Check if the program already exists in the database
                existing_program = db.session.query(SustainabilityProgram).filter_by(id=program.id).first()
                if existing_program:
                    continue  # Skip if the program already exists
                # TODO: Replace this with database loading system.
                """program = program_class(program_dict)
                category.add_program(program)"""
                db.session.add(program)
            
            db.session.commit()

            self.categories[category_id] = category

    def get_all_categories(self):
        """
        Retrieve all categories.

        :return: Dictionary of category_id to Category objects
        :rtype: dict
        """
        return self.categories

    def get_all_programs(self):
        """
        Retrieve all programs across all categories.

        :return: A list of all Program objects
        :rtype: list
        """
        programs = []
        for category in self.categories.values():
            programs.extend(category.get_all_programs())
        return programs

    def get_program_by_id(self, program_id):
        """
        Get a program by its unique ID across all categories.

        :param program_id: The unique ID of the program
        :type program_id: str
        :return: The Program object if found, else None
        :rtype: object or None
        """
        for category in self.categories.values():
            program = category.get_program_by_id(program_id)
            if program:
                return program
        return None

    def search_programs(self, query):
        """
        Search for programs by name or description.

        :param query: The search query string
        :type query: str
        :return: A list of matching Program objects
        :rtype: list
        """
        query = query.lower()
        results = []

        for program in self.get_all_programs():
            name = getattr(program, "program_name", "").lower()

            if hasattr(program, "get_description"):
                description = program.get_description().lower()
            else:
                description = ""

            if query in name or query in description:
                results.append(program)

        return results

    def get_statistics(self):
        """
        Calculate and return statistics for all categories.

        :return: A list of category statistics
        :rtype: list
        """
        stats = []

        for category_id, category in self.categories.items():
            stats.append(
                {
                    "category_id": category_id,
                    "name": category.get_name(),
                    "program_count": category.get_program_count(),
                    "metrics": category.get_aggregated_metrics(),
                }
            )

        return stats
