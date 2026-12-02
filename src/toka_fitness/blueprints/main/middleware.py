from flask_security import current_user

from . import main_bp


@main_bp.context_processor
def inject_global_data():
    return {
        "signed_in": current_user.is_authenticated,
    }
