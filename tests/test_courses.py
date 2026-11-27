from toka_fitness.app import create_app
from toka_fitness.services.courses import create_course

app = create_app()


def test_create_course():
    with app.app_context():
        pass
