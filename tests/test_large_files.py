from sqlalchemy import desc

from toka_fitness.services.db_filesystem import (
    create_file,
    delete_file,
    update_file,
    load_file,
)
from toka_fitness.app import create_app
from secrets import token_hex
import random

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

    input("Press ENTER to continue...")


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
    input("Press ENTER to continue...")


def test_delete_file():
    with app.app_context():
        for file_id in created_files:
            delete_file(file_id)
            print(f"Deleted file: {file_id}")
