from flask import current_app
from flask_security.utils import hash_password
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from toka_fitness.exceptions import AccountExistsError
from toka_fitness.extensions import db


def create_account(email: str, password: str, roles: list[str] | None = None):
    email = email.strip().lower()
    password = password.strip()

    # Set default roles if none provided
    if roles is None:
        roles = ["user"]

    # Ensure user with username does not exist
    if current_app.extensions["user_datastore"].find_user(email=email):
        raise AccountExistsError(
            f'ERROR: User with email address "{email}" already exists'
        )

    # Hash password
    password_hash = hash_password(password)

    # Add user to database
    user = current_app.extensions["user_datastore"].create_user(
        email=email, password_hash=password_hash, roles=roles
    )

    try:
        db.session.commit()
        print(f"Created user: {email}")
    except (IntegrityError, SQLAlchemyError) as err:
        print(f"Failed to create user: {email}. Reason: {err}")
        db.session.rollback()

    return user
