from typing import TYPE_CHECKING

from flask_security import RoleMixin, UserMixin
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from toka_fitness.models import Course, PaymentPlan, ChatMessage

from toka_fitness.extensions import db

roles_users = db.Table(
    "roles_users",
    db.Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    db.Column("role_name", String, ForeignKey("roles.name"), primary_key=True),
)


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    payment_plan_name: Mapped[str] = mapped_column(
        ForeignKey("payment_plans.name"), nullable=False, default="free"
    )

    # General data
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    fs_uniquifier: Mapped[str] = mapped_column(  # Required by flask-security-too
        String(255), unique=True, nullable=False
    )
    active: Mapped[bool] = mapped_column(Boolean, nullable=False)
    password: Mapped[str] = mapped_column(
        String, nullable=False
    )  # Actually a hash, flask security too expects the field to be called "password"

    # Relationships
    roles: Mapped[list["Role"]] = relationship(
        secondary=roles_users, back_populates="users"
    )
    courses: Mapped[list["Course"]] = relationship(back_populates="uploader")
    payment_plan: Mapped["PaymentPlan"] = relationship(back_populates="subscribers")
    messages: Mapped[list["ChatMessage"]] = relationship(back_populates="sender")

    def __repr__(self):
        return f"User: {self.id}, Email: {self.email}"


class Role(db.Model, RoleMixin):
    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(primary_key=True)

    # General data
    display_name: Mapped[str] = mapped_column(String, nullable=True, unique=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    users: Mapped[list["User"]] = relationship(
        secondary=roles_users, back_populates="roles"
    )

    def __repr__(self) -> str:
        return f"<Role: {self.name}, Display_Name: {self.display_name}, Description: {self.description}>"
