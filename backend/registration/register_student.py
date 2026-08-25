import base64
import os
import time

from config import (
    DATASET_DIR,
    CAMERA_INDEX,
    TOTAL_IMAGES
)

from registration.students_database import (
    student_exists,
    add_student,
    get_all_students
)


# =========================================================
# FACE DETECTOR
# =========================================================

# =========================================================
# REGISTER STUDENT
# =========================================================

def register_student(
    student_id,
    name,
    roll_number,
    department,
    section,
    capture_images=False
):
    # -----------------------------------------------------
    # CHECK DUPLICATE STUDENT ID
    # -----------------------------------------------------

    if student_exists(student_id):

        return {
            "success": False,
            "message": "Student ID already exists."
        }


    # -----------------------------------------------------
    # CREATE SAFE FOLDER NAME
    # -----------------------------------------------------

    safe_name = "".join(
        character
        for character in name
        if character.isalnum() or character in (" ", "_", "-")
    )

    safe_name = safe_name.strip().replace(
        " ",
        "_"
    )


    student_folder_name = (
        f"{student_id}_{safe_name}"
    )


    student_folder = os.path.join(
        DATASET_DIR,
        student_folder_name
    )

    if not capture_images:
        database_success, database_message = add_student(
            student_id, name, roll_number, department, section, ""
        )
        return {
            "success": database_success,
            "message": database_message,
            "student_id": student_id,
            "name": name,
            "photos": 0
        }

    try:
        import cv2

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
    except (ImportError, AttributeError) as error:
        return {
            "success": False,
            "message": "OpenCV camera support is unavailable. Install the pinned backend requirements.",
            "error": str(error)
        }


    # -----------------------------------------------------
    # CREATE STUDENT DATASET FOLDER
    # -----------------------------------------------------

    os.makedirs(
        student_folder,
        exist_ok=True
    )


    # -----------------------------------------------------
    # OPEN CAMERA
    # -----------------------------------------------------

    camera = cv2.VideoCapture(
        CAMERA_INDEX
    )


    if not camera.isOpened():

        return {
            "success": False,
            "message": "Could not open camera."
        }


    # -----------------------------------------------------
    # CAMERA SETTINGS
    # -----------------------------------------------------

    image_count = 0

    last_capture_time = 0

    capture_interval = 1.0


    print("\n========================================")
    print("       STUDENT REGISTRATION")
    print("========================================")

    print(f"Student ID : {student_id}")
    print(f"Name       : {name}")
    print(f"Photos     : {TOTAL_IMAGES}")

    print("\nLook at the camera.")
    print("Move your face slightly during capture.")
    print("Press Q to cancel.\n")


    # =====================================================
    # CAMERA LOOP
    # =====================================================

    while True:

        success, frame = camera.read()


        if not success:

            camera.release()
            cv2.destroyAllWindows()

            return {
                "success": False,
                "message": "Could not read camera."
            }


        # -------------------------------------------------
        # FLIP CAMERA
        # -------------------------------------------------

        frame = cv2.flip(
            frame,
            1
        )


        # -------------------------------------------------
        # GRAYSCALE
        # -------------------------------------------------

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )


        # -------------------------------------------------
        # DETECT FACE
        # -------------------------------------------------

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5,
            minSize=(100, 100)
        )


        # -------------------------------------------------
        # PROCESS DETECTED FACES
        # -------------------------------------------------

        for (
            x,
            y,
            width,
            height
        ) in faces:

            # Draw face rectangle

            cv2.rectangle(
                frame,
                (x, y),
                (x + width, y + height),
                (0, 255, 0),
                2
            )


            current_time = time.time()


            # -------------------------------------------------
            # CAPTURE PHOTO
            # -------------------------------------------------

            if (
                current_time - last_capture_time
                >= capture_interval
            ):

                if image_count < TOTAL_IMAGES:

                    image_count += 1


                    face_image = gray[
                        y:y + height,
                        x:x + width
                    ]


                    image_path = os.path.join(
                        student_folder,
                        f"{image_count}.jpg"
                    )


                    cv2.imwrite(
                        image_path,
                        face_image
                    )


                    last_capture_time = current_time


            break


        # -------------------------------------------------
        # DISPLAY PROGRESS
        # -------------------------------------------------

        cv2.putText(
            frame,
            f"Photos: {image_count}/{TOTAL_IMAGES}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )


        cv2.putText(
            frame,
            "Look at camera and move slightly",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )


        cv2.putText(
            frame,
            "Press Q to cancel",
            (20, 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0, 0, 255),
            2
        )


        # -------------------------------------------------
        # SHOW CAMERA
        # -------------------------------------------------

        cv2.imshow(
            "AI Attendance - Student Registration",
            frame
        )


        # -------------------------------------------------
        # FINISHED
        # -------------------------------------------------

        if image_count >= TOTAL_IMAGES:

            break


        # -------------------------------------------------
        # CHECK KEYBOARD
        # -------------------------------------------------

        key = cv2.waitKey(1) & 0xFF


        if key == ord("q"):

            camera.release()
            cv2.destroyAllWindows()


            # Delete incomplete images

            if os.path.exists(student_folder):

                for filename in os.listdir(
                    student_folder
                ):

                    file_path = os.path.join(
                        student_folder,
                        filename
                    )

                    if os.path.isfile(file_path):

                        os.remove(file_path)


                os.rmdir(
                    student_folder
                )


            return {
                "success": False,
                "message": "Registration cancelled."
            }


    # =====================================================
    # CLOSE CAMERA
    # =====================================================

    camera.release()

    cv2.destroyAllWindows()


    # =====================================================
    # VERIFY 60 PHOTOS
    # =====================================================

    if image_count != TOTAL_IMAGES:

        return {
            "success": False,
            "message": "Registration failed. 60 photos were not captured."
        }


    # =====================================================
    # SAVE STUDENT TO DATABASE
    # =====================================================

    database_success, database_message = add_student(
        student_id,
        name,
        roll_number,
        department,
        section,
        student_folder
    )


    # -----------------------------------------------------
    # DATABASE FAILURE
    # -----------------------------------------------------

    if not database_success:

        return {
            "success": False,
            "message": database_message
        }


    # =====================================================
    # SUCCESS
    # =====================================================

    print("\n========================================")
    print("       REGISTRATION COMPLETE")
    print("========================================")

    print(f"Student ID : {student_id}")
    print(f"Name       : {name}")
    print(f"Photos     : {image_count}")
    print(f"Folder     : {student_folder}")


    return {
        "success": True,
        "message": "Student registered successfully.",
        "student_id": student_id,
        "name": name,
        "photos": image_count,
        "image_folder": student_folder
    }


def save_registration_images(student_id, name, roll_number, department, section, images):
    """Persist exactly 60 images captured by the browser camera."""
    if student_exists(student_id):
        return {"success": False, "message": "Student ID already exists."}
    if len(images) != TOTAL_IMAGES:
        return {"success": False, "message": f"Exactly {TOTAL_IMAGES} photos are required."}

    safe_name = "".join(character for character in name if character.isalnum() or character in (" ", "_", "-")).strip().replace(" ", "_")
    student_folder = os.path.join(DATASET_DIR, f"{student_id}_{safe_name}")
    os.makedirs(student_folder, exist_ok=True)
    try:
        import cv2
        import numpy as np
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        first_image = cv2.imdecode(
            np.frombuffer(
                base64.b64decode(images[0].split(",", 1)[-1], validate=True),
                np.uint8
            ),
            cv2.IMREAD_GRAYSCALE
        )
        if first_image is None:
            raise ValueError("The first photo is not a valid image.")
        first_faces = face_cascade.detectMultiScale(
            cv2.equalizeHist(first_image), 1.1, 4, minSize=(60, 60)
        )
        if len(first_faces) == 0:
            raise ValueError("No face detected. Keep your face centered in the camera.")
        x, y, width, height = max(first_faces, key=lambda face: face[2] * face[3])
        first_face = cv2.resize(first_image[y:y + height, x:x + width], (200, 200))

        if hasattr(cv2, "face"):
            training_images, labels = [], []
            students = get_all_students()
            for label, student in enumerate(students):
                folder = student.get("image_folder", "")
                if not folder or not os.path.isdir(folder):
                    continue
                for filename in os.listdir(folder):
                    stored_image = cv2.imread(os.path.join(folder, filename), cv2.IMREAD_GRAYSCALE)
                    if stored_image is not None:
                        training_images.append(cv2.resize(stored_image, (200, 200)))
                        labels.append(label)
            if training_images:
                model = cv2.face.LBPHFaceRecognizer_create()
                model.train(training_images, np.array(labels))
                matched_label, confidence = model.predict(first_face)
                if confidence <= 70:
                    matched_student = students[matched_label]
                    return {
                        "success": False,
                        "duplicate_face": True,
                        "message": f"This face is already registered to {matched_student['name']} (ID: {matched_student['student_id']})."
                    }
        for index, image_data in enumerate(images, start=1):
            image_bytes = base64.b64decode(image_data.split(",", 1)[-1], validate=True)
            image_path = os.path.join(student_folder, f"{index}.jpg")
            with open(image_path, "wb") as image_file:
                image_file.write(image_bytes)
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if image is None:
                raise ValueError(f"Photo {index} is not a valid image.")
            faces = face_cascade.detectMultiScale(
                cv2.equalizeHist(image), 1.1, 4, minSize=(60, 60)
            )
            if len(faces) == 0:
                raise ValueError(f"No face detected in photo {index}.")
            x, y, width, height = max(faces, key=lambda face: face[2] * face[3])
            face_image = cv2.resize(image[y:y + height, x:x + width], (200, 200))
            cv2.imwrite(image_path, face_image)
    except (ValueError, TypeError, base64.binascii.Error) as error:
        for filename in os.listdir(student_folder):
            os.remove(os.path.join(student_folder, filename))
        os.rmdir(student_folder)
        return {"success": False, "message": str(error)}

    database_success, database_message = add_student(
        student_id, name, roll_number, department, section, student_folder
    )
    return {
        "success": database_success,
        "message": database_message,
        "student_id": student_id,
        "name": name,
        "photos": TOTAL_IMAGES
    }