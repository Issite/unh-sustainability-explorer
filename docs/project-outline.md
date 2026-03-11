Course: COMP 705 - Full Stack Development
Project Duration: Week 7
GitHub Repository: https://github.com/2026-spring-comp-705-805/project-fran-isaac
## 1 Description of the Web App
The system will be a Flask-based educational web application that allows users to explore UNH sustainability initiatives through category pages, detailed program pages, keyword search, aggregated statistics, and quizzes. Users will interact with the system through a browser-based interface. The system will also feature persistent user accounts tracked through a database, and an API for exposing application data.

### Features

1. **Browse Programs:** Navigate through 53 sustainability programs across 6 categories:

- Food & Dining Systems 
- Energy & Climate
- Waste & Recycling
- Transportation
- Academics & Research
- Campus & Community

2. **Search Programs:** Search by keyword across all programs.

3. **View Statistics:** Category overviews, program counts, and aggregated metrics.

4. **Take a Quiz:** Test learning with quizzes based on real UNH sustainability program data, covering all 6 categories.

5. **Database Integration:** Store program data, user accounts, and quiz results in a SQLite database.

6. **API Endpoints:** Provide JSON data for all programs and individual program details.

## External Systems and Data Sources
**Primary Data Sources**
 - UNH Sustainability Institute public reports and documentation
 - UNH STARS (Sustainability Tracking, Assessment & Rating System) reports
 - UNH Sustainability Series video transcripts
 - UNH official website sustainability pages
 - UNH WildCAP (Wildcat Climate Action Plan) documents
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
 - Date of Publication: 05/02/2026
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
## 3. Development Environment Overview
**GitHub Remote Repository Organization**
**Repository URL:** https://github.com/2026-spring-comp-705-805/project-fran-isaac

## GitHub Project Management
 **Project Board:** GitHub Projects used to track sprint progress

 **Columns:** Backlog, Sprint Planning, In Progress, Review, Done

 **Issue Labels:** feature, bug, documentation, testing

 **Milestones:** Aligned with sprint deadlines

## Local Run-Time Environment
 **Programming language:** Python

 **Framework:** Flask

 **Development Tools:**
 - IDE: Visual Studio Code
 - Version Control: Git

 **Key Dependencies:**
 - Flask
 - SQLite
 - pytest for unit testing
 - Standard Python libraries (csv, json, os, sys)
 - Additional libraries as needed (to be determined during development)
 **Testing Framework:**
 - pytest for unit and integration testing
 - Flask test client for route testing
 ## 4. Activities, Deliverables, and Ownership Responsibilities
 **Iterative Development Approach**
 - This project follows an iterative, incremental development process with an emphasis on object-oriented analysis and design. Each sprint produces working software along with design artifacts and updated documentation.
 
**Week 1:** 03/08/2026-03/14/2026
 - **Both**: Initial project work, set up workspace/GitHub project board, review codebase, begin website design.

**Spring Break**

**Week 2:** 03/22/2026-03/28/2026
 - **Both**: Finalize website design.
 - **Isaac**: Implement "search programs" feature routing w/ documentation/tests.
 - **Fran**: Implement the Browse Programs homepage that lists the 6 categories and test that category links load correctly.

**Week 3:** 03/29/2026-04/04/2026
 - **Isaac**: Begin database integration w/ documentation/tests.
 - **Fran**: Implement category pages that show programs in each category, create the API endpoint to return all programs, and test that programs display and API returns JSON.

**Week 4:** 04/05/2026-04/11/2026
 - **Isaac**: Finish database integration, finalize documenation/tests.
 - **Fran**: Implement program detail pages, create the API endpoint for a single program, and test that program IDs load correctly and invalid IDs return errors.

**Week 5:** 04/12/2026-04/18/2026
 - **Isaac**: Begin "take quiz" feature routing w/ documentation/tests.
 - **Fran**: Implement the statistics page and test that program counts and category totals are correct.

**Week 6:** 04/19/2026-04/25/2026
 - **Isaac**: Finish "take quiz" feature routing w/ documentation/tests.
 - **Fran**: Integrate routes and API with Isaac's data and dataset and test all browse pages, statistics, and API endpoint.
 -**Fran**: merge all the work fix all the bugs and run final tests.
 

**Week 7:** 04/26/2026-05/02/2026
 - **Both**: Presentation time!
