from flask import abort, render_template, request
from flask_security import current_user

from toka_fitness.blueprints.main import main_bp
from toka_fitness.exceptions import CourseNotFoundError
from toka_fitness.services.courses import load_course, load_course_segment


@main_bp.route("/course/<course_id>")
def course_preview(course_id):
    try:
        course_id = int(course_id)
    except ValueError, TypeError:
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

    return render_template("course_preview.html", course_data=course_data)


@main_bp.route("/course-section")
def course_segment():
    try:
        segment_id = int(request.args.get("id"))
    except ValueError, TypeError, KeyError:
        abort(400, "Segment ID must be an integer")

    if not 0 <= segment_id <= 100000000000:
        abort(400, "Segment ID must be between 0 and 100,000,000,000")

    if current_user.is_authenticated:
        user_id = int(current_user.id)
    else:
        user_id = None

    try:
        segment_data = load_course_segment(segment_id, user_id)
    except CourseNotFoundError:
        abort(404, "Segment not found")

    video_progress = segment_data.get("video_progress", 0)

    return render_template(
        "course_segment.html",
        segment_data=segment_data,
        video_progress=video_progress,
        segment_id=segment_id,
    )
