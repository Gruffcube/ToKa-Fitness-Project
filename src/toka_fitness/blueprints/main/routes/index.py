from flask import render_template

from toka_fitness.blueprints.main import main_bp


@main_bp.route("/")
def index():
    return render_template("index.html")
