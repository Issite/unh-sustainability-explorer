"""Navigator class for browsing sustainability programs."""

from models.menu import Menu
from models.menu_item import MenuItem
from models.category import Category

# Section configurations for program details menu
DICT_SECTIONS = [
    ('implementation_strategy', 'Implementation Strategy'),
    ('strategic_components', 'Strategic Components'),
    ('fleet_composition', 'Fleet Composition'),
    ('fare_structure', 'Fare Structure'),
    ('operational_details', 'Operational Details'),
    ('fleet_improvements', 'Fleet Improvements'),
    ('vehicle_details', 'Vehicle Details'),
    ('membership_structure', 'Membership Structure'),
    ('eligibility', 'Eligibility'),
    ('achievements', 'Achievements'),
    ('operational_strategy', 'Operational Strategy'),
    ('system_components', 'System Components'),
    ('program_components', 'Program Components'),
    ('event_components', 'Event Components'),
    ('collection_process', 'Collection Process'),
    ('collection_details', 'Collection Details'),
    ('accepted_items', 'Accepted Items'),
    ('waste_categories', 'Waste Categories'),
    ('program_services', 'Program Services'),
    ('program_impact', 'Program Impact'),
    ('program_benefits', 'Program Benefits'),
    ('challenges', 'Challenges'),
    ('program_structure', 'Program Structure'),
    ('curriculum_features', 'Curriculum Features'),
    ('special_features', 'Special Features'),
    ('unique_requirements', 'Unique Requirements'),
    ('financial_benefits', 'Financial Benefits'),
    ('development_history', 'Development History'),
    ('educational_integration', 'Educational Integration'),
    ('impact_metrics', 'Impact Metrics'),
    ('leadership', 'Leadership'),
    ('professorships', 'Professorships'),
    ('student_engagement', 'Student Engagement'),
    ('programs', 'Programs Offered'),
    ('educational_benefits', 'Educational Benefits'),
    ('nems_network', 'NEMS Network'),
    ('policy_initiatives', 'Policy Initiatives'),
    ('planning_guidelines', 'Planning Guidelines'),
    ('certifications', 'Certifications'),
    ('key_achievements', 'Key Achievements'),
    ('recognition_benefits', 'Recognition Benefits'),
    ('notable_recipients', 'Notable Recipients'),
    ('program_impacts', 'Program Impacts'),
    ('impact_areas', 'Impact Areas'),
    ('programs_offered', 'Programs Offered'),
    ('employment_details', 'Employment Details'),
    ('event_types', 'Event Types'),
]

LIST_SECTIONS = [
    ('key_features', 'Key Features'),
    ('key_components', 'Key Components'),
    ('program_features', 'Program Features'),
    ('key_responsibilities', 'Key Responsibilities'),
    ('strategic_goals', 'Strategic Goals'),
    ('infrastructure_improvements', 'Infrastructure Improvements'),
    ('partnerships', 'Partnerships'),
    ('funding_sources', 'Funding Sources'),
    ('learning_outcomes', 'Learning Outcomes'),
    ('international_opportunities', 'International Opportunities'),
    ('key_initiatives', 'Key Initiatives'),
    ('research_areas', 'Research Areas'),
    ('resources_provided', 'Resources Provided'),
    ('research_publications', 'Research Publications'),
    ('research_outputs', 'Research Outputs'),
    ('award_categories', 'Award Categories'),
    ('internship_positions', 'Internship Positions'),
    ('campaign_requirements', 'Campaign Requirements'),
    ('collaborative_departments', 'Collaborative Departments'),
    ('participating_halls', 'Participating Halls'),
    ('topics_covered', 'Topics Covered'),
    ('special_events', 'Special Events'),
    ('typical_activities', 'Typical Activities'),
    ('campus_partnerships', 'Campus Partnerships'),
    ('faculty_staff_incentives', 'Faculty/Staff Incentives'),
]

TEXT_SECTIONS = [
    ('program_history', 'Program History'),
]


class Navigator:
    """
    Main navigation system for browsing sustainability programs.

    Manages categories, menus, search functionality, and user navigation.
    """

    def __init__(self):
        """Initialize the navigator with empty categories and menus."""
        self.categories = []
        self.breadcrumb = []
        self.root_menu = self._create_root_menu()
        self.current_menu = self.root_menu

    def _create_root_menu(self):
        """
        Create the main menu with navigation options.

        Returns:
            Menu: Root menu object
        """
        root = Menu("Sustainability Programs Navigator")
        root.add_item(MenuItem("Browse Programs", self._browse_programs))
        root.add_item(MenuItem("Search Programs", self._search_programs))
        root.add_item(MenuItem("View Statistics", self._view_statistics))
        return root

    def add_category(self, category):
        """
        Add a category to the navigator.

        Args:
            category (Category): Category to add
        """
        self.categories.append(category)

    def start(self):
        """Start the interactive navigation interface."""
        print("Welcome to the Sustainability Programs Navigator!")

        while True:
            selection = self.current_menu.get_selection()

            if selection is None:
                print("Thank you for using the Navigator!")
                break

            result = selection.execute()

            if result == "back":
                self.go_back()
            elif selection.submenu:
                self.go_forward(selection)

    def go_forward(self, item):
        """
        Navigate forward to a submenu.

        Args:
            item (MenuItem): Menu item containing submenu
        """
        if item.submenu:
            self.breadcrumb.append(self.current_menu)
            self.current_menu = item.submenu

    def go_back(self):
        """Navigate back to the previous menu."""
        if self.breadcrumb:
            self.current_menu = self.breadcrumb.pop()
        else:
            self.current_menu = self.root_menu

    def search(self, keyword):
        """
        Search for programs containing the keyword.

        Args:
            keyword (str): Search term

        Returns:
            list: Programs matching the keyword
        """
        results = []
        keyword_lower = keyword.lower()

        for category in self.categories:
            for program in category.get_all_programs():
                if (keyword_lower in program.program_name.lower() or
                        keyword_lower in program.description.lower()):
                    results.append(program)

        return results

    def _browse_programs(self):
        """Browse programs by category."""
        if not self.categories:
            print("No categories available.")
            return

        category_menu = Menu("Browse Programs", self.current_menu)

        for category in self.categories:
            count = category.get_program_count()
            category_menu.add_item(
                MenuItem(
                    f"{category.get_name()} ({count} programs)",
                    lambda c=category: self._show_category_programs(c)
                )
            )

        self.go_forward(MenuItem("Browse", submenu=category_menu))

    def _show_category_programs(self, category):
        """
        Show programs in a specific category.

        Args:
            category (Category): Category to display
        """
        programs = category.get_all_programs()
        if not programs:
            print(f"No programs in {category.get_name()}.")
            return

        programs_menu = Menu(f"{category.get_name()} Programs",
                           self.current_menu)

        for program in programs:
            programs_menu.add_item(
                MenuItem(
                    program.program_name,
                    lambda p=program: self._show_program_details(p)
                )
            )

        self.go_forward(MenuItem(category.get_name(), submenu=programs_menu))

    def _show_program_details(self, program):
        """
        Display detailed program information with interactive submenu.

        Args:
            program (SustainabilityProgram): Program to display
        """
        # Create interactive details menu for FoodProgram
        if hasattr(program, 'display_detailed'):
            details_menu = self._create_program_details_menu(program)
            self.go_forward(MenuItem(program.program_name, submenu=details_menu))
        else:
            # For non-Food programs, show simple summary
            print("\n" + "=" * 70)
            print(program.display_summary())
            print("=" * 70)
            input("\nPress Enter to continue...")

    def _create_program_details_menu(self, program):
        """
        Create interactive menu for exploring program details.

        Args:
            program: Program to create menu for

        Returns:
            Menu: Details menu with sections
        """
        menu = Menu(f"{program.program_name}", self.current_menu)

        self._add_overview_item(menu, program)
        self._add_how_it_works_item(menu, program)
        self._add_dict_section_items(menu, program)
        self._add_list_section_items(menu, program)
        self._add_text_section_items(menu, program)
        self._add_special_section_items(menu, program)
        self._add_footer_items(menu, program)

        return menu

    def _add_overview_item(self, menu, program):
        """Add overview menu item."""
        menu.add_item(MenuItem(
            "Overview",
            lambda p=program: self._show_program_overview(p)
        ))

    def _add_how_it_works_item(self, menu, program):
        """Add how it works menu item if available."""
        if hasattr(program, 'how_it_works') and program.how_it_works:
            menu.add_item(MenuItem(
                "How It Works",
                lambda p=program: self._show_program_how_it_works(p)
            ))

    def _add_dict_section_items(self, menu, program):
        """Add menu items for dictionary-type attributes."""
        self._add_section_items(menu, program, DICT_SECTIONS, 'dict')

    def _add_list_section_items(self, menu, program):
        """Add menu items for list-type attributes."""
        self._add_section_items(menu, program, LIST_SECTIONS, 'list')

    def _add_text_section_items(self, menu, program):
        """Add menu items for text-type attributes."""
        self._add_section_items(menu, program, TEXT_SECTIONS, 'text')

    def _add_special_section_items(self, menu, program):
        """Add menu items for special attributes like responsibilities."""
        if hasattr(program, 'responsibilities') and program.responsibilities:
            if isinstance(program.responsibilities, list):
                menu.add_item(MenuItem(
                    "Responsibilities",
                    lambda p=program: self._show_program_list_section(
                        p, "responsibilities", "Responsibilities"
                    )
                ))
            else:
                menu.add_item(MenuItem(
                    "Responsibilities",
                    lambda p=program: self._show_program_custom_section(
                        p, "responsibilities", "Responsibilities"
                    )
                ))

    def _add_section_items(self, menu, program, sections, section_type):
        """
        Add menu items for a list of sections.

        Args:
            menu (Menu): Menu to add items to
            program: Program object
            sections (list): List of (attribute, title) tuples
            section_type (str): Type of section ('dict', 'list', 'text')
        """
        for attr, title in sections:
            if hasattr(program, attr) and getattr(program, attr):
                self._add_single_section_item(menu, program, attr, title, section_type)

    def _add_single_section_item(self, menu, program, attr, title, section_type):
        """
        Add a single section menu item.

        Args:
            menu (Menu): Menu to add item to
            program: Program object
            attr (str): Attribute name
            title (str): Display title
            section_type (str): Type of section
        """
        if section_type == 'dict':
            menu.add_item(MenuItem(
                title,
                lambda p=program, a=attr, t=title: self._show_program_custom_section(p, a, t)
            ))
        elif section_type == 'list':
            menu.add_item(MenuItem(
                title,
                lambda p=program, a=attr, t=title: self._show_program_list_section(p, a, t)
            ))
        elif section_type == 'text':
            menu.add_item(MenuItem(
                title,
                lambda p=program, a=attr, t=title: self._show_program_text_section(p, a, t)
            ))

    def _add_footer_items(self, menu, program):
        """Add footer menu items (metrics, benefits, sources, view all)."""
        if hasattr(program, 'key_metrics') and program.key_metrics:
            menu.add_item(MenuItem(
                "Key Metrics & Impact",
                lambda p=program: self._show_program_metrics(p)
            ))

        if hasattr(program, 'environmental_impact') and program.environmental_impact:
            menu.add_item(MenuItem(
                "Environmental Benefits",
                lambda p=program: self._show_program_benefits(p)
            ))

        menu.add_item(MenuItem(
            "Sources & References",
            lambda p=program: self._show_program_sources(p)
        ))

        menu.add_item(MenuItem(
            "View All Information",
            lambda p=program: self._show_program_all(p)
        ))

    def _show_program_overview(self, program):
        """Show program overview section."""
        print("\n" + "=" * 70)
        print(f"OVERVIEW: {program.program_name}")
        print("=" * 70)
        print(f"\nProgram ID: {program.program_id}")
        print(f"Category: {program.category}")
        print(f"Subcategory: {program.subcategory}")
        print(f"Status: {program.status}")
        if program.launch_date:
            print(f"Launch Date: {program.launch_date}")
        print(f"\nDescription:\n{program.description}")
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_how_it_works(self, program):
        """Show how the program works."""
        print("\n" + "=" * 70)
        print(f"HOW IT WORKS: {program.program_name}")
        print("=" * 70)
        if program.how_it_works:
            for key, value in program.how_it_works.items():
                print(f"\n{key.replace('_', ' ').title()}:")
                print(f"  {value}")
        else:
            print("\nNo detailed process information available.")
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_metrics(self, program):
        """Show program metrics and impact data."""
        print("\n" + "=" * 70)
        print(f"KEY METRICS & IMPACT: {program.program_name}")
        print("=" * 70)
        if program.key_metrics:
            for key, value in program.key_metrics.items():
                print(f"\n{key.replace('_', ' ').title()}:")
                print(f"  {value}")
        else:
            print("\nNo metrics data available.")
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_benefits(self, program):
        """Show environmental benefits."""
        print("\n" + "=" * 70)
        print(f"ENVIRONMENTAL BENEFITS: {program.program_name}")
        print("=" * 70)
        if program.environmental_impact:
            for key, value in program.environmental_impact.items():
                print(f"\n{key.replace('_', ' ').title()}:")
                print(f"  {value}")
        else:
            print("\nNo environmental benefits data available.")
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_custom_section(self, program, attribute_name, title):
        """
        Show a custom program section dynamically (for dict attributes).

        Args:
            program: Program object
            attribute_name (str): Name of attribute to display
            title (str): Display title for the section
        """
        print("\n" + "=" * 70)
        print(f"{title.upper()}: {program.program_name}")
        print("=" * 70)

        data = getattr(program, attribute_name, {})
        if data:
            for key, value in data.items():
                print(f"\n{key.replace('_', ' ').title()}:")
                print(f"  {value}")
        else:
            print(f"\nNo {title.lower()} data available.")

        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_list_section(self, program, attribute_name, title):
        """
        Show a custom program section for list attributes.

        Args:
            program: Program object
            attribute_name (str): Name of attribute to display
            title (str): Display title for the section
        """
        print("\n" + "=" * 70)
        print(f"{title.upper()}: {program.program_name}")
        print("=" * 70)

        data = getattr(program, attribute_name, [])
        if data:
            for item in data:
                print(f"  - {item}")
        else:
            print(f"\nNo {title.lower()} data available.")

        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_text_section(self, program, attribute_name, title):
        """
        Show a custom program section for text attributes.

        Args:
            program: Program object
            attribute_name (str): Name of attribute to display
            title (str): Display title for the section
        """
        print("\n" + "=" * 70)
        print(f"{title.upper()}: {program.program_name}")
        print("=" * 70)

        data = getattr(program, attribute_name, '')
        if data:
            print(f"\n{data}")
        else:
            print(f"\nNo {title.lower()} data available.")

        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_sources(self, program):
        """Show sources and references."""
        print("\n" + "=" * 70)
        print(f"SOURCES & REFERENCES: {program.program_name}")
        print("=" * 70)
        if program.sources:
            print("\nThis information comes from:")
            for i, source in enumerate(program.sources, 1):
                print(f"\n{i}. {source}")
        else:
            print("\nNo sources listed.")
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _show_program_all(self, program):
        """Show all program information at once."""
        print("\n" + "=" * 70)
        print(program.display_detailed())
        print("=" * 70)
        input("\nPress Enter to continue...")

    def _search_programs(self):
        """Search for programs by keyword."""
        keyword = input("Enter search keyword: ").strip()
        if not keyword:
            print("No keyword entered.")
            return

        results = self.search(keyword)

        if not results:
            print(f"No programs found containing '{keyword}'.")
            return

        self._display_search_results(results, keyword)

    def _display_search_results(self, results, keyword):
        """
        Display search results and allow selection.

        Args:
            results (list): List of matching programs
            keyword (str): Search term used
        """
        print(f"\nFound {len(results)} program(s) containing '{keyword}':")
        for i, program in enumerate(results, 1):
            print(f"{i}. {program.program_name}")

        choice = input("\nEnter number to view details (or Enter to skip): ")
        choice = choice.strip()

        if choice:
            self._select_search_result(results, choice)

    def _select_search_result(self, results, choice):
        """
        Handle user selection from search results.

        Args:
            results (list): List of matching programs
            choice (str): User input choice
        """
        try:
            index = int(choice) - 1
            if 0 <= index < len(results):
                self._show_program_details(results[index])
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input.")

    def _view_statistics(self):
        """View aggregate statistics for all categories."""
        if not self.categories:
            print("No categories available.")
            return

        print("\n=== Category Statistics ===")
        for category in self.categories:
            self._display_category_stats(category)

    def _display_category_stats(self, category):
        """
        Display statistics for a category.

        Args:
            category (Category): Category to display stats for
        """
        print(f"\n{category.get_name()}:")
        print(f"  Number of programs: {category.get_program_count()}")

        aggregates = category.get_aggregated_metrics()
        if aggregates and len(aggregates) > 1:
            print("  Metrics:")
            for metric, value in aggregates.items():
                if metric != 'total_programs':
                    print(f"    {metric}: {value}")
