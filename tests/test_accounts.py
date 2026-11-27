from secrets import token_hex

from toka_fitness.app import create_app
from toka_fitness.exceptions import AccountExistsError
from toka_fitness.extensions import db
from toka_fitness.services.accounts import create_account

app = create_app()


def test_accounts():
    account_1_name = f"test_account_{token_hex(4)}"
    account_2_name = f"test_account_{token_hex(4)}"
    account_3_name = f"test_account_{token_hex(4)}"

    with app.app_context():
        create_account(email=account_1_name, password="password123")
        create_account(email=account_2_name, password="password123")
        create_account(email=account_3_name, password="password123")

        try:
            create_account(email=account_3_name, password="password123")
        except AccountExistsError:
            print("Account exist check working.")

        db.session.commit()
