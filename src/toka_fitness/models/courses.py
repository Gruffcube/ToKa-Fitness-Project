from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from toka_fitness.extensions import db

if TYPE_CHECKING:
    from toka_fitness.models.large_files import LargeFile
    from toka_fitness.models.users import User

users_course_segments = db.Table(
    "users_course_segments",
    db.Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    db.Column(
        "course_segment_id", Integer, ForeignKey("course_segments.id"), primary_key=True
    ),
    db.Column("video_progress", Float, default=0.0, nullable=False),
    db.Column("extra_data", Text, nullable=True),
)


class Course(db.Model):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    uploader_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=True)
    thumbnail_id: Mapped[str] = mapped_column(
        ForeignKey("large_files.id"), nullable=True
    )

    # General data
    required_payment_plan_tier: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0
    )
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    # Relationships
    uploader: Mapped["User | None"] = relationship(back_populates="courses")
    course_segments: Mapped[list["CourseSegment"]] = relationship(
        back_populates="course"
    )
    thumbnail: Mapped["LargeFile | None"] = relationship(uselist=False)


class CourseSegment(db.Model):
    __tablename__ = "course_segments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"), nullable=False)
    thumbnail_id: Mapped[str] = mapped_column(
        ForeignKey("large_files.id"), nullable=True
    )
    video_id: Mapped[str] = mapped_column(ForeignKey("large_files.id"), nullable=True)

    # General data
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    # Relationships
    course: Mapped["Course"] = relationship(back_populates="course_segments")
    thumbnail: Mapped["LargeFile | None"] = relationship(
        uselist=False, foreign_keys=[thumbnail_id]
    )
    video: Mapped["LargeFile | None"] = relationship(
        uselist=False, foreign_keys=[video_id]
    )
