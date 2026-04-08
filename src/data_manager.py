"""Data manager  to load and manage sustainability data from JSON files."""
import json
from pathlib import Path
from sqlalchemy import inspect
from src.models.data_models import db, SustainabilityProgram, Category
from src.programs.food_program import FoodProgram
from src.programs.energy_program import EnergyProgram
from src.programs.waste_program import WasteProgram
from src.programs.transportation_program import TransportationProgram
from src.programs.academic_program import AcademicProgram
from src.programs.campus_program import CampusProgram

DATA_PATH = Path(__file__).resolve().parents[1] / "data"


class DataManager:
    """Handles loading and accessing sustainability data."""

    def load_data(self):
        """
        Load all JSON data into Category and Program objects.

        This should hopefully be obsolete at some point when database is done.
        I'll leave it in for posterity, might be useful for updating data.

        :return: None
        """
        
        files = {
            "dining": "food-dinning.json",
            "power": "energy-climate.json",
            "recycling": "waste-recycling.json",
            "transit": "transportation.json",
            "library": "academics-research.json",
            "community": "campus-community.json",
        }

        inspector = inspect(db.engine)
        if inspector.get_table_names():
            print("Database already has tables. Skipping data loading.")
            # return

        for category_id, filename in files.items():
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

            category = Category(id=category_id, name=name, description=description)

            for program_dict in data.get("programs", []):
                program = SustainabilityProgram(program_dict)
                # Check if the program already exists in the database
                existing_program = db.session.query(SustainabilityProgram).filter_by(id=program.id).first()
                if existing_program:
                    continue  # Skip if the program already exists
                db.session.add(program)
                category.add_program()
                print(f"Added program {program.id} to database.")
            
            existing_category = db.session.query(Category).filter_by(id=category.id).first()
            if existing_category:
                continue  # Skip if the category already exists
            db.session.add(category)

        db.session.commit()

    def get_all_categories(self):
        """
        Retrieve all categories.

        :return: Dictionary of category_id to Category objects
        :rtype: dict
        """
        return db.session.query(Category).all()

    def get_all_programs(self):
        """
        Retrieve all programs across all categories.

        :return: A list of all Program objects
        :rtype: list
        """
        programs = db.session.query(SustainabilityProgram).all()
        return programs

    def get_program_by_id(self, program_id):
        """
        Get a program by its unique ID across all categories.

        :param program_id: The unique ID of the program
        :type program_id: str
        :return: The Program object if found, else None
        :rtype: object or None
        """
        program = db.session.query(SustainabilityProgram).filter_by(id=program_id).first()
        if program:
            return program
        return None

    def search_programs(self, category_id, keyword):
        """
        Search for programs by name or description.

        :param category_id: The category to filter by (optional)
        :type category_id: str or None
        :param keyword: The search query string (optional)
        :type keyword: str or None
        :return: A list of matching Program objects
        :rtype: list
        """
        keyword = keyword.lower() if keyword else ""

        if category_id:
            if not (category := db.session.query(Category).filter_by(id=category_id).first()):
                return []
            results = db.session.query(SustainabilityProgram).filter(
                (SustainabilityProgram.category == category.get_name()) & (
                    SustainabilityProgram.name.ilike(f"%{keyword}%") | SustainabilityProgram.description.ilike(f"%{keyword}%")
                )
            ).all()
        else:
            results = db.session.query(SustainabilityProgram).filter(
                (SustainabilityProgram.name.ilike(f"%{keyword}%")) | (SustainabilityProgram.description.ilike(f"%{keyword}%"))
            ).all()

        return results

    def get_statistics(self):
        """
        Calculate and return statistics for all categories.

        :return: A list of category statistics
        :rtype: list
        """
        stats = []

        for category in db.session.query(Category).all():
            stats.append(
                {
                    "category_id": category.id,
                    "name": category.get_name(),
                    "program_count": category.get_program_count(),
                    "metrics": category.get_aggregated_metrics(),
                }
            )

        return stats
