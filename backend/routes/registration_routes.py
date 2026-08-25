import base64

from flask import Blueprint, request, jsonify

from registration.register_student import register_student, save_registration_images
from registration.students_database import get_all_students, remove_student


# =========================================================
# BLUEPRINT
# =========================================================

registration_bp = Blueprint(
    "registration",
    __name__,
    url_prefix="/api/registration"
)


@registration_bp.post("/detect-face")
def detect_face():
    data = request.get_json(silent=True) or {}
    image_data = data.get("image", "")
    if not image_data:
        return jsonify({"success": False, "message": "No image received."}), 400
    try:
        import cv2
        import numpy as np
        image_bytes = base64.b64decode(image_data.split(",", 1)[-1], validate=True)
        image = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_GRAYSCALE)
        if image is None:
            return jsonify({"success": False, "message": "Invalid image."}), 400
        detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = detector.detectMultiScale(cv2.equalizeHist(image), 1.1, 4, minSize=(60, 60))
        if len(faces) == 0:
            return jsonify({"success": True, "detected": False})
        x, y, width, height = max(faces, key=lambda face: face[2] * face[3])
        return jsonify({"success": True, "detected": True, "box": {"x": int(x), "y": int(y), "width": int(width), "height": int(height)}})
    except (ValueError, TypeError, base64.binascii.Error) as error:
        return jsonify({"success": False, "message": str(error)}), 400


@registration_bp.get("/students")
def students():
    return jsonify({"success": True, "students": get_all_students()})


@registration_bp.delete("/students/<student_id>")
def delete_student(student_id):
    success, message = remove_student(student_id)
    return jsonify({"success": success, "message": message}), 200 if success else 404


# =========================================================
# REGISTER STUDENT
# =========================================================

@registration_bp.route(
    "/register",
    methods=["POST"]
)
def register():

    try:

        data = request.get_json()


        if not data:

            return jsonify({
                "success": False,
                "message": "No data received."
            }), 400


        # -------------------------------------------------
        # GET STUDENT DETAILS
        # -------------------------------------------------

        student_id = str(
            data.get("student_id", "")
        ).strip()

        name = str(
            data.get("name", "")
        ).strip()

        roll_number = str(
            data.get("roll_number", "")
        ).strip()

        department = str(
            data.get("department", "")
        ).strip()

        section = str(
            data.get("section", "")
        ).strip()


        # -------------------------------------------------
        # VALIDATION
        # -------------------------------------------------

        if not all([
            student_id,
            name,
            roll_number,
            department,
            section
        ]):

            return jsonify({
                "success": False,
                "message": "All fields are required."
            }), 400


        # -------------------------------------------------
        # START REGISTRATION
        # -------------------------------------------------

        if data.get("images") is not None:
            result = save_registration_images(
                student_id, name, roll_number, department, section, data["images"]
            )
        else:
            result = register_student(
                student_id, name, roll_number, department, section,
                capture_images=bool(data.get("capture_images", False))
            )


        # -------------------------------------------------
        # RESPONSE
        # -------------------------------------------------

        if result["success"]:

            return jsonify(result), 200


        return jsonify(result), 400


    except Exception as error:

        print(
            "Registration error:",
            error
        )

        return jsonify({
            "success": False,
            "message": str(error)
        }), 500