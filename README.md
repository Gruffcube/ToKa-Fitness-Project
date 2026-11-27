# Nov-Dec-Mock-2026-Task2

## How to run

### School computers (PyCharm)

Start by configuring the interpreter as a virtualenv (Python 3.14).

If you are in the virtual environment (shown by `(.venv)` at start of command prompt), you can continue. Otherwise, run `.venv\Scripts\activate` once the interpreter has finished configuring to enter it. 

Run `pip install uv` from inside the virtual environment to install a watered down version of uv (only version that doesn't require admin perms to run).

Run `uv run flask db upgrade` to create the database and `uv run flask seed-db` to seed it. 

Run `uv run toka` to run the application. 

### Computers with admin perms

Install `uv` (a tool for python that allows easy management of dependencies and python versions)

Run `uv run flask db upgrade` to create the database and `uv run flask seed-db` to seed it. 

Run `uv run toka` to run the application. 