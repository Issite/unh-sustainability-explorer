from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class SustainabilityProgram(db.Model):
    """Base class for sustainability programs."""

    __tablename__ = 'sustainability_programs'

    id = db.Column(db.String, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=True)

    # Optional fields
    subcategory = db.Column(db.String, nullable=True)
    status = db.Column(db.String, nullable=True)
    launch_date = db.Column(db.String, nullable=True)
    related_programs = db.Column(db.PickleType, nullable=True)  # Store list of related program IDs
    sources = db.Column(db.PickleType, nullable=True)  # Store list of source URLs

    # Additional fields
    additional_info = db.Column(db.PickleType, nullable=True)  # Store dict of additional info

    def __init__(self, program_data):
        """Initialize a sustainability program from JSON data."""
        self.id = program_data.get('program_id')
        self.name = program_data.get('program_name')
        self.category = program_data.get('category')
        self.description = program_data.get('description', '')
        
        self.subcategory = program_data.get('subcategory', '')
        self.status = program_data.get('status', 'Unknown')
        self.launch_date = program_data.get('launch_date', '')
        self.related_programs = program_data.get('related_programs', [])
        self.sources = program_data.get('sources', [])

        self.additional_info = {k: v for k, v in program_data.items() if k not in {'program_id', 'program_name', 'category', 'full_description', 'subcategory', 'status', 'launch_date', 'related_programs', 'sources'}}

    def get_id(self):
        """Return program ID."""
        return self.id
    
    def get_name(self):
        """Return program name."""
        return self.name

    def get_category(self):
        """Return program category."""
        return self.category
    
    def get_description(self):
        """Return program description."""
        return self.description
    
    def get_related_programs(self):
        """Return list of related program IDs."""
        return self.related_programs
    
    def get_metrics(self):
        """Return metrics (to be overridden by subclasses)."""
        return {}
    
    def display_summary(self):
        """Return formatted program summary."""
        return f"""Program ID: {self.id}
            Name: {self.name}
            Category: {self.category}
            Status: {self.status}
            Description: {self.description[:200]}...
            """


class Category(db.Model):
    """Class representing a sustainability category."""

    __tablename__ = 'categories'

    id = db.Column(db.String, primary_key=True)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=True)
    programs = db.Column(db.Integer, default=0)

    def __init__(self, id, name, description):
        self.id = id
        self.name = name
        self.description = description
        self.programs = 0

    def get_id(self):
        """Return category ID."""
        return self.id

    def get_name(self):
        """Return category name."""
        return self.name
    
    def get_description(self):
        """Return category description."""
        return self.description
    
    def get_program_count(self):
        """Return number of programs in this category."""
        return self.programs
    
    def add_program(self):
        """Increment program count for this category."""
        self.programs += 1

class User(db.Model, UserMixin):
    """Class representing a user."""

    __tablename__ = 'users'

    id = db.Column(db.String, primary_key=True)
    username = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    scores = db.Column(db.PickleType, nullable=True)  # Store dict of quiz scores

    def __init__(self, user_id, username, password_hash):
        self.id = user_id
        self.username = username
        self.password_hash = password_hash
        self.scores = {}
