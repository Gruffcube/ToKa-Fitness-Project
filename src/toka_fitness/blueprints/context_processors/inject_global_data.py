from flask_security import current_user

from toka_fitness.services.settings import get_settings



def inject_global_data():
    return {
        "settings": get_settings(),
        "signed_in": current_user.is_authenticated,
    }
