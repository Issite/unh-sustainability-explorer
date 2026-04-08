"""Waste and recycling program model for UNH sustainability programs."""

from src.programs.sustainability_program import SustainabilityProgram


class WasteProgram(SustainabilityProgram):
    """
    Represents a waste and recycling sustainability program.

    Extends SustainabilityProgram with waste-specific attributes
    like operational strategies, collection processes, and
    waste diversion metrics.
    """

    def __init__(self, program_data):
        """
        Initialize a waste program.

        Args:
            program_data (dict): Dictionary containing program information
        """
        # Handle full_description field (waste programs use this instead of description)
        if 'full_description' in program_data and 'description' not in program_data:
            program_data['description'] = program_data['full_description']

        super().__init__(program_data)

        # Common waste program fields
        self.key_metrics = program_data.get('key_metrics', {})
        self.how_it_works = program_data.get('how_it_works', {})

        # T2T and diversion programs
        self.program_impact = program_data.get('program_impact', {})

        # Recycling system fields
        self.system_components = program_data.get('system_components', {})
        self.challenges = program_data.get('challenges', {})

        # Zero waste fields
        self.operational_strategy = program_data.get('operational_strategy', {})

        # Waste reduction programs
        self.program_components = program_data.get('program_components', {})
        self.environmental_benefits = program_data.get('environmental_benefits', {})

        # Electronic waste programs
        self.collection_process = program_data.get('collection_process', {})
        self.accepted_items = program_data.get('accepted_items', {})
        self.collection_details = program_data.get('collection_details', {})
        self.program_benefits = program_data.get('program_benefits', {})

        # Hazardous waste management
        self.waste_categories = program_data.get('waste_categories', {})
        self.program_services = program_data.get('program_services', {})

        # Zero waste events
        self.event_components = program_data.get('event_components', {})

    def display_detailed(self):
        """
        Display comprehensive program information.

        Returns:
            str: Formatted detailed program information
        """
        output = self._build_header()
        output += self._build_basic_info()
        output += self._build_description()

        # Add sections based on available data
        output += self._build_how_it_works()
        output += self._build_operational_strategy()
        output += self._build_system_components()
        output += self._build_program_components()
        output += self._build_event_components()
        output += self._build_collection_process()
        output += self._build_collection_details()
        output += self._build_accepted_items()
        output += self._build_waste_categories()
        output += self._build_program_services()
        output += self._build_key_metrics()
        output += self._build_program_impact()
        output += self._build_program_benefits()
        output += self._build_environmental_benefits()
        output += self._build_challenges()
        output += self._build_sources()

        return output

    def _build_header(self):
        """Build header section."""
        return "=" * 70 + f"\n{self.program_name}\n" + "=" * 70 + "\n"

    def _build_basic_info(self):
        """Build basic information section."""
        info = f"\nProgram ID: {self.program_id}\n"
        info += f"Category: {self.category}\n"
        info += f"Subcategory: {self.subcategory}\n"
        info += f"Status: {self.status}\n"
        if self.launch_date:
            info += f"Launch Date: {self.launch_date}\n"
        return info

    def _build_description(self):
        """Build description section."""
        return f"\nDescription:\n{self.description}\n"

    def _build_how_it_works(self):
        """Build how it works section."""
        if not self.how_it_works:
            return ""
        output = "\nHow It Works:\n"
        for key, value in self.how_it_works.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_operational_strategy(self):
        """Build operational strategy section."""
        if not self.operational_strategy:
            return ""
        output = "\nOperational Strategy:\n"
        for key, value in self.operational_strategy.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_system_components(self):
        """Build system components section."""
        if not self.system_components:
            return ""
        output = "\nSystem Components:\n"
        for key, value in self.system_components.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_program_components(self):
        """Build program components section."""
        if not self.program_components:
            return ""
        output = "\nProgram Components:\n"
        for key, value in self.program_components.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_event_components(self):
        """Build event components section."""
        if not self.event_components:
            return ""
        output = "\nEvent Components:\n"
        for key, value in self.event_components.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_collection_process(self):
        """Build collection process section."""
        if not self.collection_process:
            return ""
        output = "\nCollection Process:\n"
        for key, value in self.collection_process.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_collection_details(self):
        """Build collection details section."""
        if not self.collection_details:
            return ""
        output = "\nCollection Details:\n"
        for key, value in self.collection_details.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_accepted_items(self):
        """Build accepted items section."""
        if not self.accepted_items:
            return ""
        output = "\nAccepted Items:\n"
        for key, value in self.accepted_items.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_waste_categories(self):
        """Build waste categories section."""
        if not self.waste_categories:
            return ""
        output = "\nWaste Categories:\n"
        for key, value in self.waste_categories.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_program_services(self):
        """Build program services section."""
        if not self.program_services:
            return ""
        output = "\nProgram Services:\n"
        for key, value in self.program_services.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_key_metrics(self):
        """Build key metrics section."""
        if not self.key_metrics:
            return ""
        output = "\nKey Metrics:\n"
        for key, value in self.key_metrics.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_program_impact(self):
        """Build program impact section."""
        if not self.program_impact:
            return ""
        output = "\nProgram Impact:\n"
        for key, value in self.program_impact.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_program_benefits(self):
        """Build program benefits section."""
        if not self.program_benefits:
            return ""
        output = "\nProgram Benefits:\n"
        for key, value in self.program_benefits.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_environmental_benefits(self):
        """Build environmental benefits section."""
        if not self.environmental_benefits:
            return ""
        output = "\nEnvironmental Benefits:\n"
        for key, value in self.environmental_benefits.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_challenges(self):
        """Build challenges section."""
        if not self.challenges:
            return ""
        output = "\nChallenges:\n"
        for key, value in self.challenges.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_sources(self):
        """Build sources section."""
        if not self.sources:
            return ""
        output = "\nSources:\n"
        for source in self.sources:
            output += f"  - {source}\n"
        return output
