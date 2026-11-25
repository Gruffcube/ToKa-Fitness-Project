import os
from pathlib import Path
from secrets import token_hex
from typing import Any

from dotenv import load_dotenv, set_key
from tabulate import tabulate

load_dotenv()


# These constants must be lowercase and stripped
SECRET_VARIABLES = ["secret_key"]  # Not printed by config_table.
MANUAL_VARIABLES = [
    "debug",
    "testing",
    "port",
    "host",
    "sqlalchemy_database_uri",
    "large_files_location",
    "secret_key",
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
            table_rows.insert(0, [key, value, "manual"])
        else:
            table_rows.append([key, value, "auto"])

    return tabulate(
        table_rows,
        headers=["Variable", "Value", "Variable Type"],
        tablefmt="fancy_grid",
    )


class Config:
    project_root = Path(__file__).resolve().parents[2]
    default_data_directory = project_root / "instance" / "data"

    DEBUG = get_environment_variable("DEBUG", False).casefold() in TRUE_STRINGS
    TESTING = get_environment_variable("TESTING", False).casefold() in TRUE_STRINGS
    PORT = get_environment_variable("PORT", 5000)
    HOST = get_environment_variable("HOST", "127.0.0.1")
    SQLALCHEMY_DATABASE_URI = get_environment_variable(
        "SQLALCHEMY_DATABASE_URI", f"sqlite:///{default_data_directory / 'db.sqlite3'}"
    )
    LARGE_FILES_LOCATION = get_environment_variable(
        "LARGE_FILES_LOCATION", default_data_directory / "large_files"
    )
    SECRET_KEY = get_environment_variable("SECRET_KEY", token_hex(64))

    if DEBUG:
        HOST = "127.0.0.1"  # Do not remove this. Debug has a high risk of remote code execution

    del project_root, default_data_directory  # Remove temporary variables
