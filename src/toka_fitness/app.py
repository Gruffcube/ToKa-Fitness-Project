from flask import Flask

from .config import Config, get_config_table


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    print(get_config_table(app.config))

    return app
