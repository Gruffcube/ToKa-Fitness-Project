import click
import itertools
from .extensions import db
from .models import Role


def register_commands(app):
    app.cli.add_command(seed_db)

def get_default_db_items():
    default_roles = [Role(id='user', display_name='User', description='A normal user'), Role(id='admin', display_name='Admin', description='An administrator')]
    return default_roles

@click.command('seed-db')
def seed_db():
    for item in get_default_db_items():
        db.session.merge(item)

    db.session.commit()