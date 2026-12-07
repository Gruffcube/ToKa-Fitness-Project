from flask import render_template, abort
from flask_security import auth_required, current_user
from flask_wtf import FlaskForm

from toka_fitness.blueprints.main import main_bp
from toka_fitness.extensions import db
from toka_fitness.models import ChatChannel
from wtforms.fields import StringField
from wtforms.validators import DataRequired, Length

from toka_fitness.services.channels import get_all_channels, send_message


class ChatForm(FlaskForm):
    message = StringField(validators=[DataRequired(), Length(min=0, max=1000)])


@main_bp.route("/channels")
@auth_required()
def channels():
    all_channels = [
        {"name": channel.name, "id": channel.id} for channel in get_all_channels()
    ]

    return render_template("channels.html", channels=all_channels)


@main_bp.route("/channels/<channel_id>", methods=["GET", "POST"])
@auth_required()
def channel(channel_id):
    target_channel = db.session.get(ChatChannel, channel_id)
    if target_channel is None:
        abort(404)

    chat_form = ChatForm()

    if chat_form.validate_on_submit():
        message = chat_form.message.data
        user_id = current_user.id



        send_message(content=message, user_id=user_id, channel_id=channel_id)
        return 'OK'

    return render_template("channel.html", channel=target_channel, chat_form=chat_form)
