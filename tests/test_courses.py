import json
from secrets import token_hex

from toka_fitness.app import create_app
from toka_fitness.extensions import db
from toka_fitness.services.accounts import create_account
from toka_fitness.services.courses import add_course_segment, create_course, load_course

app = create_app()


def test_create_course():
    with app.app_context():
        user = create_account(email=f"johndoe{token_hex(8)}", password=token_hex(32))

        print("Creating course")
        course_id = create_course(title="Test Course", description="Test Description")

        print("Creating course segments")
        for i in range(50):
            add_course_segment(
                course_id=course_id,
                title=f"Course segment {i + 1} title",
                description=f"Course segment {i + 1} description",
            )

        print("Loading course segments")
        course_json = json.dumps(
            load_course(course_id=course_id, user_id=user.id), indent=4
        )

        print(course_json)

        db.session.commit()
