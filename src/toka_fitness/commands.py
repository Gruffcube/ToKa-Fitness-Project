import click
from flask import current_app

from .dummy_data.dummy_courses import (
    generate_dummy_course_data,
    get_base_dummy_thumbnails,
)
from .extensions import db
from .models import PaymentPlan, Role
from .services.accounts import create_account
from .services.courses import (
    add_course_segment,
    create_course,
)
from .services.channels import create_channel
from .services.db_filesystem import create_file


def register_commands(app):
    app.cli.add_command(seed_db)
    app.cli.add_command(add_admin)
    app.cli.add_command(seed_dummy_db)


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


@click.command("seed-dummy-db")
@click.argument("max-amount", default=None, type=int)
def seed_dummy_db(max_amount: int | None):
    dummy_course_data = generate_dummy_course_data()
    base_dummy_thumbnails = get_base_dummy_thumbnails()

    # Dummy channels
    create_channel(name="Support")
    create_channel(name="Social")

    # Dummy video
    with current_app.open_resource("static/videos/test_video.mp4", mode="rb") as f:
        video_bytes = f.read()

    dummy_video_id = create_file(
        content=video_bytes, mimetype="video/mp4", filename="test_video.mp4"
    )

    # Create courses
    for amount_created, course_data in enumerate(dummy_course_data):
        if max_amount is not None and max_amount < amount_created + 1:
            break

        base_thumbnail_id = base_dummy_thumbnails[course_data["base_thumbnail"]]

        # Create course
        thumbnail_id = base_thumbnail_id
        course_id = create_course(
            title=course_data["title"],
            thumbnail_id=thumbnail_id,
            description=course_data["description"],
            payment_plan_tier=0,
        )

        # Add segments
        for i, segment in enumerate(course_data["segments"]):
            segment_title = f"{course_data['title']} - Part {i + 1}"
            segment_thumbnail_id = base_thumbnail_id
            add_course_segment(
                course_id,
                title=segment_title,
                description=segment["description"],
                thumbnail_id=segment_thumbnail_id,
                video_id=dummy_video_id,
            )

        bar_length = 120
        if max_amount is None:
            bar_seg_done = int(
                ((amount_created + 1) / len(dummy_course_data)) * bar_length
            )
        else:
            bar_seg_done = int(((amount_created + 1) / max_amount) * bar_length)

        bar_seg_not_done = bar_length - bar_seg_done
        click.echo(
            f"\rCreating courses ({bar_seg_done * '#'}{bar_seg_not_done * '~'})",
            nl=False,
        )

    db.session.commit()
