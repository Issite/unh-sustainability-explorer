Course: COMP 705 - Full Stack Development
Project Duration: Week 7
GitHub Repository: https://github.com/2026-spring-comp-705-805/project-fran-isaac
## 1 Description of the Web App
**vision**
To create an educational web application that makes UNH’s comprehensive sustainability efforts accessible, understandable, and personally relevant to students, faculty, and staff through interactive exploration rather than passive reading. The system transforms information about UNH’s sustainability programs into an organized, searchable, and engaging web experience.
**Intended stakeholders**
Primary Users: UNH students seeking to learn about campus sustainability initiatives
Secondary Users: Faculty and staff interested in understanding UNH’s sustainability programs
## Basic Scope
The system is a Flask-based educational web application that allows users to explore UNH sustainability initiatives through category pages, detailed program pages, keyword search, aggregated statistics, and quizzes. Users will interact with the system through a browser-based interface.
## Initial Functional Requirements (Use Cases)
1. Browse Programs by Category
 - User can select from six main sustainability categories
 - System displays category overview with aggregated statistics
 - User navigates through hierarchical menu structure (4 levels deep)
2. Explore Individual Programs
 - User selects specific sustainability programs within categories
 - System displays detailed program information including metrics and impact data
 - User can access deep-dive content about program specifics
3. Navigate System
 - User can move between pages using the site navigation
 - System maintains a clear page structure so users always know where they are
 - User can return to the home page or category pages at any point
4. Search for Programs
 - User can search for sustainability topics or keywords using a search bar
 - System returns relevant programs across all categories on a search results page
5. Take Knowledge Quizzes
 - User can take category-specific quizzes through web forms
 - System generates category-specific quizzes with multiple question types
 - User receives immediate feedback and scoring
6. View Aggregated Statistics
 - User can view summary statistics for each category
 - System calculates and displays total impact metrics across programs
 - User can compare programs within categories
**System Categories**
1.Food & Dining Systems
2.Energy & Climate
3. Waste & Recycling
4. Transportation
5. Academics & Research
6. Campus & Community
## External Systems and Data Sources
**Primary Data Sources**
 - UNH Sustainability Institute public reports and documentation
 - UNH STARS (Sustainability Tracking, Assessment & Rating System) reports
 - UNH Sustainability Series video transcripts
 - UNH official website sustainability pages
 - UNH WildCAP (Wildcat Climate Action Plan) documents
**Data Collection Methodology**
 - Manual curation from public UNH resources
 - Claude AI used to process UNH Sustainability Series YouTube videos and extract structured data
 - Claude AI web search functionality used to gather information from UNH website links
 - Structured data extraction from video transcripts and reports into CSV or JSON format
 - Iterative dataset building aligned with sprint schedule
 - Validation against official UNH publications
## 2.  Application Domain Data Sets
**Dataset 1: UNH Sustainability Programs - Food & Dining Systems**
**Title: UNH Food & Dining Sustainability Programs Dataset**
## Creators/Contributors:
 - Dataset 1: UNH Sustainability Programs - Food & Dining Systems
 - Source organizations: UNH Sustainability Institute, UNH Dining Services
 - Date of Publication: 
 - Publisher: Student-created dataset for COMP 705 course project
 - URL of Source
https://www.unh.edu/sustainability/
UNH Sustainability Series video transcripts
https://stars.aashe.org/institutions/university-of-new-hampshire-nh/report/
 - License and Terms of Use:
  - Educational use for COMP 705 Course Project
  - Data sourced from publicly available UNH resources
  - Attribution to UNH Sustainability Institute required
## Overview of Content
 - Size: Approximately 6-8 food and dining sustainability programs
 - Collection Methodology: Manual extraction from UNH public resources, video transcripts, and sustainability reports
## Data Fields
 - Program name
 - Program description
 - Category classification
 - Key metrics (e.g., meals composted per week, food waste diverted in tons)
 - Participation data
 - Environmental impact measurements
 - Connection to related programs
 - Historical timeline information
 - Student involvement opportunities
## Conceptual Entities Derived:
 - FoodProgram (inherits from SustainabilityProgram)
 - Category (Food & Dining Systems)
 - ImpactMetric (food waste, composting rates, local sourcing percentages)
**Dataset 2: UNH Sustainability Programs - Energy & Climate**
**Title: UNH Energy & Climate Sustainability Programs Dataset**
## Creators/Contributors:
 - Data curated by: James Lafond & Theylo Antunes Chaves
 - Source organizations: UNH Sustainability Institute, UNH Energy Office
 - Date of Publication: 
 - Publisher: Student-created dataset for COMP 705 Course Project
 - URL of Source:
https://www.unh.edu/sustainability/
UNH EcoLine project documentation
UNH WildCAP reports
-License and Terms of Use:
 - Educational use for COMP 705 Course Project
 - Data sourced from publicly available UNH resources
 - Attribution to UNH Sustainability Institute required
## Overview of Content
- Size: Approximately 6-8 energy and climate programs
- Collection Methodology: Manual extraction from UNH public resources and technical reports
## Data Fields:
 - Program name and description
 - Energy metrics (kWh saved, renewable energy percentage)
 - CO2 reduction measurements
 - Cost savings data
 - Infrastructure details
 - Timeline and milestones
 - Educational components
## Conceptual Entities Derived:
 - EnergyProgram (inherits from SustainabilityProgram)
 - Category (Energy & Climate)
 - ImpactMetric (CO2 reduced, energy saved, cost savings)
**Dataset 3: UNH Sustainability Programs - Additional Categories**
**Title**UNH Comprehensive Sustainability Programs Dataset
**Note**Datasets for Waste & Recycling, Transportation, Academics & Research, and Campus & Community categories will be developed in subsequent sprints following the same structure and methodology as above.
## Planned Coverage:
 - Waste & Recycling: 5-7 programs
 - Transportation: 5-6 programs
 - Academics & Research: 6-8 programs
 - Campus & Community: 5-7 programs
## 3. Development Environment Overview
**GitHub Remote Repository Organization**
**Repository URL:** https://github.com/2026-spring-comp-705-805/project-fran-isaac
**Directory Structure**
project-james-theylo/
├── README.md
├── docs/
│   ├── project_outline.md
│   ├── sprint_retrospectives/
│   └── design_documents/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models/
│   │   ├── sustainability_program.py
│   │   ├── food_program.py
│   │   ├── energy_program.py
│   │   └── ...
│   ├── services/
│   │   ├── data_loader.py
│   │   ├── search_service.py
│   │   ├── quiz_service.py
│   │   └── statistics_service.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── category.html
│   │   ├── program_detail.html
│   │   ├── search_results.html
│   │   ├── quiz.html
│   │   └── statistics.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── images/
├── data/
│   ├── food_dining.csv
│   ├── energy_climate.csv
│   └── ...
├── tests/
│   ├── test_models.py
│   ├── test_routes.py
│   ├── test_quiz.py
│   ├── test_search.py
│   └── ...
├── config.py
├── run.py
└── requirements.txt
## GitHub Project Management
 **Project Board:**GitHub Projects used to track sprint progress
 **Columns:**Backlog, Sprint Planning, In Progress, Review, Done
 **Issue Labels:**feature, bug, documentation, testing, data-collection
 **Milestones:**Aligned with sprint deadlines
## Local Run-Time Environment
 **Programming language:** Python
 **Framework:**Flask
 **Development Tools:**
 - IDE: Visual Studio Code
 - Version Control: Git
 **Key Dependencies:**
 - Flask
 - pytest for unit testing
 - Standard Python libraries (csv, json, os, sys)
 - Additional libraries as needed (to be determined during development)
 **Testing Framework:**
 - pytest for unit and integration testing
 - Flask test client for route testing
 **Deployment**
 - Current phase: Local Flask server development and testing
 ## 4. Activities, Deliverables, and Ownership Responsibilities
 **Iterative Development Approach**
 - This project follows an iterative, incremental development process with an emphasis on object-oriented analysis and design. Each sprint produces working software along with design artifacts and updated documentation.
 **Standard Deliverables for Each Iteration**
 - At the end of each iteration, the team will revise and improve the following:
    - Vision statement and business case
    - Use case model with named actors and use case scenarios
    - Use case scenarios in casual format with alternate flows
    - System sequence diagrams for major use cases
    - Glossary of domain terminology
    - Domain model showing conceptual classes
    - Environment requirements and configuration
    - Domain layer design
    - Design interaction diagrams
    - Design class diagrams
    - Software implementation
    - Unit testing
    - Project management meeting notes
    - Sprint retrospective documentation





