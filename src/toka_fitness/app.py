import os

from flask import Flask
from flask_security import SQLAlchemyUserDatastore

from .blueprints.context_processors import register_context_processors
from .commands import register_commands
from .config import Config, get_config_table
from .extensions import db, migrate, security


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Database setup
    db.init_app(app)

    from . import models  # noqa: F401 - DO NOT EDIT THIS COMMENT
    from .models import Role, User

    migrate.init_app(app, db, render_as_batch=True)

    # Setup Flask-Security-Too
    user_datastore = SQLAlchemyUserDatastore(db, User, Role)
    app.extensions["user_datastore"] = user_datastore
    security.init_app(app, user_datastore)

    # Register blueprints
    from .blueprints.api import api_bp
    from .blueprints.main import main_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    register_context_processors(app)

    # Create directories
    os.makedirs(Config.INSTANCE_DIRECTORY, exist_ok=True)
    os.makedirs(Config.LARGE_FILES_LOCATION, exist_ok=True)

    # Register all click commands
    register_commands(app)

    # Print config
    with app.app_context():
        print(get_config_table(app.config))

    return app
