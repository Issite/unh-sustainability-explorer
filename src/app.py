import random
import dotenv
from flask import (
    Blueprint,
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
    abort,
    current_app
)
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import generate_password_hash, check_password_hash
from src.data_manager import DataManager
from src.models.data_models import db, User

main = Blueprint("main", __name__)


@main.route('/')
def index():
    """Renders the homepage with a list of categories."""
    categories = current_app.data_manager.get_all_categories()
    programs = current_app.data_manager.get_all_programs()

    return render_template(
        'index.html',
        categories=categories,
        programs=programs
    )


@main.route('/programs')
def programs():
    """Renders all programs."""

    category = request.args.get('category', None)
    keyword_string = request.args.get('keyword', None)

    programs = current_app.data_manager.search_programs(category, keyword_string)
    
    if not programs:
        return render_template('programs.html', programs=[], message="No programs found matching your criteria.")

    return render_template(
        'programs.html',
        categories=current_app.data_manager.get_all_categories(),
        programs=programs
    )


@main.route('/programs/<program_id>')
def program_detail(program_id):
    """Render the detail page for one program."""
    program = current_app.data_manager.get_program_by_id(program_id)

    if not program:
        abort(404)

    return render_template("program_detail.html", program=program)


@main.route("/statistics")
@login_required
def statistics():
    """render statistics page."""
    stats = current_app.data_manager.get_statistics()
    return render_template("statistics.html", stats=stats)


@main.route("/quiz/<program_id>")
def quiz_placeholder(program_id):
    """Placeholder route for quiz functionality."""
    return jsonify({
        "program_id": program_id,
        "message": "Quiz route coming in a later sprint.",
    })


@main.route("/register", methods=["GET", "POST"])
def register():
    """Handle user registration."""
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        if User.query.filter_by(username=username).first():
            flash("Username already taken.", "error")
            return redirect(url_for(".register"))

        while id_candidate := random.randint(1, 1000000):
            if not User.query.get(str(id_candidate)):
                break

        user = User(
            user_id=str(id_candidate),
            username=username,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        flash("Account created. Please log in.", "success")
        return redirect(url_for(".login"))

    return render_template("register.html")


@main.route("/login", methods=["GET", "POST"])
def login():
    """Handle user login."""
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for(".index"))

        flash("Invalid username or password.", "error")
        return redirect(url_for(".login"))

    return render_template("login.html")


@main.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for(".login"))


def create_app():
    """Application factory for Flask app."""
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config["SECRET_KEY"] = dotenv.get_key(".env", "SERVER_SECRET_KEY")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///use.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    with app.app_context():
        db.create_all()
        app.data_manager = DataManager()
        app.data_manager.load_data() # NOTE: Remove when data is already in database!

    login_manager = LoginManager()
    login_manager.login_view = "login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    app.register_blueprint(main)
    return app
