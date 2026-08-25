import csv
import os
from datetime import date

from config import ATTENDANCE_DATABASE


ATTENDANCE_HEADERS = [
	"student_id",
	"name",
	"roll_number",
	"date",
	"time",
	"status"
]


def create_attendance_database():
	os.makedirs(os.path.dirname(ATTENDANCE_DATABASE), exist_ok=True)
	if not os.path.exists(ATTENDANCE_DATABASE):
		with open(ATTENDANCE_DATABASE, "w", newline="", encoding="utf-8") as file:
			csv.writer(file).writerow(ATTENDANCE_HEADERS)


def get_attendance_records(record_date=None):
	create_attendance_database()
	with open(ATTENDANCE_DATABASE, "r", newline="", encoding="utf-8") as file:
		records = list(csv.DictReader(file))
	if record_date:
		records = [record for record in records if record["date"] == record_date]
	return list(reversed(records))


def attendance_summary(record_date=None):
	records = get_attendance_records(record_date or date.today().isoformat())
	present = sum(record["status"] == "Present" for record in records)
	return {"present": present, "total": len(records), "records": records}
