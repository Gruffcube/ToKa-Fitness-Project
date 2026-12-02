from flask import Blueprint

main_bp = Blueprint("main", __name__)

from .routes import *
from .middleware import inject_global_data