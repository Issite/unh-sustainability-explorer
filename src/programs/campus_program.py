"""Campus and community program model for UNH sustainability programs."""

from src.programs.sustainability_program import SustainabilityProgram

# Attribute configurations
CAMPUS_DICT_ATTRS = [
    'planning_guidelines', 'achievements', 'sustainable_practices',
    'key_achievements', 'program_structure', 'impact_areas',
    'recognition_benefits', 'impact_metrics', 'notable_recipients',
    'certifications', 'employment_details', 'program_impacts',
    'programs_offered', 'event_types', 'special_features',
]

CAMPUS_LIST_ATTRS = [
    'responsibilities', 'topics_covered', 'participating_halls',
    'campaign_requirements', 'collaborative_departments', 'internship_positions',
    'learning_outcomes', 'award_categories', 'partnerships', 'special_events',
    'campus_partnerships', 'activities', 'faculty_staff_incentives',
    'typical_activities',
]

CAMPUS_STR_ATTRS = [
    'policy_commitment', 'stars_rating', 'stars_history', 'governance',
    'reporting_framework', 'partnership', 'mission', 'certification_date',
    'student_leadership', 'integration_benefits', 'launch_year',
    'coordination', 'framework', 'establishment', 'role', 'composition',
    'working_approach', 'reporting', 'integration', 'timing',
]


class CampusProgram(SustainabilityProgram):
    """
    Represents a campus and community sustainability program.

    Extends SustainabilityProgram with campus-specific attributes.
    """

    def __init__(self, program_data):
        """Initialize a campus program."""
        super().__init__(program_data)
        self._init_dict_attrs(program_data)
        self._init_list_attrs(program_data)
        self._init_str_attrs(program_data)

    def _init_dict_attrs(self, program_data):
        """Initialize dictionary-type attributes."""
        for attr in CAMPUS_DICT_ATTRS:
            setattr(self, attr, program_data.get(attr, {}))

    def _init_list_attrs(self, program_data):
        """Initialize list-type attributes."""
        for attr in CAMPUS_LIST_ATTRS:
            setattr(self, attr, program_data.get(attr, []))

    def _init_str_attrs(self, program_data):
        """Initialize string-type attributes."""
        for attr in CAMPUS_STR_ATTRS:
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
            ('policy_commitment', 'Policy Commitment', True),
            ('stars_rating', 'STARS Rating', False),
            ('stars_history', 'STARS History', False),
            ('certification_date', 'Certification Date', False),
            ('launch_year', 'Launch Year', False),
            ('establishment', 'Establishment', False),
            ('partnership', 'Partnership', True),
            ('mission', 'Mission', True),
            ('role', 'Role', True),
            ('governance', 'Governance', True),
            ('composition', 'Composition', True),
            ('working_approach', 'Working Approach', True),
            ('student_leadership', 'Student Leadership', True),
            ('coordination', 'Coordination', False),
            ('reporting_framework', 'Reporting Framework', False),
            ('reporting', 'Reporting', False),
            ('framework', 'Framework', False),
            ('integration_benefits', 'Integration Benefits', True),
            ('integration', 'Integration', False),
            ('timing', 'Timing', False),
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
            ('planning_guidelines', 'Planning Guidelines'),
            ('program_structure', 'Program Structure'),
            ('employment_details', 'Employment Details'),
            ('event_types', 'Event Types'),
            ('achievements', 'Achievements'),
            ('certifications', 'Certifications'),
            ('sustainable_practices', 'Sustainable Practices'),
            ('key_achievements', 'Key Achievements'),
            ('impact_areas', 'Impact Areas'),
            ('recognition_benefits', 'Recognition Benefits'),
            ('impact_metrics', 'Impact Metrics'),
            ('notable_recipients', 'Notable Recipients'),
            ('program_impacts', 'Program Impacts'),
            ('programs_offered', 'Programs Offered'),
            ('special_features', 'Special Features'),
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
            if isinstance(val, list):
                output += f"  {key.replace('_', ' ').title()}:\n"
                for item in val:
                    output += f"    - {item}\n"
            elif isinstance(val, dict):
                output += f"  {key.replace('_', ' ').title()}:\n"
                for sub_key, sub_val in val.items():
                    output += f"    {sub_key.replace('_', ' ').title()}: {sub_val}\n"
            else:
                output += f"  {key.replace('_', ' ').title()}: {val}\n"
        return output

    def _build_list_sections(self):
        """Build all list-type sections."""
        sections = [
            ('responsibilities', 'Responsibilities'),
            ('topics_covered', 'Topics Covered'),
            ('campaign_requirements', 'Campaign Requirements'),
            ('award_categories', 'Award Categories'),
            ('internship_positions', 'Internship Positions'),
            ('learning_outcomes', 'Learning Outcomes'),
            ('collaborative_departments', 'Collaborative Departments'),
            ('partnerships', 'Partnerships'),
            ('campus_partnerships', 'Campus Partnerships'),
            ('participating_halls', 'Participating Halls'),
            ('special_events', 'Special Events'),
            ('typical_activities', 'Typical Activities'),
            ('activities', 'Activities'),
            ('faculty_staff_incentives', 'Faculty/Staff Incentives'),
        ]
        output = ""
        for attr, title in sections:
            value = getattr(self, attr, [])
            if value:
                output += self._format_list(title, value)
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
