from sqlalchemy.sql.selectable import TypedReturnsRows

from toka_fitness.blueprints.main import main_bp
from flask import render_template, abort, jsonify

from toka_fitness.exceptions import CourseNotFoundError
from toka_fitness.models import Course
from toka_fitness.services.courses import load_course
from flask_security import current_user

@main_bp.route('/course/<course_id>')
def course_preview(course_id):
    try:
        course_id = int(course_id)
    except (ValueError, TypeError):
        abort(400, "Course ID must be an integer")

    if not 0 <= course_id <= 100000000000:
        abort(400, "Course ID must be between 0 and 100,000,000,000")

    if current_user.is_authenticated:
        user_id = int(current_user.id)
    else:
        user_id = None

    try:
        course_data = load_course(course_id, user_id=user_id)
    except CourseNotFoundError:
        abort(404, "Course not found")

    return jsonify(course_data)
