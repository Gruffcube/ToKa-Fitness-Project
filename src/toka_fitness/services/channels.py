import time

from toka_fitness.extensions import db
from toka_fitness.models import ChatChannel, ChatMessage


def send_message(user_id, channel_id, content):
    message = ChatMessage(
        channel_id=channel_id,
        sender_id=user_id,
        content=content.strip(),
        time_sent=time.time(),
    )
    db.session.add(message)
    db.session.commit()
    return message


def load_messages(channel_id, amount=100):
    messages = (
        db.session.execute(
            db.select(ChatMessage)
            .where(ChatMessage.channel_id == channel_id)
            .order_by(ChatMessage.time_sent.desc(), ChatMessage.id.desc())
            .limit(amount)
        )
        .scalars()
        .all()
    )

    return messages


def create_channel(name):
    channel = ChatChannel(name=name)
    db.session.add(channel)
    db.session.commit()
    return channel


def get_all_channels():
    channels = db.session.execute(db.select(ChatChannel)).scalars().all()

    return channels
