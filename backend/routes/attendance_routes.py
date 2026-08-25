from datetime import date

from flask import Blueprint, jsonify, request

from attendance.attendance_report import attendance_summary, get_attendance_records
from attendance.mark_attendance import mark_attendance
from registration.students_database import get_all_students


attendance_bp = Blueprint("attendance", __name__, url_prefix="/api/attendance")


@attendance_bp.get("/students")
def students():
	return jsonify({"success": True, "students": get_all_students()})


@attendance_bp.post("/mark")
def mark():
	data = request.get_json(silent=True) or {}
	student_id = str(data.get("student_id", "")).strip()
	student = next((item for item in get_all_students() if item["student_id"] == student_id), None)
	if not student:
		return jsonify({"success": False, "message": "Student not found."}), 404
	success, message = mark_attendance(student)
	return jsonify({"success": success, "message": message}), 200 if success else 409


@attendance_bp.get("/report")
def report():
	record_date = request.args.get("date", date.today().isoformat())
	summary = attendance_summary(record_date)
	return jsonify({"success": True, "date": record_date, **summary})
