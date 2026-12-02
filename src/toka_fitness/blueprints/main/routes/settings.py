from flask import render_template, request, session
from flask_wtf import FlaskForm
from wtforms import BooleanField, RadioField, SubmitField
from wtforms.validators import InputRequired, Optional

from toka_fitness.blueprints.main import main_bp
from toka_fitness.services.settings import get_setting, set_setting


class SettingsForm(FlaskForm):
    use_enlarged_text = BooleanField("Use Enlarged Text", validators=[Optional()])
    theme = RadioField(
        "Theme",
        choices=[
            ("light", "Light"),
            ("dark", "Dark"),
        ],
        validators=[InputRequired()],
    )
    submit = SubmitField("Save")


@main_bp.route("/settings", methods=["GET", "POST"])
def settings():
    if request.method == "GET":
        form = SettingsForm(
            use_enlarged_text=get_setting("use_enlarged_text"),
            theme=get_setting("theme"),
        )
    else:
        form = SettingsForm()

    if form.validate_on_submit():
        set_setting("use_enlarged_text", form.use_enlarged_text.data)
        set_setting("theme", form.theme.data)
        print(form.use_enlarged_text.data)

    session.permanent = True

    return render_template("settings.html", form=form)
