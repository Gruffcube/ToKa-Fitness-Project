from typing import TYPE_CHECKING
from secrets import token_hex

from sqlalchemy import Float, ForeignKey, Integer, Text, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from toka_fitness.extensions import db

class LargeFile(db.Model):
    __tablename__ = "large_files"

    id = db.Column(db.String, primary_key=True, default=token_hex(16))

    # General data
    location: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    original_filename: Mapped[str] = mapped_column(String)
    mimetype: Mapped[str] = mapped_column(String, nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)