class SustainabilityProgram:
    """Base class for all sustainability programs."""
    
    def __init__(self, program_data):
        """Initialize from parsed JSON dictionary."""
        # Required fields
        self.program_id = program_data['program_id']
        self.program_name = program_data['program_name']
        self.category = program_data['category']
        self.description = program_data.get('full_description', '')
        
        # Optional fields with defaults
        self.subcategory = program_data.get('subcategory', '')
        self.status = program_data.get('status', 'Unknown')
        self.launch_date = program_data.get('launch_date', '')
        self.related_programs = program_data.get('related_programs', [])
        self.sources = program_data.get('sources', [])
    
    def get_category(self):
        """Return program category."""
        print(f"Getting category for program {self.program_id}: {self.category}")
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
        return f"""Program ID: {self.program_id}
            Name: {self.program_name}
            Category: {self.category}
            Status: {self.status}
            Description: {self.description[:200]}...
            """
    
    def validate_data(self):
        """Check if required fields are present."""
        return bool(self.program_id and self.program_name and self.category)