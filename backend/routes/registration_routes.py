from flask import Blueprint, request, jsonify

from registration.register_student import register_student
from registration.students_database import get_all_students


# =========================================================
# BLUEPRINT
# =========================================================

registration_bp = Blueprint(
    "registration",
    __name__,
    url_prefix="/api/registration"
)


@registration_bp.get("/students")
def students():
    return jsonify({"success": True, "students": get_all_students()})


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

        result = register_student(
            student_id,
            name,
            roll_number,
            department,
            section,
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