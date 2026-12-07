from flask import render_template
from sqlalchemy.exc import SQLAlchemyError

from toka_fitness.blueprints.main import main_bp
from toka_fitness.services.courses import get_all_courses


@main_bp.route("/")
def index():
    try:
        courses = get_all_courses()
    except SQLAlchemyError:
        print("ERROR: DB NOT FOUND, UPGRADE AND SEED DB FIRST")
        courses = []

    return render_template("index.html", courses=courses)
