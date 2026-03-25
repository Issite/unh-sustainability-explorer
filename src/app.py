from flask import (
    Blueprint,
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

main = Blueprint("main", __name__)

CATEGORIES = [
    {
        "slug": "food-dining",
        "name": "Food & Dining Systems",
        "description": (
            "Reduce waste and expand local, "
            "sustainable food choices."
        ),
    },
    {
        "slug": "energy-climate",
        "name": "Energy & Climate",
        "description": (
            "Improve efficiency, cut emissions, "
            "and scale clean energy."
        ),
    },
    {
        "slug": "waste-recycling",
        "name": "Waste & Recycling",
        "description": (
            "Increase diversion, reuse materials, "
            "and improve sorting habits."
        ),
    },
    {
        "slug": "transportation",
        "name": "Transportation",
        "description": "Expand low-carbon mobility options for campus travel.",
    },
    {
        "slug": "academics-research",
        "name": "Academics & Research",
        "description": (
            "Connect sustainability practice "
            "with teaching and research."
        ),
    },
    {
        "slug": "campus-community",
        "name": "Campus & Community",
        "description": (
            "Build community engagement "
            "around practical climate action."
        ),
    },
]

PROGRAMS = [
    {
        "id": "fds-01",
        "name": "Compost Collection Network",
        "category": "food-dining",
        "summary": (
            "Dining halls and residence locations "
            "collect food scraps for composting."
        ),
        "impact": (
            "Diverts organic waste from landfill "
            "and lowers methane emissions."
        ),
        "keywords": ["compost", "waste", "dining"],
    },
    {
        "id": "fds-02",
        "name": "Local Sourcing Initiative",
        "category": "food-dining",
        "summary": (
            "Campus dining increases seasonal "
            "purchasing from regional farms."
        ),
        "impact": (
            "Strengthens local food systems and "
            "reduces transportation footprint."
        ),
        "keywords": ["local", "farms", "food"],
    },
    {
        "id": "eac-01",
        "name": "Campus Building Energy Retrofits",
        "category": "energy-climate",
        "summary": (
            "Lighting and HVAC upgrades improve "
            "building-level energy performance."
        ),
        "impact": "Lowers annual electricity demand and operating cost.",
        "keywords": ["energy", "retrofit", "efficiency"],
    },
    {
        "id": "eac-02",
        "name": "Renewable Electricity Transition",
        "category": "energy-climate",
        "summary": (
            "Long-term plan to increase renewable "
            "electricity in campus operations."
        ),
        "impact": "Reduces Scope 2 emissions and supports climate targets.",
        "keywords": ["renewable", "electricity", "climate"],
    },
    {
        "id": "war-01",
        "name": "Zero Waste Events Support",
        "category": "waste-recycling",
        "summary": (
            "Student organizations receive bins, "
            "signage, and sorting guidance."
        ),
        "impact": "Improves event diversion rates and participant awareness.",
        "keywords": ["events", "recycling", "diversion"],
    },
    {
        "id": "war-02",
        "name": "Residence Hall Recycling Refresh",
        "category": "waste-recycling",
        "summary": (
            "Updated signage and bin placement "
            "reduce recycling contamination."
        ),
        "impact": (
            "Increases recovery quality and decreases "
            "landfill-bound recyclables."
        ),
        "keywords": ["residence", "recycling", "education"],
    },
    {
        "id": "trn-01",
        "name": "Campus Shuttle Modernization",
        "category": "transportation",
        "summary": (
            "Transit planning improves service "
            "reliability and rider experience."
        ),
        "impact": "Supports mode shift away from single-occupancy vehicles.",
        "keywords": ["shuttle", "transit", "mobility"],
    },
    {
        "id": "trn-02",
        "name": "Bike Friendly Campus Program",
        "category": "transportation",
        "summary": (
            "Adds secure parking, repair resources, "
            "and cycling outreach."
        ),
        "impact": (
            "Improves active transportation access "
            "and campus health outcomes."
        ),
        "keywords": ["bike", "active", "transport"],
    },
    {
        "id": "acr-01",
        "name": "Sustainability Curriculum Pathways",
        "category": "academics-research",
        "summary": "Highlights courses with sustainability learning outcomes.",
        "impact": (
            "Expands student access to "
            "sustainability-focused academics."
        ),
        "keywords": ["curriculum", "courses", "learning"],
    },
    {
        "id": "acr-02",
        "name": "Student Climate Research Grants",
        "category": "academics-research",
        "summary": (
            "Supports undergraduate and graduate "
            "sustainability research projects."
        ),
        "impact": "Advances evidence-based campus and community solutions.",
        "keywords": ["research", "grants", "students"],
    },
    {
        "id": "ccm-01",
        "name": "Peer Sustainability Educators",
        "category": "campus-community",
        "summary": (
            "Student leaders host workshops and "
            "outreach on sustainable living."
        ),
        "impact": "Builds practical sustainability skills across campus.",
        "keywords": ["education", "community", "students"],
    },
    {
        "id": "ccm-02",
        "name": "Community Garden Network",
        "category": "campus-community",
        "summary": (
            "Shared garden spaces support learning, "
            "food access, and collaboration."
        ),
        "impact": "Strengthens community connection and local resilience.",
        "keywords": ["garden", "community", "food"],
    },
]


def _category_lookup() -> dict[str, dict[str, str]]:
    return {category["slug"]: category for category in CATEGORIES}


def _programs_with_category() -> list[dict[str, object]]:
    lookup = _category_lookup()
    return [
        {
            **program,
            "category_name": lookup[program["category"]]["name"],
        }
        for program in PROGRAMS
    ]


def _search_programs(query: str) -> list[dict[str, object]]:
    normalized = query.lower().strip()
    if not normalized:
        return []

    matches = []
    for program in _programs_with_category():
        haystack = " ".join(
            [
                str(program["name"]),
                str(program["summary"]),
                str(program["impact"]),
                str(program["category_name"]),
                " ".join(program["keywords"]),
            ]
        ).lower()
        if normalized in haystack:
            matches.append(program)
    return matches


def _statistics() -> dict[str, object]:
    by_category = {category["slug"]: 0 for category in CATEGORIES}
    for program in PROGRAMS:
        by_category[program["category"]] += 1

    category_breakdown = [
        {
            "slug": category["slug"],
            "name": category["name"],
            "count": by_category[category["slug"]],
        }
        for category in CATEGORIES
    ]

    return {
        "total_programs": len(PROGRAMS),
        "total_categories": len(CATEGORIES),
        "category_breakdown": category_breakdown,
    }


@main.route("/")
def index() -> str:
    return render_template(
        "index.html",
        categories=CATEGORIES,
    )


@main.route("/programs")
def programs() -> str:
    query = request.args.get("q", "").strip()
    category_filter = request.args.get("category", "").strip()
    all_programs = (
        _search_programs(query)
        if query
        else _programs_with_category()
    )
    filtered_programs = [
        program
        for program in all_programs
        if not category_filter or program["category"] == category_filter
    ]
    return render_template(
        "programs.html",
        categories=CATEGORIES,
        search_query=query,
        active_category=category_filter,
        programs=filtered_programs,
        stats=_statistics(),
    )


@main.route("/search")
def search() -> str:
    query = request.args.get("q", "").strip()
    return redirect(url_for("main.programs", q=query))


@main.route("/statistics")
def statistics_page() -> str:
    return redirect(url_for("main.programs") + "#statistics")


@main.route("/quiz/<program_id>")
def quiz_placeholder(program_id: str):
    return (
        jsonify(
            {
                "program_id": program_id,
                "message": "Quiz route coming in a later sprint.",
            }
        ),
        200,
    )


@main.route("/api/programs")
def api_programs():
    category_filter = request.args.get("category", "").strip()
    data = _programs_with_category()
    if category_filter:
        data = [
            program
            for program in data
            if program["category"] == category_filter
        ]
    return jsonify(data), 200


@main.route("/api/programs/<program_id>")
def api_program_by_id(program_id: str):
    for program in _programs_with_category():
        if program["id"] == program_id:
            return jsonify(program), 200
    return jsonify({"error": f"Program '{program_id}' not found"}), 404


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.register_blueprint(main)
    return app


if __name__ == "__main__":
    create_app().run(debug=False)
