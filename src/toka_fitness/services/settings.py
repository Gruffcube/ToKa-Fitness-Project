from flask import session


def get_setting(setting_name):
    session_key_name = f"settings-{setting_name}"
    setting = session.get(session_key_name, None)
    if setting is None:
        setting = DEFAULT_SETTINGS[setting_name]

    session[session_key_name] = setting

    return setting


def set_setting(setting_name, value):
    session_key_name = f"settings-{setting_name}"
    session[session_key_name] = value


def get_settings():
    return {k: get_setting(k) for k, _ in DEFAULT_SETTINGS.items()}


DEFAULT_SETTINGS = {
    "use_enlarged_text": False,
    "theme": "light",
}
