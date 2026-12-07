from flask import jsonify
from flask_security import auth_required

from toka_fitness.blueprints.api import api_bp
from toka_fitness.services.channels import load_messages


@api_bp.route("/channels/<channel_id>", methods=["GET"])
@auth_required()
def get_messages(channel_id):
    messages = [
        {
            "content": message.content,
            "sender_name": _name_from_email(message.sender.email),
            "sender_id": message.sender.id,
        }
        for message in load_messages(channel_id, amount=500)
    ]

    return jsonify(messages)


def _name_from_email(email):
    return email.split("@")[0]
