"""Transportation program model for UNH sustainability programs."""

from src.programs.sustainability_program import SustainabilityProgram


class TransportationProgram(SustainabilityProgram):
    """
    Represents a transportation-related sustainability program.

    Extends SustainabilityProgram with transportation-specific attributes
    like fleet details, key features, operational details, and infrastructure.
    """

    def __init__(self, program_data):
        """
        Initialize a transportation program.

        Args:
            program_data (dict): Dictionary containing program information
        """
        super().__init__(program_data)

        # Common transportation fields
        self.key_metrics = program_data.get('key_metrics', {})
        self.environmental_impact = program_data.get('environmental_benefits', '')

        # Transit-specific fields
        self.key_features = program_data.get('key_features', [])
        self.fleet_composition = program_data.get('fleet_composition', {})
        self.fare_structure = program_data.get('fare_structure', {})

        # Bike share and active transportation
        self.operational_details = program_data.get('operational_details', {})
        self.program_history = program_data.get('program_history', '')
        self.partnerships = program_data.get('partnerships', [])
        self.funding_sources = program_data.get('funding_sources', [])

        # Fleet management
        self.key_components = program_data.get('key_components', [])
        self.fleet_improvements = program_data.get('fleet_improvements', {})
        self.program_features = program_data.get('program_features', [])

        # Car sharing
        self.vehicle_details = program_data.get('vehicle_details', {})
        self.membership_structure = program_data.get('membership_structure', {})
        self.eligibility = program_data.get('eligibility', {})

        # Policy and governance
        self.key_responsibilities = program_data.get('key_responsibilities', [])
        self.strategic_goals = program_data.get('strategic_goals', [])
        self.achievements = program_data.get('achievements', {})

        # Infrastructure
        self.infrastructure_improvements = program_data.get('infrastructure_improvements', [])

        # Environmental impact (string version for some programs)
        if not self.environmental_impact:
            self.environmental_impact = program_data.get('environmental_impact', '')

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
        output += self._build_key_features()
        output += self._build_fleet_composition()
        output += self._build_fare_structure()
        output += self._build_operational_details()
        output += self._build_key_components()
        output += self._build_program_features()
        output += self._build_fleet_improvements()
        output += self._build_vehicle_details()
        output += self._build_membership_structure()
        output += self._build_eligibility()
        output += self._build_key_responsibilities()
        output += self._build_strategic_goals()
        output += self._build_achievements()
        output += self._build_infrastructure()
        output += self._build_key_metrics()
        output += self._build_environmental_impact()
        output += self._build_partnerships()
        output += self._build_funding_sources()
        output += self._build_program_history()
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

    def _build_key_features(self):
        """Build key features section."""
        if not self.key_features:
            return ""
        output = "\nKey Features:\n"
        for feature in self.key_features:
            output += f"  - {feature}\n"
        return output

    def _build_fleet_composition(self):
        """Build fleet composition section."""
        if not self.fleet_composition:
            return ""
        output = "\nFleet Composition:\n"
        for key, value in self.fleet_composition.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_fare_structure(self):
        """Build fare structure section."""
        if not self.fare_structure:
            return ""
        output = "\nFare Structure:\n"
        for key, value in self.fare_structure.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_operational_details(self):
        """Build operational details section."""
        if not self.operational_details:
            return ""
        output = "\nOperational Details:\n"
        for key, value in self.operational_details.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_key_components(self):
        """Build key components section."""
        if not self.key_components:
            return ""
        output = "\nKey Components:\n"
        for component in self.key_components:
            output += f"  - {component}\n"
        return output

    def _build_program_features(self):
        """Build program features section."""
        if not self.program_features:
            return ""
        output = "\nProgram Features:\n"
        for feature in self.program_features:
            output += f"  - {feature}\n"
        return output

    def _build_fleet_improvements(self):
        """Build fleet improvements section."""
        if not self.fleet_improvements:
            return ""
        output = "\nFleet Improvements:\n"
        for key, value in self.fleet_improvements.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_vehicle_details(self):
        """Build vehicle details section."""
        if not self.vehicle_details:
            return ""
        output = "\nVehicle Details:\n"
        for key, value in self.vehicle_details.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_membership_structure(self):
        """Build membership structure section."""
        if not self.membership_structure:
            return ""
        output = "\nMembership Structure:\n"
        for key, value in self.membership_structure.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_eligibility(self):
        """Build eligibility section."""
        if not self.eligibility:
            return ""
        output = "\nEligibility:\n"
        for key, value in self.eligibility.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_key_responsibilities(self):
        """Build key responsibilities section."""
        if not self.key_responsibilities:
            return ""
        output = "\nKey Responsibilities:\n"
        for responsibility in self.key_responsibilities:
            output += f"  - {responsibility}\n"
        return output

    def _build_strategic_goals(self):
        """Build strategic goals section."""
        if not self.strategic_goals:
            return ""
        output = "\nStrategic Goals:\n"
        for goal in self.strategic_goals:
            output += f"  - {goal}\n"
        return output

    def _build_achievements(self):
        """Build achievements section."""
        if not self.achievements:
            return ""
        output = "\nAchievements:\n"
        for key, value in self.achievements.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_infrastructure(self):
        """Build infrastructure improvements section."""
        if not self.infrastructure_improvements:
            return ""
        output = "\nInfrastructure Improvements:\n"
        for improvement in self.infrastructure_improvements:
            output += f"  - {improvement}\n"
        return output

    def _build_key_metrics(self):
        """Build key metrics section."""
        if not self.key_metrics:
            return ""
        output = "\nKey Metrics:\n"
        for key, value in self.key_metrics.items():
            output += f"  {key.replace('_', ' ').title()}: {value}\n"
        return output

    def _build_environmental_impact(self):
        """Build environmental impact section."""
        if not self.environmental_impact:
            return ""
        output = "\nEnvironmental Impact:\n"
        if isinstance(self.environmental_impact, dict):
            for key, value in self.environmental_impact.items():
                output += f"  {key.replace('_', ' ').title()}: {value}\n"
        else:
            output += f"  {self.environmental_impact}\n"
        return output

    def _build_partnerships(self):
        """Build partnerships section."""
        if not self.partnerships:
            return ""
        output = "\nPartnerships:\n"
        for partner in self.partnerships:
            output += f"  - {partner}\n"
        return output

    def _build_funding_sources(self):
        """Build funding sources section."""
        if not self.funding_sources:
            return ""
        output = "\nFunding Sources:\n"
        for source in self.funding_sources:
            output += f"  - {source}\n"
        return output

    def _build_program_history(self):
        """Build program history section."""
        if not self.program_history:
            return ""
        return f"\nProgram History:\n{self.program_history}\n"

    def _build_sources(self):
        """Build sources section."""
        if not self.sources:
            return ""
        output = "\nSources:\n"
        for source in self.sources:
            output += f"  - {source}\n"
        return output
