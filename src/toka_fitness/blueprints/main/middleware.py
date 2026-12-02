from flask import request
from . import main_bp
from flask_security import current_user

@main_bp.context_processor
def inject_global_data():
    return dict(
        signed_in=current_user.is_authenticated,
    )