from flask_migrate import Migrate
from flask_security import Security
from flask_sqlalchemy import SQLAlchemy

migrate = Migrate()
security = Security()
db = SQLAlchemy()
