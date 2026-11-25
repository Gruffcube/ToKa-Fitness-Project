from flask import Flask

from .blueprints.api import api_bp
from .blueprints.main import main_bp
from .config import Config, get_config_table


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    print(get_config_table(app.config))
    return app
