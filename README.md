# Nov-Dec-Mock-2026-Task2

## How to setup

### School computers (or computer where you can't / don't want to install additional software)

Start by configuring the interpreter as a regular virtualenv (Python 3.14).

If you are in the virtual environment (shown by `(.venv)` at start of command prompt), you can continue. Otherwise, run `.venv\Scripts\activate` once the interpreter has finished configuring to enter it. 

Run `pip install uv` from inside the virtual environment to install a watered down version of uv (only version that doesn't require admin perms to install).

### Computers with admin perms

Install `uv` (a tool for python that allows easy management of dependencies and python versions). It is available at https://docs.astral.sh/uv/getting-started/installation/.

### After you have done this (all systems)

Run `uv run flask db upgrade` to create the database. 

Run `uv run flask seed-db` to seed the database. This creates mandatory db items such as payment plans. 

Run `uv run flask seed-dummy-db` to populate the database with dummy test data. 

## How to run

Run `uv run toka` to run the web server. 