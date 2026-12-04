import os
from pathlib import Path
from secrets import token_hex
from typing import Any
from datetime import timedelta
from dotenv import load_dotenv, set_key
from tabulate import tabulate

load_dotenv()


# These constants must be lowercase and stripped
SECRET_VARIABLES = [
    "secret_key",
    "security_password_salt",
]  # Not printed by config_table.
MANUAL_VARIABLES = [
    "security_password_salt",
    "debug",
    "testing",
    "port",
    "host",
    "sqlalchemy_database_uri",
    "large_files_location",
    "secret_key",
    "instance_directory",
]  # Display at top of config table. These are loaded from disk
TRUE_STRINGS = [
    "true",
    "t",
    "1",
    "y",
    "yes",
]  # What counts as a True in an environment variable


def get_environment_variable(name: str, default: Any) -> str:
    """Loads environment variable.
    Sets the environment variable to its default value if it does not exist.

    Returns the value of the environment variable.
    """
    value = os.getenv(name)
    default = str(default).strip()

    if value is None:
        set_key(".env", name, default)
        os.environ[name] = default
        return default

    else:
        return value.strip()


def get_config_table(config):
    table_rows = []

    for key, value in config.items():
        if key.strip().casefold() in SECRET_VARIABLES:
            continue
        elif key.strip().casefold() in MANUAL_VARIABLES:
            table_rows.insert(0, [key, _format_env_var(value), "manual"])
        else:
            table_rows.append([key, _format_env_var(value), "auto"])

    return tabulate(
        table_rows,
        headers=["Variable", "Value", "Variable Type"],
        tablefmt="psql",
        maxcolwidths=[None, 100, None],
        break_long_words=True,
    )


def _format_env_var(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    else:
        return str(value).strip()


class Config:
    project_root = Path(__file__).resolve().parents[2]

    # Loaded
    INSTANCE_DIRECTORY = Path(
        get_environment_variable("INSTANCE_DIRECTORY", Path(project_root, "instance"))
    )
    DEBUG = get_environment_variable("DEBUG", True).casefold() in TRUE_STRINGS
    TESTING = get_environment_variable("TESTING", False).casefold() in TRUE_STRINGS
    PORT = get_environment_variable("PORT", 5000)
    HOST = get_environment_variable("HOST", "127.0.0.1")
    SQLALCHEMY_DATABASE_URI = get_environment_variable(
        "SQLALCHEMY_DATABASE_URI",
        f"sqlite:///{Path(INSTANCE_DIRECTORY, 'toka_fitness.db')}",
    )
    LARGE_FILES_LOCATION = Path(
        get_environment_variable(
            "LARGE_FILES_LOCATION", Path(INSTANCE_DIRECTORY, "large_files")
        )
    )
    SECRET_KEY = get_environment_variable("SECRET_KEY", token_hex(32))
    SECURITY_PASSWORD_SALT = get_environment_variable(
        "SECURITY_PASSWORD_SALT", token_hex(32)
    )
    SESSION_COOKIE_SECURE = get_environment_variable("SESSION_COOKIE_SECURE", False)

    # Constant
    SECURITY_REGISTERABLE = True
    SECURITY_SEND_REGISTER_EMAIL = False
    SECURITY_PASSWORD_HASH = "bcrypt"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_DURATION = timedelta(days=15)
    SECURITY_DEFAULT_REMEMBER_ME = True


    if DEBUG:
        HOST = "127.0.0.1"  # Do not remove this. Debug has a high risk of remote code execution

    del project_root  # Remove temporary variables
