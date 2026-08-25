import base64
import os
from datetime import date

from flask import Blueprint, jsonify, request

from attendance.attendance_report import attendance_summary, get_attendance_records
from attendance.mark_attendance import mark_attendance
from registration.students_database import get_all_students
from config import DATASET_DIR
from face_recognition.recognize_face import recognize_face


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


@attendance_bp.post("/scan")
def scan():
	data = request.get_json(silent=True) or {}
	image_data = data.get("image", "")
	if not image_data:
		return jsonify({"success": False, "message": "No scan image received."}), 400
	try:
		import cv2
		import numpy as np
		image_bytes = base64.b64decode(image_data.split(",", 1)[-1], validate=True)
		image = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_GRAYSCALE)
		if image is None:
			return jsonify({"success": False, "message": "The scan image is invalid."}), 400
		image = cv2.equalizeHist(image)
		face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
		faces = face_cascade.detectMultiScale(image, 1.1, 4, minSize=(60, 60))
		if len(faces) == 0:
			return jsonify({"success": False, "message": "No face detected."}), 422
		if not hasattr(cv2, "face"):
			return jsonify({"success": False, "message": "OpenCV face recognition support is unavailable."}), 500
		students = get_all_students()
		training_images, labels = [], []
		for label, student in enumerate(students):
			folder = student.get("image_folder", "")
			if not folder or not os.path.isdir(folder):
				continue
			for filename in os.listdir(folder):
				training_image = cv2.imread(os.path.join(folder, filename), cv2.IMREAD_GRAYSCALE)
				if training_image is not None:
					training_images.append(cv2.resize(training_image, (200, 200)))
					labels.append(label)
		if not training_images:
			return jsonify({"success": False, "message": "No registered face photos found."}), 422
		model = cv2.face.LBPHFaceRecognizer_create()
		model.train(training_images, np.array(labels))
		x, y, width, height = max(faces, key=lambda face: face[2] * face[3])
		face_box = {"x": int(x), "y": int(y), "width": int(width), "height": int(height)}
		face_image = cv2.resize(image[y:y + height, x:x + width], (200, 200))
		label, confidence = model.predict(face_image)
		match_percent = max(0, min(100, round(100 - confidence)))
		if confidence > 85 or label >= len(students):
			return jsonify({"success": False, "matched": False, "match_percent": match_percent, "message": "Face not recognized.", "box": face_box}), 422
		student = students[label]
		success, message = mark_attendance(student)
		return jsonify({"success": success, "matched": True, "match_percent": match_percent, "message": message, "student": student, "box": face_box}), 200 if success else 409
	except (ValueError, TypeError, base64.binascii.Error) as error:
		return jsonify({"success": False, "message": str(error)}), 400


@attendance_bp.get("/report")
def report():
	record_date = request.args.get("date", date.today().isoformat())
	summary = attendance_summary(record_date)
	return jsonify({"success": True, "date": record_date, **summary})
