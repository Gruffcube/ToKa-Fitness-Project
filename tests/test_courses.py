import json

from toka_fitness.app import create_app
from toka_fitness.extensions import db
from toka_fitness.services.courses import add_course_segment, create_course, load_course

app = create_app()


def test_create_course():
    with app.app_context():
        course_id = create_course(title="Test Course", description="Test Description")

        for i in range(5):
            add_course_segment(
                course_id=course_id,
                title=f"Course segment {i + 1} title",
                description=f"Course segment {i + 1} description",
            )

        course_json = json.dumps(load_course(course_id=course_id), indent=4)

        print(course_json)

        db.session.commit()
