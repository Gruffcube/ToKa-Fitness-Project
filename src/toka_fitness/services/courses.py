import io
import json
from typing import Any

from PIL import Image, ImageDraw, ImageFont
from sqlalchemy.exc import SQLAlchemyError

from toka_fitness.exceptions import CourseNotFoundError
from toka_fitness.extensions import db
from toka_fitness.models import Course, CourseSegment, UserCourseSegment
from toka_fitness.services.db_filesystem import create_file


def create_course(
    title: str,
    description: str | None = None,
    uploader_id: int | None = None,
    thumbnail_id: str | None = None,
    payment_plan_tier: int | None = None,
) -> int:
    data = {
        "title": title.strip().title(),
        "description": description.strip() if description else None,
        "uploader_id": uploader_id,
        "thumbnail_id": thumbnail_id.strip() if thumbnail_id else None,
        "required_payment_plan_tier": payment_plan_tier,
    }

    data_clean = {k: v for k, v in data.items() if v is not None}

    course = Course(**data_clean)

    try:
        db.session.add(course)
        db.session.flush()
    except SQLAlchemyError:
        db.session.rollback()
        raise

    return course.id


def add_course_segment(
    course_id: int,
    title: str,
    description: str | None = None,
    thumbnail_id: str | None = None,
    video_id: str | None = None,
) -> int:
    course = db.session.get(Course, course_id)
    if course is None:
        raise CourseNotFoundError(f"Course {course_id} not found")

    data = {
        "title": title.strip().title(),
        "description": description.strip() if description else None,
        "thumbnail_id": thumbnail_id.strip() if thumbnail_id else None,
        "video_id": video_id.strip() if video_id else None,
    }

    data_clean = {k: v for k, v in data.items() if v is not None}

    course_segment = CourseSegment(**data_clean)

    try:
        course.course_segments.append(course_segment)
        db.session.flush()
    except SQLAlchemyError:
        db.session.rollback()
        raise

    return course_segment


def load_course(course_id: int, get_progress=True, user_id: int | None = None) -> dict:
    course = db.session.get(Course, course_id)
    if course is None:
        raise CourseNotFoundError(f"Course {course_id} not found")

    data = {
        "id": course.id,
        "title": course.title,
        "description": course.description,
        "uploader_id": course.uploader_id,
        "thumbnail_id": course.thumbnail_id,
        "segments": [],
    }

    if get_progress:
        for course_segment in course.course_segments:
            data["segments"].append(
                load_course_segment(
                    course_segment.id, user_id=user_id, get_progress=True
                )
            )
    else:
        for course_segment in course.course_segments:
            data["segments"].append(
                {
                    "id": course_segment.id,
                    "title": course_segment.title,
                    "description": course_segment.description,
                    "thumbnail_id": course_segment.thumbnail_id,
                    "video_id": course_segment.video_id,
                }
            )

    return data


def load_course_segment(
    segment_id: int, user_id: int | None = None, get_progress=True
) -> dict:
    segment = db.session.get(CourseSegment, segment_id)
    if segment is None:
        raise CourseNotFoundError(f"Course segment {segment_id} not found")

    if user_id is not None and get_progress:
        user_course_segment = (
            db.session.execute(
                db.select(UserCourseSegment).filter_by(
                    course_segment_id=segment_id, user_id=user_id
                )
            )
            .scalars()
            .first()
        )

        if user_course_segment is None:
            video_progress = 0.0
            extra_data = None
        else:
            video_progress = user_course_segment.video_progress
            raw_extra_data = user_course_segment.extra_data
            extra_data = json.loads(raw_extra_data) if raw_extra_data else {}

        data = {
            "id": segment.id,
            "course_id": segment.course_id,
            "title": segment.title,
            "description": segment.description,
            "thumbnail_id": segment.thumbnail_id,
            "video_id": segment.video_id,
            "video_progress": video_progress,
            "extra_data": extra_data,
        }
    else:
        data = {
            "id": segment.id,
            "course_id": segment.course_id,
            "title": segment.title,
            "description": segment.description,
            "thumbnail_id": segment.thumbnail_id,
            "video_id": segment.video_id,
        }

    return data


def save_course_data(
    course_segment_id: int,
    user_id: int,
    video_progress: float | None = None,
    extra_data: Any | None = None,
) -> None:
    course_segment = db.session.get(CourseSegment, course_segment_id)
    if course_segment is None:
        raise CourseNotFoundError(f"Course segment {course_segment_id} not found")

    data = {
        "course_segment_id": course_segment_id,
        "user_id": user_id,
        "video_progress": video_progress,
        "extra_data": json.dumps(extra_data) if extra_data else None,
    }

    data_clean = {k: v for k, v in data.items() if v is not None}
    user_course_segment = UserCourseSegment(**data_clean)

    try:
        db.session.merge(user_course_segment)
        db.session.flush()
    except SQLAlchemyError:
        db.session.rollback()
        raise


def get_all_courses():
    courses = db.session.query(Course).all()
    course_data = [
        {"id": c.id, "title": c.title, "thumbnail_id": c.thumbnail_id} for c in courses
    ]
    return course_data


def create_placeholder_thumbnail(name, base_thumbnail: bytes):
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except OSError:
        font = ImageFont.load_default()

    image = Image.open(io.BytesIO(base_thumbnail)).convert("RGBA")
    draw = ImageDraw.Draw(image)

    for i in range(10):
        draw.text((0, 20 * i), f"Dummy thumbnail: {name}", font=font, fill=(0, 0, 0))

    buffer = io.BytesIO()
    image.save(buffer, format="WEBP")
    pixel_bytes: bytes = buffer.getvalue()

    file_id = create_file(content=pixel_bytes, mimetype="image/webp")
    return file_id
