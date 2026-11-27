import io
import json
import random
from secrets import token_hex

from PIL import Image, ImageDraw, ImageFont

from toka_fitness.app import create_app
from toka_fitness.extensions import db
from toka_fitness.services.accounts import create_account
from toka_fitness.services.courses import (
    add_course_segment,
    create_course,
    load_course,
    save_course_data,
)
from toka_fitness.services.db_filesystem import create_file

app = create_app()


def test_create_course():
    with app.app_context():
        for _ in range(50):
            user = create_account(
                email=f"johndoe{token_hex(8)}", password=token_hex(32)
            )

            print("Creating course")
            course_title = f"Test Course {token_hex(4)}"
            course_thumbnail_id = _create_thumbnail(course_title)
            course_id = create_course(
                title=course_title,
                description="Test Description",
                thumbnail_id=course_thumbnail_id,
            )

            course_segment_ids = []
            print("Creating course segments")
            for i in range(random.randint(1, 20)):
                section_title = f"{course_title}\nSegment {i + 1}"
                section_thumbnail_id = _create_thumbnail(section_title)

                course_segment_id = add_course_segment(
                    course_id=course_id,
                    title=section_title,
                    description=f"Course segment {i + 1} description",
                    thumbnail_id=section_thumbnail_id,
                ).id

                course_segment_ids.append(course_segment_id)

            print("Saving segment progress")
            for course_segment_id in course_segment_ids:
                extra_data = [
                    [token_hex(4) for _ in range(random.randint(1, 5))]
                    for _ in range(random.randint(1, 5))
                ]
                save_course_data(
                    course_segment_id,
                    user.id,
                    video_progress=random.uniform(0.0, 100.0),
                    extra_data=extra_data,
                )

            print("Loading course segments")
            course_json = json.dumps(
                load_course(course_id=course_id, user_id=user.id), indent=4
            )

            print(course_json)

        db.session.commit()


def _create_thumbnail(name):
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except OSError:
        font = ImageFont.load_default()

    image = Image.new("RGBA", (500, 500), (0, 255, 0))
    draw = ImageDraw.Draw(image)
    draw.text((0, 0), name, font=font, fill=(0, 0, 0))

    buffer = io.BytesIO()
    image.save(buffer, format="WEBP")
    pixel_bytes: bytes = buffer.getvalue()

    file_id = create_file(content=pixel_bytes, mimetype="image/webp")
    return file_id
