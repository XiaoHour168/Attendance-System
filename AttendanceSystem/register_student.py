"""
=========================================
Student Registration Module

Face Recognition Attendance System

Features:
- Capture face image
- Save image
- Insert student into database
=========================================
"""


import cv2
import os
import config
from database import Database



# =====================================
# Create Image Folder
# =====================================

def create_folder():


    if not os.path.exists(
        config.IMAGE_FOLDER
    ):

        os.makedirs(
            config.IMAGE_FOLDER
        )



# =====================================
# Capture Face Image
# =====================================

def capture_face(student_code):


    camera = cv2.VideoCapture(
        config.CAMERA_INDEX
    )


    camera.set(
        cv2.CAP_PROP_FRAME_WIDTH,
        config.FRAME_WIDTH
    )


    camera.set(
        cv2.CAP_PROP_FRAME_HEIGHT,
        config.FRAME_HEIGHT
    )



    print(
        "Press SPACE to capture image"
    )

    print(
        "Press ESC to cancel"
    )



    image_name = (
        student_code
        +
        ".jpg"
    )


    save_path = os.path.join(

        config.IMAGE_FOLDER,

        image_name

    )



    while True:


        success, frame = camera.read()


        if not success:

            break
        # Fix mirrored camera
        frame = cv2.flip(frame, 1)



        cv2.imshow(
            "Register Face",
            frame
        )



        key = cv2.waitKey(1)



        # Capture

        if key == 32:


            cv2.imwrite(

                save_path,

                frame

            )


            print(
                "Image saved:",
                save_path
            )


            break



        # Cancel

        elif key == 27:


            save_path = None

            break



    camera.release()

    cv2.destroyAllWindows()



    return save_path





# =====================================
# Insert Student
# =====================================

def insert_student(
        code,
        name,
        department,
        email,
        image
):


    try:


        db = Database()


        sql = """

        INSERT INTO students

        (
            student_code,
            full_name,
            department,
            email,
            image_name
        )


        VALUES

        (
            %s,
            %s,
            %s,
            %s,
            %s
        )

        """



        values = (

            code,

            name,

            department,

            email,

            os.path.basename(image)

        )



        db.cursor.execute(

            sql,

            values

        )


        db.connection.commit()



        print(
            "✅ Student Registered"
        )



        db.close()



    except Exception as e:


        print(
            "Database Error:",
            e
        )





# =====================================
# Main Registration
# =====================================

def main():


    create_folder()



    print(
        "\n====== Student Registration ======"
    )



    code = input(
        "Student Code: "
    )


    name = input(
        "Full Name: "
    )


    department = input(
        "Department: "
    )


    email = input(
        "Email: "
    )



    print(
        "\nStarting Camera..."
    )



    image = capture_face(
        code
    )



    if image is None:


        print(
            "Registration cancelled"
        )


        return



    insert_student(

        code,

        name,

        department,

        email,

        image

    )



    print(
        "\nNow run:"
    )


    print(
        "python encode_faces.py"
    )


    print(
        "to update face encodings"
    )





if __name__ == "__main__":

    main()