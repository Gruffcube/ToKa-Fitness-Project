from flask import render_template, abort
from flask_security import auth_required, current_user
from toka_fitness.blueprints.main import main_bp
from toka_fitness.extensions import db
from toka_fitness.models import ChatChannel

from toka_fitness.services.channels import get_all_channels

@main_bp.route('/channels')
@auth_required()
def channels():
    all_channels = [{'name': channel.name, 'id': channel.id} for channel in get_all_channels()]

    return render_template("channels.html", channels=all_channels)

@main_bp.route('/channels/<channel_id>')
@auth_required()
def channel(channel_id):
    target_channel = db.session.get(ChatChannel, channel_id)
    if target_channel is None:
        abort(404)

    return render_template("channel.html", channel=target_channel)