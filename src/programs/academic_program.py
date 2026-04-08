"""Academic program model for UNH sustainability programs."""

from src.programs.sustainability_program import SustainabilityProgram

# Attribute configurations
ACADEMIC_DICT_ATTRS = [
    'program_structure', 'eligibility', 'requirements', 'special_features',
    'curriculum_features', 'unique_requirements', 'financial_benefits',
    'development_history', 'educational_integration', 'impact_metrics',
    'leadership', 'professorships', 'student_engagement', 'programs',
    'educational_benefits', 'nems_network', 'policy_initiatives',
]

ACADEMIC_LIST_ATTRS = [
    'learning_outcomes', 'international_opportunities', 'focus_areas',
    'key_features', 'key_initiatives', 'research_areas', 'resources_provided',
    'research_publications', 'research_outputs',
]

ACADEMIC_STR_ATTRS = [
    'degree_type', 'career_preparation', 'target_audience', 'student_outcomes',
    'academic_coordinator', 'career_relevance', 'complementary_majors',
    'collaboration', 'career_paths', 'establishment', 'mission', 'founding',
    'partnerships', 'coordination',
]


class AcademicProgram(SustainabilityProgram):
    """
    Represents an academic or research sustainability program.

    Extends SustainabilityProgram with academic-specific attributes.
    """

    def __init__(self, program_data):
        """Initialize an academic program."""
        super().__init__(program_data)
        self._init_dict_attrs(program_data)
        self._init_list_attrs(program_data)
        self._init_str_attrs(program_data)

    def _init_dict_attrs(self, program_data):
        """Initialize dictionary-type attributes."""
        for attr in ACADEMIC_DICT_ATTRS:
            setattr(self, attr, program_data.get(attr, {}))

    def _init_list_attrs(self, program_data):
        """Initialize list-type attributes."""
        for attr in ACADEMIC_LIST_ATTRS:
            setattr(self, attr, program_data.get(attr, []))

    def _init_str_attrs(self, program_data):
        """Initialize string-type attributes."""
        for attr in ACADEMIC_STR_ATTRS:
            setattr(self, attr, program_data.get(attr, ''))

    def display_detailed(self):
        """Display comprehensive program information."""
        output = self._build_header()
        output += self._build_basic_info()
        output += self._build_string_sections()
        output += self._build_dict_sections()
        output += self._build_list_sections()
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
        info += f"\nDescription:\n{self.description}\n"
        return info

    def _build_string_sections(self):
        """Build all string-type sections."""
        sections = [
            ('degree_type', 'Degree Type', False),
            ('establishment', 'Establishment', False),
            ('mission', 'Mission', True),
            ('collaboration', 'Collaboration', True),
            ('academic_coordinator', 'Academic Coordinator', False),
            ('founding', 'Founding', False),
            ('coordination', 'Coordination', True),
        ]
        output = ""
        for attr, title, multiline in sections:
            value = getattr(self, attr, '')
            if value:
                output += self._format_string(title, value, multiline)
        return output

    def _format_string(self, title, value, multiline):
        """Format a string section."""
        if multiline:
            return f"\n{title}:\n{value}\n"
        return f"\n{title}: {value}\n"

    def _build_dict_sections(self):
        """Build all dictionary-type sections."""
        sections = [
            ('program_structure', 'Program Structure'),
            ('curriculum_features', 'Curriculum Features'),
            ('eligibility', 'Eligibility'),
            ('requirements', 'Requirements'),
            ('special_features', 'Special Features'),
            ('unique_requirements', 'Unique Requirements'),
            ('financial_benefits', 'Financial Benefits'),
            ('development_history', 'Development History'),
            ('educational_integration', 'Educational Integration'),
            ('impact_metrics', 'Impact Metrics'),
            ('leadership', 'Leadership'),
            ('professorships', 'Professorships'),
            ('student_engagement', 'Student Engagement'),
            ('programs', 'Programs'),
            ('educational_benefits', 'Educational Benefits'),
            ('nems_network', 'NEMS Network'),
            ('policy_initiatives', 'Policy Initiatives'),
        ]
        output = ""
        for attr, title in sections:
            value = getattr(self, attr, {})
            if value:
                output += self._format_dict(title, value)
        return output

    def _format_dict(self, title, data):
        """Format a dictionary section."""
        output = f"\n{title}:\n"
        for key, val in data.items():
            output += f"  {key.replace('_', ' ').title()}: {val}\n"
        return output

    def _build_list_sections(self):
        """Build all list-type sections."""
        sections = [
            ('learning_outcomes', 'Learning Outcomes'),
            ('focus_areas', 'Focus Areas'),
            ('international_opportunities', 'International Opportunities'),
            ('key_features', 'Key Features'),
            ('key_initiatives', 'Key Initiatives'),
            ('research_areas', 'Research Areas'),
            ('resources_provided', 'Resources Provided'),
            ('research_publications', 'Research Publications'),
            ('research_outputs', 'Research Outputs'),
        ]
        output = ""
        for attr, title in sections:
            value = getattr(self, attr, [])
            if value:
                output += self._format_list(title, value)
        # Handle partnerships (can be list or string)
        if self.partnerships:
            if isinstance(self.partnerships, list):
                output += self._format_list("Partnerships", self.partnerships)
            else:
                output += f"\nPartnerships:\n{self.partnerships}\n"
        return output

    def _format_list(self, title, data):
        """Format a list section."""
        output = f"\n{title}:\n"
        for item in data:
            output += f"  - {item}\n"
        return output

    def _build_sources(self):
        """Build sources section."""
        if not self.sources:
            return ""
        return self._format_list("Sources", self.sources)
