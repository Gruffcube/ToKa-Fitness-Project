from secrets import token_hex

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from toka_fitness.extensions import db


class LargeFile(db.Model):
    __tablename__ = "large_files"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: token_hex(16)
    )

    # General data
    location: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    original_filename: Mapped[str] = mapped_column(String, nullable=True)
    mimetype: Mapped[str] = mapped_column(
        String, nullable=False, default="application/octet-stream"
    )
    size: Mapped[int] = mapped_column(Integer, nullable=False)
