from flask import abort, request
from flask_security import current_user

from toka_fitness.blueprints.api import api_bp
from toka_fitness.exceptions import CourseNotFoundError
from toka_fitness.extensions import db
from toka_fitness.services.courses import save_course_data


@api_bp.route("/video-progress", methods=["POST"])
def save_video_progress():
    data = request.get_json()

    segment_id = data.get("segment_id")
    video_progress = data.get("video_progress")

    # Validation
    if video_progress is None or segment_id is None:
        abort(400, description="Some fields are missing")

    try:
        segment_id = int(segment_id)
        video_progress = float(video_progress)
    except ValueError, TypeError:
        abort(
            400,
            description="segment_id must be an integer, and video_progress must be a float",
        )

    if not 0 <= video_progress <= 1000000000:
        abort(400, description="video_progress must be between 0 and 100000000")

    if not 0 <= segment_id <= 1000000000:
        abort(400, description="segment_id must be between 0 and 100000000")

    # Verify user
    if current_user.is_authenticated:
        user_id = current_user.id
    else:
        abort(401, description="User must be authenticated")

    # Save data
    try:
        save_course_data(segment_id, user_id, video_progress)
    except CourseNotFoundError:
        abort(404, description="Course not found")

    db.session.commit()

    return "Success"
