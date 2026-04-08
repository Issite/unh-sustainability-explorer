"""EnergyProgram class for Energy & Climate sustainability programs."""

from src.programs.sustainability_program import SustainabilityProgram

# Attribute configurations for energy programs
ENERGY_DICT_ATTRS = [
    'key_metrics', 'how_it_works', 'implementation_strategy',
    'strategic_components', 'procurement_strategy', 'funded_projects',
    'responsibilities', 'achievements', 'platform_capabilities',
    'impact', 'market_transformation',
]


class EnergyProgram(SustainabilityProgram):
    """
    Represents an Energy & Climate sustainability program.

    Extends SustainabilityProgram with energy-specific attributes.
    """

    def __init__(self, program_data):
        """Initialize an Energy & Climate program from JSON data."""
        super().__init__(program_data)
        self._init_dict_attrs(program_data)
        self.environmental_impact = program_data.get('environmental_benefits', {})

    def _init_dict_attrs(self, program_data):
        """Initialize dictionary-type attributes."""
        for attr in ENERGY_DICT_ATTRS:
            setattr(self, attr, program_data.get(attr, {}))

    def get_energy_metrics(self):
        """Return all energy-related metrics."""
        return self.key_metrics

    def get_environmental_benefits(self):
        """Return list of environmental benefits."""
        return list(self.environmental_impact.values())

    def display_detailed(self):
        """Return detailed program information with all sections."""
        details = f"{self.display_summary()}\n"
        details += self._build_dict_sections()
        details += self._build_metrics_section()
        details += self._build_environmental_section()
        return details

    def _build_dict_sections(self):
        """Build all dictionary-type sections."""
        sections = [
            ('how_it_works', 'How It Works'),
            ('implementation_strategy', 'Implementation Strategy'),
            ('strategic_components', 'Strategic Components'),
            ('procurement_strategy', 'Procurement Strategy'),
            ('funded_projects', 'Funded Projects'),
            ('responsibilities', 'Responsibilities'),
            ('achievements', 'Achievements'),
            ('platform_capabilities', 'Platform Capabilities'),
            ('impact', 'Impact'),
            ('market_transformation', 'Market Transformation'),
        ]
        output = ""
        for attr, title in sections:
            value = getattr(self, attr, {})
            if value:
                output += f"\n{title}:\n{self._format_dict(value)}\n"
        return output

    def _build_metrics_section(self):
        """Build key metrics section."""
        if not self.key_metrics:
            return ""
        return f"\nKey Metrics:\n{self._format_dict(self.key_metrics)}\n"

    def _build_environmental_section(self):
        """Build environmental benefits section."""
        if not self.environmental_impact:
            return ""
        return f"\nEnvironmental Benefits:\n{self._format_dict(self.environmental_impact)}"

    def _format_dict(self, data):
        """Format dictionary as readable bullet list."""
        if not data:
            return "  - No data available"
        return '\n'.join(f"  - {key}: {value}" for key, value in data.items())
