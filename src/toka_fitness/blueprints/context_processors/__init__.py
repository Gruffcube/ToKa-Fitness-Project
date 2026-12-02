from .inject_global_data import inject_global_data


def register_context_processors(app):
    app.context_processor(inject_global_data)
