import io
import random
from pathlib import Path

from flask import current_app
from PIL import Image

from toka_fitness.services.db_filesystem import create_file

COURSE_TYPES = (
    "pilates",
    "crossfit",
    "yoga",
    "weightlifting",
    "jogging",
    "boxing",
    "dance fitness",
    "calisthenics",
)

COURSE_DIFFICULTY_LEVEL = (
    "beginner",
    "easy",
    "intermediate",
    "hard",
    "advanced",
)

COURSE_FOCUS_BY_TYPE = {
    "boxing": "footwork, guard discipline, punch combinations, and bag conditioning",
    "calisthenics": "bodyweight control, core stability, pull/push progressions, and mobility",
    "crossfit": "functional strength, high-intensity metabolic conditioning, and barbell/gymnastic skills",
    "dance fitness": "rhythm, coordination, full-body cardio endurance, and upbeat choreography",
    "jogging": "aerobic base building, cadence, breathing rhythm, and steady-state endurance",
    "pilates": "deep core engagement, spinal alignment, posture, and controlled muscular endurance",
    "weightlifting": "compound lift mechanics, progressive overload, power output, and safe form",
    "yoga": "breathwork, flexibility, balance, joint mobility, and mindful movement",
}

COURSE_DIFFICULTY_NOTES = {
    "beginner": "Ideal for newcomers building foundational form and confidence at a manageable pace.",
    "easy": "Low-impact and approachable, suited for recovery days or easing into regular training.",
    "intermediate": "Designed for regular movers ready for longer intervals, fuller ranges of motion, and steady progression.",
    "hard": "Demanding sessions with higher intensity, shorter rest periods, and stronger stamina requirements.",
    "advanced": "High-output training focused on technical precision, peak exertion, and challenging progressions.",
}

COURSE_DESC_TEMPLATES = (
    "Build {course_type} skills with structured sessions covering {focus}. {difficulty_note}",
    "A {difficulty} {course_type} programme centred on {focus}. {difficulty_note}",
    "Develop consistency in {course_type} through guided routines focused on {focus}. {difficulty_note}",
    "Train {focus} in this {difficulty} {course_type} course. {difficulty_note}",
)

SEGMENT_TEMPLATES = {
    "warmup": (
        "Warm-Up Block {num}: Prepare for {course_type} with light mobility drills, joint rotations, "
        "and gradual dynamic movement to raise heart rate safely."
    ),
    "skill": (
        "Technique & Skill Block {num}: Focus on clean mechanics and control for {focus} at a "
        "{difficulty} standard before increasing tempo."
    ),
    "conditioning": (
        "Conditioning Block {num}: Work through timed intervals and repeatable rounds targeting "
        "{focus} while maintaining steady breathing and form."
    ),
    "cooldown": (
        "Cool-Down & Mobility Block {num}: Lower heart rate gradually with targeted stretching, "
        "postural reset, and controlled recovery breathing."
    ),
}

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
        focus = COURSE_FOCUS_BY_TYPE[course_type]

        for template in COURSE_DESC_TEMPLATES:
            for course_difficulty in COURSE_DIFFICULTY_LEVEL:
                difficulty_note = COURSE_DIFFICULTY_NOTES[course_difficulty]
                course_desc = template.format(
                    course_type=course_type,
                    focus=focus,
                    difficulty=course_difficulty,
                    difficulty_note=difficulty_note,
                )
                courses.append(
                    {
                        "description": course_desc,
                        "title": f"{course_type} - {course_difficulty}".title(),
                        "base_thumbnail": base_thumbnail,
                        "course_type": course_type,
                        "difficulty": course_difficulty,
                    }
                )

    random.shuffle(courses)
    for course in courses:
        _populate_segments(course)

    return courses


def _build_segment_description(
    segment_index: int,
    total_segments: int,
    course_type: str,
    difficulty: str,
) -> str:
    focus = COURSE_FOCUS_BY_TYPE[course_type]
    seg_num = segment_index + 1

    if segment_index == 0:
        phase = "warmup"
    elif segment_index == total_segments - 1:
        phase = "cooldown"
    elif segment_index % 3 == 1:
        phase = "skill"
    else:
        phase = "conditioning"

    return SEGMENT_TEMPLATES[phase].format(
        num=seg_num,
        course_type=course_type,
        focus=focus,
        difficulty=difficulty,
    )


def _populate_segments(course):
    total_segments = random.randint(3, 50)
    course["segments"] = [
        {
            "description": _build_segment_description(
                segment_index=i,
                total_segments=total_segments,
                course_type=course["course_type"],
                difficulty=course["difficulty"],
            )
        }
        for i in range(total_segments)
    ]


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
