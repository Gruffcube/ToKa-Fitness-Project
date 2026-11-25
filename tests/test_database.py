from toka_fitness.app import create_app
from toka_fitness.extensions import db
from toka_fitness.models import *

app = create_app()

def test_database():
    with app.app_context():
        pass