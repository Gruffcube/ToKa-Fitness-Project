from flask import render_template, session
from flask_wtf import FlaskForm
from wtforms import BooleanField, SubmitField
from wtforms.validators import DataRequired

from toka_fitness.blueprints.main import main_bp


class SettingsForm(FlaskForm):
    use_enlarged_text = BooleanField(
        "Use Enlarged Text", validators=[DataRequired()], default=False
    )
    submit = SubmitField("Save")


@main_bp.route("/settings")
def settings():
    form = SettingsForm()
    if form.validate_on_submit():
        session["use_enlarged_text"] = form.use_enlarged_text.data

    return render_template("settings.html", form=form)
