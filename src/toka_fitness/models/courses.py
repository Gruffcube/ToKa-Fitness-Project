from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from toka_fitness.extensions import db

if TYPE_CHECKING:
    from toka_fitness.models import LargeFile, User


class UserCourseSegment(db.Model):
    __tablename__ = "users_course_segments"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    course_segment_id: Mapped[int] = mapped_column(
        ForeignKey("course_segments.id", ondelete="CASCADE"), primary_key=True
    )

    # General data
    video_progress: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    extra_data: Mapped[str] = mapped_column(Text, nullable=True)

    # Relationships
    course_segment: Mapped["CourseSegment"] = relationship(
        back_populates="users_course_segments"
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
        back_populates="course", order_by="CourseSegment.id"
    )
    thumbnail: Mapped["LargeFile | None"] = relationship(uselist=False)


class CourseSegment(db.Model):
    __tablename__ = "course_segments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id", ondelete="CASCADE"), nullable=False
    )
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
    users_course_segments: Mapped[list["UserCourseSegment"]] = relationship(
        back_populates="course_segment"
    )
