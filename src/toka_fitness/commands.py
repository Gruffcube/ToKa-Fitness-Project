import click

from .extensions import db
from .models import PaymentPlan, Role
from .services.accounts import create_account


def register_commands(app):
    app.cli.add_command(seed_db)
    app.cli.add_command(add_admin)


def get_default_db_items():
    default_roles = [
        Role(
            name="user",
            display_name="User",
            description="A normal user. This is the default.",
        ),
        Role(
            name="curator",
            display_name="Curator",
            description="A curator. Can manually approve content that is highly accurate.",
        ),
        Role(
            name="moderator",
            display_name="Moderator",
            description="A moderator. Can ban users and approve content that is not harmful.",
        ),
        Role(
            name="admin",
            display_name="Admin",
            description="An administrator. Full access to the site.",
        ),
    ]
    default_payment_plans = [
        PaymentPlan(
            name="free",
            display_name="Free Plan",
            description="The free plan. This is the default.",
            tier=0,
        ),
        PaymentPlan(
            name="premium",
            display_name="ToKa Premium",
            description="The regular premium plan.",
            tier=1,
            cost_per_month=399,
        ),
        PaymentPlan(
            name="premium_plus",
            display_name="ToKa Premium Plus",
            description="The advanced premium plan.",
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


@click.command("add-admin")
@click.argument("username")
@click.argument("password")
def add_admin(username, password):
    create_account(email=username, password=password, roles=["admin"])
    db.session.commit()
