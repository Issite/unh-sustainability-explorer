Isaac Allan is responsible for all the problems.
# USE: UNH Sustainability Explorer

#### A Flask web server that informs and educates about sustainability efforts at the University of New Hampshire

#### Made by Isaac Allan (isallan06@gmail.com) and Francisca Mato (kwamboka785@gmail.com). Original application logic by Theylo Antunes Chaves and James Lafond.
###### Made for COMP705, Prof. Mihaela Sabin, 2026

## Features

* **Browse Programs:** Navigate through 53 sustainability programs across 6 categories:

- Food & Dining Systems 
- Energy & Climate
- Waste & Recycling
- Transportation
- Academics & Research
- Campus & Community

* **Search Programs:** Search by keyword across all programs.

* **View Statistics:** View category overviews, program counts, and aggregated metrics.

* **Take a Quiz:** Test learning with quizzes based on real UNH sustainability program data, covering all 6 categories.

* **Database Integration:** Stores program data, user accounts, and quiz results in a SQLite database.

* **API Endpoints:** Provide JSON data for all programs and individual program details.

## Installation

1. Clone this repository, and navigate to it in your terminal.
2. Set up your python virtual environment with `python -m venv venv`.
3. Activate the virtual environment with `source venv/Scripts/activate` (if on Windows), or `source venve/bin/activate` (if on Linux/UNIX/MacOS).
4. Install dependencies with `pip install -r requirements.txt`.
5. (Optional) Install development requirements with `pip install -r dev-requirements.txt`.
6. Run the application with `python3 main.py`.
7. Follow the link in your terminal, or open your web browser to `localhost:5000`.

## API

###### We haven't actually created our API yet, so we'll fill this out when we do.

## Testing

###### I haven't looked at how the original project does testing yet, so I'll fill this out when we figure out how testing works.

## Dependencies

* Python 3 (Developed with 3.12, but previous versions may work.)
* Flask
* SQLite
* A web browser

## License
No license :)