import io
import random
from pathlib import Path

from flask import current_app
from PIL import Image

from toka_fitness.services.db_filesystem import create_file

COURSE_TYPES = {
    "pilates",
    "crossfit",
    "yoga",
    "weightlifting",
    "jogging",
    "boxing",
    "dance fitness",
    "calisthenics",
}
COURSE_DESC_STARTS = {
    "In this course, we will learn {}.",
    "This course focuses on {}.",
    "This course is about {}.",
    "This is a course about {}.",
    "This course should teach you {}.",
}
COURSE_DIFFICULTY_LEVEL = {"beginner", "easy", "intermediate", "hard", "advanced"}
COURSE_DIFFICULTY_SENTENCES = {
    "The difficulty rating for this course is {}.",
    "This course is rated {} difficulty.",
}
SEGMENT_DESC_STARTS = ("This is segment {}.", "Segment {}.")

DUMMY_THUMBNAIL_BY_TYPE = {
    "boxing": "boxing.webp",
    "calisthenics": "calisthenics.avif",
    "crossfit": "crossfit.jpg",
    "dance fitness": "dance fitness.jpg",
    "jogging": "jogging.jpg",
    "pilates": "pilates.jpg",
    "weightlifting": "weightlifting.webp",
    "yoga": "yoga.webp",
}


def generate_dummy_course_data():
    courses = []

    for course_type in COURSE_TYPES:
        base_thumbnail = DUMMY_THUMBNAIL_BY_TYPE.get(course_type)

        for course_desc_start in COURSE_DESC_STARTS:
            for course_difficulty_sentence in COURSE_DIFFICULTY_SENTENCES:
                for course_difficulty in COURSE_DIFFICULTY_LEVEL:
                    course_desc = " ".join(
                        (
                            course_desc_start.format(course_type),
                            course_difficulty_sentence.format(course_difficulty),
                        )
                    )
                    courses.append(
                        {
                            "description": course_desc,
                            "title": f"{course_type} - {course_difficulty}".title(),
                            "base_thumbnail": base_thumbnail,
                        }
                    )

    random.shuffle(courses)
    for course in courses:
        _populate_segments(course)

    return courses


def _populate_segments(course):
    course["segments"] = []
    for i in range(random.randint(3, 10)):
        segment = " ".join((random.choice(SEGMENT_DESC_STARTS).format(i + 1),))
        course["segments"].append({"description": segment})


def get_base_dummy_thumbnails():
    dummy_thumbnail_names = [
        "boxing.webp",
        "calisthenics.avif",
        "crossfit.jpg",
        "dance fitness.jpg",
        "jogging.jpg",
        "pilates.jpg",
        "weightlifting.webp",
        "yoga.webp",
    ]

    thumbnails = {}

    for dummy_name in dummy_thumbnail_names:
        with current_app.open_resource(
            Path("static", "images", dummy_name), mode="rb"
        ) as f:
            file_bytes = f.read()

        file_bytes = convert_to_webp_bytes(input_bytes=file_bytes, quality=85)

        file_id = create_file(
            content=file_bytes, mimetype="image/webp", filename=dummy_name
        )

        thumbnails[dummy_name] = file_id

    return thumbnails


def convert_to_webp_bytes(input_bytes: bytes, quality: int = 85) -> bytes:
    input_buffer = io.BytesIO(input_bytes)
    img = Image.open(input_buffer)

    output_buffer = io.BytesIO()
    img.save(output_buffer, format="webp", quality=quality)

    return output_buffer.getvalue()
