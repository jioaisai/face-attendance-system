import csv
import os
from datetime import datetime

from config import ATTENDANCE_DATABASE
from attendance.attendance_report import create_attendance_database, get_attendance_records


def mark_attendance(student):
	create_attendance_database()
	today = datetime.now().date().isoformat()
	if any(record["student_id"] == student["student_id"] for record in get_attendance_records(today)):
		return False, "Attendance is already marked for this student today."

	with open(ATTENDANCE_DATABASE, "a", newline="", encoding="utf-8") as file:
		csv.writer(file).writerow([
			student["student_id"],
			student["name"],
			student.get("roll_number", ""),
			today,
			datetime.now().strftime("%H:%M:%S"),
			"Present"
		])
	return True, "Attendance marked successfully."
