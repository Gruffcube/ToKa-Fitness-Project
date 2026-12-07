from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from toka_fitness.extensions import db

if TYPE_CHECKING:
    from toka_fitness.models import User


class ChatChannel(db.Model):
    __tablename__ = "chat_channels"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # General data
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    # Relationships
    messages: Mapped[list["ChatMessage"]] = relationship(
        "ChatMessage", back_populates="channel"
    )


class ChatMessage(db.Model):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign keys
    channel_id: Mapped[int] = mapped_column(
        ForeignKey("chat_channels.id"), nullable=False
    )
    sender_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    # General Data
    time_sent: Mapped[float] = mapped_column(Float, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    # Relationships
    sender: Mapped["User"] = relationship(back_populates="messages")
    channel: Mapped["ChatChannel"] = relationship(
        "ChatChannel", back_populates="messages"
    )
