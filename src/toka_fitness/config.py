from typing import Any
from dotenv import load_dotenv, set_key
from tabulate import tabulate
import os
from secrets import token_hex

load_dotenv()


SECRET_VARIABLES = ["SECRET_KEY"] # Not printed by config_table
SECRET_VARIABLES = [i.strip().lower() for i in SECRET_VARIABLES]
print(SECRET_VARIABLES)


def get_environment_variable(name:str, default: Any) -> str:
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
        return value


def get_config_table(config):
    table_rows = []

    for key, value in config.items():
        if key.strip().lower() not in SECRET_VARIABLES:
            print(key)
            table_rows.append([key, value])

    return tabulate(table_rows, headers=["Variable", "Value"], tablefmt="fancy_grid")

class Config:
    SECRET_KEY = get_environment_variable("SECRET_KEY", token_hex(64))


