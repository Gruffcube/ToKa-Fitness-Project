from flask import render_template

from toka_fitness.blueprints.main import main_bp
from toka_fitness.services.courses import get_all_courses


@main_bp.route("/")
def index():
    courses = get_all_courses()
    return render_template("index.html", courses=courses)
