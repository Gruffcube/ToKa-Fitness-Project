from flask_security import UserMixin, RoleMixin
from sqlalchemy import Boolean, ForeignKey, Integer, String, LargeBinary, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column

from toka_fitness.extensions import db

roles_users = db.Table(
    "roles_users",
    db.Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    db.Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True),
)


class User(db.Model, UserMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    payment_plan_id: Mapped[str] = mapped_column(
        ForeignKey("payment_plan.id"), nullable=False
    )

    # General data
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    fs_uniquifier: Mapped[str] = mapped_column(  # Required by flask-security-too
        String(255), unique=True, nullable=False
    )
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    password_hash = Mapped[bytes] = mapped_column(LargeBinary, nullable=False)

    # Relationships
    roles: Mapped[list["Role"]] = relationship(
        secondary=roles_users, back_populates="users"
    )


class Role(db.Model, RoleMixin):
    id: Mapped[str] = mapped_column(primary_key=True)

    # General data
    display_name = mapped_column(String, nullable=True, unique=True)
    description = mapped_column(Text, nullable=True)

    users: Mapped[list["User"]] = relationship(
        secondary=roles_users, back_populates="roles"
    )
