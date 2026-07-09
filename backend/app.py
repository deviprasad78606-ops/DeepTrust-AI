import os
from flask import Flask
from flask_cors import CORS

from routes.upload import upload_bp
from routes.result import result_bp
from routes.health import health_bp


app = Flask(__name__)

CORS(app)

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024  # 100 MB

# Create uploads folder if it doesn't exist
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Register Blueprints
app.register_blueprint(upload_bp)
app.register_blueprint(result_bp)
app.register_blueprint(health_bp)

@app.route("/")
def home():
    return {
        "success": True,
        "message": "DeepTrust AI Backend Running"
    }

if __name__ == "__main__":
    app.run(debug=True)