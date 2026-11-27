from pathlib import Path
import os
from toka_fitness.extensions import db

from sqlalchemy.exc import SQLAlchemyError

from toka_fitness.models import LargeFile
from secrets import token_hex
from toka_fitness.config import Config

def create_file(content: bytes, filename: str | None = None, mimetype: str | None = None):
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
        db_pointer.add()
        db.session.flush()
    except SQLAlchemyError:
        # Cleanup - No file written yet
        db.session.rollback()
        raise

    # Add actual file
    try:
        with open(filepath, mode='wb') as f:
            f.write(content)
        db.session.commit()
    except (OSError, SQLAlchemyError):
        # Cleanup
        db.session.rollback()
        try:
            os.remove(filepath)
        except FileNotFoundError:
            pass
        raise

    return db_pointer.id


