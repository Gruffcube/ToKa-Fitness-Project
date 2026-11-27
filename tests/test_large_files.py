import random
from secrets import token_hex

import pytest

from toka_fitness.app import create_app
from toka_fitness.extensions import db
from toka_fitness.services.db_filesystem import (
    create_file,
    delete_file,
    load_file,
    update_file,
)

random.seed(token_hex(16))

app = create_app()

created_files = []

TEST_WORDS = ["hello", "world", "test", "large", "file"]


def test_create_file():
    with app.app_context():
        for _ in range(100):
            filename = "_".join(random.choices(TEST_WORDS, k=random.randint(1, 10)))
            content = "-".join(
                random.choices(TEST_WORDS, k=random.randint(1, 16))
            ).encode("utf-8")

            file_id = create_file(content, filename)
            created_files.append(file_id)
            print(f"Created file: {file_id}, File: {filename}")

        db.session.commit()

    input("Press ENTER to continue...")


def test_update_file():
    with app.app_context():
        for i, file_id in enumerate(created_files):
            if i % 2 == 0:
                filename_list = random.choices(TEST_WORDS, k=random.randint(1, 10)) + [
                    "UPDATED"
                ]
                content_list = random.choices(TEST_WORDS, k=random.randint(1, 16)) + [
                    "UPDATED"
                ]

                filename = "_".join(filename_list)
                content = "-".join(content_list).encode("utf-8")

                update_file(file_id, content=content, filename=filename)

        db.session.commit()


def test_load_file():
    with app.app_context():
        for i, file_id in enumerate(created_files):
            if i % 5 == 0:
                loaded_file = load_file(file_id)
                print(f"""Loaded file: {file_id}
    Filename: {loaded_file["filename"]}
    Size: {loaded_file["size"]}
    Content: {loaded_file["content"]}
""")
        db.session.commit()

    input("Press ENTER to continue...")


@pytest.mark.skip
def test_delete_file():
    with app.app_context():
        for file_id in created_files:
            delete_file(file_id)
            print(f"Deleted file: {file_id}")

        db.session.commit()
