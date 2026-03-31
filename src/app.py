from flask import abort

from flask import (
    Blueprint,
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from src.models.data_manager import DataManager
main = Blueprint("main", __name__)


data_manager = DataManager()
data_manager.load_data()


@main.route('/')
def index():
    """Renders the homepage with a list of categories."""
    categories = data_manager.get_all_categories()
    return render_template('index.html', categories=categories)


@main.route('/programs')
def programs():
    """Renders all programs (no search yet)."""

    category = request.args.get('category', None)
    keyword_string = request.args.get('keyword', None)

    if keyword_string:
        programs = data_manager.search_programs(keyword_string)
    else:
        programs = data_manager.get_all_programs()

    if category:
        # CUUUUURSED
        programs = [p for p in programs if p.category == data_manager.get_all_categories()[category].get_name()]

    if not programs:
        return render_template('programs.html', programs=[], message="No programs found matching your criteria.")

    return render_template(
        'programs.html',
        categories=data_manager.get_all_categories(),
        programs=programs
    )


@main.route('/programs/<program_id>')
def program_detail(program_id):
    """Render the detail page for one program."""
    program = data_manager.get_program_by_id(program_id)

    if not program:
        abort(404)

    return render_template("program_detail.html", program=program)


@main.route("/statistics")
def statistics():
    """Statistics page placeholder."""
    return "Statistics coming soon!"


@main.route("/quiz/<program_id>")
def quiz_placeholder(program_id):
    """Placeholder route for quiz functionality."""
    return jsonify({
        "program_id": program_id,
        "message": "Quiz route coming in a later sprint.",
    })


def create_app():
    """Application factory for Flask app."""
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.register_blueprint(main)
    return app


# app.py should not be called from the command line,
# Use `python3 main.py` from project root instead.
"""
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
"""