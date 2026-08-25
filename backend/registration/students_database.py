import csv
import os

from config import STUDENTS_DATABASE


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