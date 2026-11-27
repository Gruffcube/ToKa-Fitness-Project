import io
import mimetypes

from flask import abort, request, send_file

from toka_fitness.blueprints.api import api_bp
from toka_fitness.services.db_filesystem import load_file


@api_bp.route("/file")
def get_db_file():
    try:
        file_id = str(request.args.get("id")).strip()
    except KeyError, ValueError:
        abort(400)

    try:
        file_data = load_file(file_id)
    except FileNotFoundError:
        abort(404)

    file_stream = io.BytesIO(file_data["content"])

    if file_data["mimetype"] == "application/octet-stream" and file_data["filename"]:
        file_data["mimetype"] = mimetypes.guess_type(file_data["filename"])[0]

    if not file_data["mimetype"]:
        file_data["mimetype"] = "application/octet-stream"

    return send_file(
        file_stream, mimetype=file_data["mimetype"], download_name=file_data["filename"]
    )
