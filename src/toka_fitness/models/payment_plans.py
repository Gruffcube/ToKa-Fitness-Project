from typing import TYPE_CHECKING

from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from toka_fitness.extensions import db

if TYPE_CHECKING:
    from toka_fitness.models import User


class PaymentPlan(db.Model):
    __tablename__ = "payment_plans"

    name: Mapped[str] = mapped_column(String, primary_key=True)

    # General data
    display_name: Mapped[str] = mapped_column(String, unique=True, nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    tier: Mapped[int] = mapped_column(Integer, nullable=False)
    cost_per_month: Mapped[int] = mapped_column(Integer, nullable=True)

    # Relationships
    subscribers: Mapped[list["User"]] = relationship(
        "User", back_populates="payment_plan"
    )

    def __repr__(self) -> str:
        return f"<PaymentPlan: {self.name}, Display_Name: {self.display_name}, Description: {self.description}>"
