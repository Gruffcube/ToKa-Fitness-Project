from .config import Config


def main() -> None:
    from .app import create_app

    app = create_app()
    app.run(port=Config.PORT)
