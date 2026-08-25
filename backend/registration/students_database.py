import csv
import os
import shutil

from config import ATTENDANCE_DATABASE, DATASET_DIR, STUDENTS_DATABASE


# =========================================================
# DATABASE HEADERS
# =========================================================

DATABASE_HEADERS = [
    "student_id",
    "name",
    "roll_number",
    "department",
    "section",
    "image_folder"
]


# =========================================================
# CREATE DATABASE
# =========================================================

def create_database():

    database_directory = os.path.dirname(
        STUDENTS_DATABASE
    )

    os.makedirs(
        database_directory,
        exist_ok=True
    )

    if not os.path.exists(
        STUDENTS_DATABASE
    ):

        with open(
            STUDENTS_DATABASE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(
                DATABASE_HEADERS
            )


# =========================================================
# CHECK STUDENT ID
# =========================================================

def student_exists(student_id):

    create_database()

    with open(
        STUDENTS_DATABASE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["student_id"].strip() == str(student_id).strip():

                return True

    return False


# =========================================================
# ADD STUDENT
# =========================================================

def add_student(
    student_id,
    name,
    roll_number,
    department,
    section,
    image_folder
):

    create_database()

    # -----------------------------------------------------
    # DUPLICATE CHECK
    # -----------------------------------------------------

    if student_exists(student_id):

        return False, "Student ID already exists."


    # -----------------------------------------------------
    # SAVE STUDENT
    # -----------------------------------------------------

    with open(
        STUDENTS_DATABASE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            student_id,
            name,
            roll_number,
            department,
            section,
            image_folder
        ])


    return True, "Student added successfully."


# =========================================================
# GET ALL STUDENTS
# =========================================================

def get_all_students():

    create_database()

    students = []

    with open(
        STUDENTS_DATABASE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            students.append(row)

    return students


def remove_student(student_id):
    """Remove a student record, face dataset, and attendance entries."""
    create_database()
    student_id = str(student_id).strip()
    retained_students = []
    removed_student = None

    with open(STUDENTS_DATABASE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["student_id"].strip() == student_id:
                removed_student = row
            else:
                retained_students.append(row)

    if removed_student is None:
        return False, "Student not found."

    with open(STUDENTS_DATABASE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=DATABASE_HEADERS)
        writer.writeheader()
        writer.writerows(retained_students)

    image_folder = os.path.realpath(removed_student.get("image_folder", ""))
    dataset_root = os.path.realpath(DATASET_DIR)
    if image_folder.startswith(dataset_root + os.sep) and os.path.isdir(image_folder):
        shutil.rmtree(image_folder)

    if os.path.exists(ATTENDANCE_DATABASE):
        with open(ATTENDANCE_DATABASE, "r", newline="", encoding="utf-8") as file:
            attendance_rows = [
                row for row in csv.DictReader(file)
                if row.get("student_id", "").strip() != student_id
            ]
        with open(ATTENDANCE_DATABASE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["student_id", "name", "roll_number", "date", "time", "status"])
            writer.writerows(
                [[row.get(key, "") for key in ["student_id", "name", "roll_number", "date", "time", "status"]] for row in attendance_rows]
            )

    return True, "Student and all face photos removed successfully."