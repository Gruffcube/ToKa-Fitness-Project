import click

from .extensions import db
from .models import PaymentPlan, Role


def register_commands(app):
    app.cli.add_command(seed_db)


def get_default_db_items():
    default_roles = [
        Role(id="user", display_name="User", description="A normal user"),
        Role(id="admin", display_name="Admin", description="An administrator"),
    ]
    default_payment_plans = [
        PaymentPlan(
            id="free",
            display_name="Free Plan",
            description="The free plan (default)",
        ),
        PaymentPlan(
            id="premium",
            display_name="ToKa Premium",
            description="The regular premium plan",
            tier=1,
            cost_per_month=399,
        ),
        PaymentPlan(
            id="premium_plus",
            display_name="ToKa Premium Plus",
            description="The advanced premium plan",
            tier=2,
            cost_per_month=1199,
        ),
    ]

    return default_roles + default_payment_plans


@click.command("seed-db")
def seed_db():
    for item in get_default_db_items():
        click.echo(f"Seeding: {item})")
        db.session.merge(item)

    db.session.commit()
    click.echo("Seeding complete")
