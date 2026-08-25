from flask import Flask, jsonify
from flask_cors import CORS

from routes.registration_routes import (
    registration_bp
)
from routes.attendance_routes import attendance_bp


# =========================================================
# CREATE FLASK APP
# =========================================================

app = Flask(__name__)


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