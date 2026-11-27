from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from toka_fitness.exceptions import CourseNotFoundError
from toka_fitness.extensions import db
from toka_fitness.models import User, Course, CourseSegment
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
        "payment_plan_tier": payment_plan_tier,
    }

    data_clean = {k: v for k, v in data.items() if v is not None}

    course = Course(**data_clean)

    try:
        db.session.add(course)
        db.session.commit()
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
        db.session.add(course_segment)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise


def load_course(course_id: int) -> dict:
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
