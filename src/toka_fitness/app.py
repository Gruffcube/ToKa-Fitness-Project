from flask import Flask

from .config import Config, get_config_table
from .blueprints.main import main_bp
from .blueprints.api import api_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    print(get_config_table(app.config))
    return app
