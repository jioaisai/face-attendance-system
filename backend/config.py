import os

# =========================================================
# PROJECT ROOT
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


# =========================================================
# DATA DIRECTORIES
# =========================================================

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

DATASET_DIR = os.path.join(
    DATA_DIR,
    "dataset"
)

DATABASE_DIR = os.path.join(
    DATA_DIR,
    "database"
)


# =========================================================
# DATABASE FILE
# =========================================================

STUDENTS_DATABASE = os.path.join(
    DATABASE_DIR,
    "students.csv"
)

ATTENDANCE_DATABASE = os.path.join(
    DATABASE_DIR,
    "attendance.csv"
)


# =========================================================
# CAMERA SETTINGS
# =========================================================

CAMERA_INDEX = 0

TOTAL_IMAGES = 60


# =========================================================
# CREATE REQUIRED DIRECTORIES
# =========================================================

os.makedirs(
    DATASET_DIR,
    exist_ok=True
)

os.makedirs(
    DATABASE_DIR,
    exist_ok=True
)