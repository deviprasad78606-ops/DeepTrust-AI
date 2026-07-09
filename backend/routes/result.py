from flask import Blueprint, jsonify

result_bp = Blueprint("result", __name__)

@result_bp.route("/result/<filename>", methods=["GET"])
def get_result(filename):

    # Temporary dummy response
    return jsonify({
        "success": True,
        "filename": filename,
        "prediction": "Pending",
        "authenticity_score": 0,
        "risk_level": "Unknown",
        "message": "AI model not connected yet"
    })