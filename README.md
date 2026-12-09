# Nov-Dec-Mock-2026-Task2

**WARNING: THIS IS A PROTOTYPE SCHOOL PROJECT MADE UNDER A VERY SHORT TIMESPAN. NOT PRODUCTION READY. SPAGHETTI CODED**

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

## Commands

 - `uv run toka` - Runs the web server.
 - `uv run flask db upgrade` - Creates / updates the database.
 - `uv run flask seed-db` - Populates database with default roles, payment plans, etc.
 - `uv run flask seed-dummy-db` - Populates database with dummy data. 

## Environment Variables

- `INSTANCE_DIRECTORY` - Path to the directory for instance-specific files (such as the SQLite database and uploads). Defaults to `<project_root>/instance`
- `DEBUG` - Debug mode. Default is `True`
- `TESTING` - Should be `True` for pytests. `False` by default
- `PORT` - Port number the server listens on. Default is `5000`
- `HOST` - Network interface IP address to bind to. Default is `127.0.0.1`. Debug mode overrides this to `127.0.0.1`, as it has a high risk of remote code execution
- `SQLALCHEMY_DATABASE_URI` - Database connection string for SQLAlchemy. Defaults to `sqlite:///<INSTANCE_DIRECTORY>/toka_fitness.db`
- `LARGE_FILES_LOCATION` - Directory path where large uploaded files are stored. Defaults to `<INSTANCE_DIRECTORY>/large_files`
- `SECRET_KEY` - Secret key used by Flask to sign session cookies and CSRF tokens. Generated and saved to disk automatically on first run
- `SECURITY_PASSWORD_SALT` - Password hashing salt used by Flask-Security-Too. Generated and saved to disk automatically on first run
- `SESSION_COOKIE_SECURE` - If enabled, the session cookie will only be attached to https connections. Disable for local testing, always enable in production. 
