import os
import uuid

from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename

upload_bp = Blueprint("upload", __name__)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "mp4"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@upload_bp.route("/upload", methods=["POST"])
def upload():
    try:
        # Debug (optional)
        print("Files received:", request.files)

        # Check if file exists in request
        if "file" not in request.files:
            return jsonify({
                "success": False,
                "message": "No file uploaded"
            }), 400

        file = request.files["file"]

        # Check if a file was selected
        if file.filename == "":
            return jsonify({
                "success": False,
                "message": "No file selected"
            }), 400

        # Validate file extension
        if not allowed_file(file.filename):
            return jsonify({
                "success": False,
                "message": "Only PNG, JPG, JPEG and MP4 files are allowed"
            }), 400

        # Create uploads folder if it doesn't exist
        upload_folder = current_app.config["UPLOAD_FOLDER"]
        os.makedirs(upload_folder, exist_ok=True)

        # Create unique filename
        extension = file.filename.rsplit(".", 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{extension}"

        filepath = os.path.join(upload_folder, secure_filename(unique_filename))

        # Save file
        file.save(filepath)

        return jsonify({
            "success": True,
            "filename": unique_filename,
            "filepath": filepath,
            "message": "Upload successful"
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500