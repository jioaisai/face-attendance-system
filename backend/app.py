import os

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

from routes.registration_routes import (
    registration_bp
)
from routes.attendance_routes import attendance_bp


# =========================================================
# CREATE FLASK APP
# =========================================================

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "dist")
app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")


# =========================================================
# ENABLE CORS
# =========================================================

CORS(app)


# =========================================================
# REGISTER ROUTES
# =========================================================

app.register_blueprint(
    registration_bp
)
app.register_blueprint(attendance_bp)


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_path):
        return send_from_directory(FRONTEND_DIR, "index.html")
    return jsonify({
        "success": True,
        "message": "Smart Attendance System Backend is running."
    })


# =========================================================
# HEALTH CHECK
# =========================================================

@app.route("/api/health")
def health():

    return jsonify({
        "success": True,
        "message": "Backend is connected."
    })


@app.route("/<path:path>")
def frontend_route(path):
    file_path = os.path.join(FRONTEND_DIR, path)
    if os.path.isfile(file_path):
        return send_from_directory(FRONTEND_DIR, path)
    return send_from_directory(FRONTEND_DIR, "index.html")


# =========================================================
# START SERVER
# =========================================================

if __name__ == "__main__":

    print("\n======================================")
    print("   SMART ATTENDANCE SYSTEM")
    print("======================================")

    print(
        "Backend running at:"
    )

    print(
        "http://127.0.0.1:5000"
    )

    print(
        "======================================\n"
    )


    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )