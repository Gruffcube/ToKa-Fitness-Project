from flask_security import current_user

from toka_fitness.services.settings import get_settings


def inject_global_data():
    if current_user.is_authenticated:
        user_id = current_user.id
    else:
        user_id = "null"

    return {
        "settings": get_settings(),
        "signed_in": current_user.is_authenticated,
        "user_id": user_id,
    }
