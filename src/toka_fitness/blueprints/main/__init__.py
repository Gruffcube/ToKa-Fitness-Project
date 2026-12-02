from flask import Blueprint

main_bp = Blueprint("main", __name__)

from .middleware import inject_global_data as inject_global_data
from .routes import *
