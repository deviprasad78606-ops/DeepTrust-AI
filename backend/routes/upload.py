import os

from flask import Blueprint
from flask import request
from flask import jsonify

upload_bp = Blueprint("upload", __name__)

UPLOAD_FOLDER = "uploads"

@upload_bp.route("/upload", methods=["POST"])
def upload():

    if "file" not in request.files:
        return jsonify({
            "success": False,
            "message": "No file uploaded"
        }),400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "success": False,
            "message":"No selected file"
        }),400

    filepath = os.path.join(UPLOAD_FOLDER,file.filename)

    file.save(filepath)

    return jsonify({
        "success":True,
        "filename":file.filename,
        "message":"File uploaded successfully"
    })