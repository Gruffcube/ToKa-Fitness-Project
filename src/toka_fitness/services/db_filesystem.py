import os
from pathlib import Path
from secrets import token_hex

from sqlalchemy.exc import SQLAlchemyError

from toka_fitness.config import Config
from toka_fitness.extensions import db
from toka_fitness.models import LargeFile


def create_file(
    content: bytes, filename: str | None = None, mimetype: str | None = None
) -> str:
    """Adds a db file.

    May raise an SQLAlchemyError or OSError.
    """
    db_pointer = LargeFile()
    location = token_hex(16)

    if filename is not None:
        db_pointer.original_filename = filename
    if mimetype is not None:
        db_pointer.mimetype = mimetype

    db_pointer.size = len(content)
    db_pointer.location = location

    filepath = Path(Config.LARGE_FILES_LOCATION, location)

    # Add db pointer
    try:
        db.session.add(db_pointer)
        db.session.flush()
    except SQLAlchemyError:
        # Cleanup - No file written yet
        db.session.rollback()
        raise

    # Add actual file
    try:
        with open(filepath, mode="wb") as f:
            f.write(content)
        db.session.commit()
    except OSError, SQLAlchemyError:
        # Cleanup
        db.session.rollback()
        try:
            os.remove(filepath)
        except FileNotFoundError:
            pass
        raise

    return db_pointer.id


def load_file(id: str, load_content: bool = True) -> dict:
    db_pointer = db.session.get(LargeFile, id)

    if db_pointer is None:
        raise FileNotFoundError(f"File with id {id} not found")

    if load_content:
        filepath = Path(Config.LARGE_FILES_LOCATION, db_pointer.location)
        try:
            with open(filepath, mode="rb") as f:
                content = f.read()
        except FileNotFoundError:
            raise FileNotFoundError(
                f"File with id {id} not found. The db pointer does exist however, signifying the db pointer is orphaned."
            )

        return {
            "content": content,
            "filename": db_pointer.original_filename,
            "mimetype": db_pointer.mimetype,
            "size": db_pointer.size,
        }

    else:
        return {
            "filename": db_pointer.original_filename,
            "mimetype": db_pointer.mimetype,
            "size": db_pointer.size,
        }


def update_file(
    id: str,
    content: bytes | None = None,
    filename: str | None = None,
    mimetype: str | None = None,
):
    """Updates a db file.

    May raise an SQLAlchemyError or OSError.
    """
    db_pointer = db.session.get(LargeFile, id)

    if db_pointer is None:
        raise FileNotFoundError(f"File with id {id} not found")

    if content:
        path = Path(Config.LARGE_FILES_LOCATION, db_pointer.location)
        temp_path = Path(Config.LARGE_FILES_LOCATION, "temp", db_pointer.location)

        db_pointer.size = len(content)

        try:
            os.makedirs(temp_path.parent, exist_ok=True)
            with open(temp_path, mode="wb") as f:
                f.write(content)

            db.session.commit()
        except OSError, SQLAlchemyError:
            try:
                os.remove(temp_path)
            except FileNotFoundError:
                pass

            db.session.rollback()
            raise
        else:
            os.replace(temp_path, path)

        return

    else:
        if filename is not None:
            db_pointer.original_filename = filename
        if mimetype is not None:
            db_pointer.mimetype = mimetype

        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise


def delete_file(id: str) -> None:
    """Deletes a db file.

    May raise an SQLAlchemyError or OSError.
    """
    db_pointer = db.session.get(LargeFile, id)
    if db_pointer is None:
        raise FileNotFoundError(f"File with id {id} not found")

    filepath = Path(Config.LARGE_FILES_LOCATION, db_pointer.location)
    db.session.delete(db_pointer)

    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise

    try:
        os.remove(filepath)
    except FileNotFoundError:
        pass
    except OSError as e:
        e.add_note(
            f"Could not delete the data for file {id}, but the db_pointer was successfuly deleted. The data is now orphaned. Data path: {filepath}"
        )
        raise
