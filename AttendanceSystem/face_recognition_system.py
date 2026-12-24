"""
=================================================
Face Recognition Attendance System - Main File

Features:
- Real-time face recognition
- Arduino LED control
- MySQL attendance storage
- Telegram notification
- Unknown face capture

=================================================
"""


import cv2
import face_recognition
import pickle
import os
import numpy as np
from datetime import datetime


import config

from database import Database

from telegram_bot import TelegramBot

from arduino import ArduinoController




# ==========================================
# Load Encodings
# ==========================================

def load_encodings():


    try:

        with open(
            config.ENCODING_FILE,
            "rb"
        ) as file:


            data = pickle.load(file)



        print(
            "✅ Encodings Loaded"
        )


        return (

            data["encodings"],

            data["names"]

        )


    except Exception as e:


        print(
            "Encoding Error:",
            e
        )


        exit()





# ==========================================
# Save Unknown Face
# ==========================================

def save_unknown(frame):


    if not config.SAVE_UNKNOWN_FACE:

        return None



    if not os.path.exists(
        config.UNKNOWN_FOLDER
    ):

        os.makedirs(
            config.UNKNOWN_FOLDER
        )



    filename = (

        "unknown_"

        +

        datetime.now()
        .strftime("%Y%m%d_%H%M%S")

        +

        ".jpg"

    )



    path = os.path.join(

        config.UNKNOWN_FOLDER,

        filename

    )



    cv2.imwrite(

        path,

        frame

    )


    return path





# ==========================================
# Main System
# ==========================================

def start_system():


    print(
        "Starting Attendance System..."
    )


    # Load faces

    known_encodings, known_names = (
        load_encodings()
    )



    # Database

    db = Database()



    # Telegram

    telegram = TelegramBot()



    # Arduino

    arduino = ArduinoController()



    # Camera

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
        "Camera Started"
    )



    last_person = ""



    while True:



        success, frame = camera.read()



        if not success:

            break
        # Fix mirrored camera
        frame = cv2.flip(frame, 1)


        # Resize for speed

        small_frame = cv2.resize(

            frame,

            (0,0),

            fx=config.FRAME_SCALE,

            fy=config.FRAME_SCALE

        )



        rgb_small = cv2.cvtColor(

            small_frame,

            cv2.COLOR_BGR2RGB

        )



        # Find faces

        locations = (
            face_recognition
            .face_locations(rgb_small)
        )



        encodings = (
            face_recognition
            .face_encodings(
                rgb_small,
                locations
            )
        )



        for encoding, location in zip(

            encodings,

            locations

        ):



            matches = (
                face_recognition
                .compare_faces(

                    known_encodings,

                    encoding,

                    tolerance=config.TOLERANCE

                )
            )



            face_distance = (
                face_recognition
                .face_distance(

                    known_encodings,

                    encoding

                )
            )



            name = "Unknown"



            if len(face_distance) > 0:


                best_match = np.argmin(
                    face_distance
                )



                if matches[best_match]:


                    name = known_names[
                        best_match
                    ]



            # ===========================
            # Known Face
            # ===========================

            if name != "Unknown":



                arduino.face_recognized()



                student = db.get_student(

                    name + ".jpg"

                )



                if student:



                    saved = (
                        db.save_attendance(
                            student["student_id"]
                        )
                    )



                    if saved:


                        telegram.send_attendance(

                            student["full_name"],

                            student["student_code"]

                        )



            # ===========================
            # Unknown Face
            # ===========================

            else:



                arduino.face_unknown()



                unknown_image = (
                    save_unknown(frame)
                )



                if unknown_image:


                    db.save_unknown_face(

                        os.path.basename(
                            unknown_image
                        )

                    )



                    telegram.send_unknown_alert()



                    telegram.send_photo(

                        unknown_image,

                        "Unknown Face Detected"

                    )



            # Draw Box


            top, right, bottom, left = location



            top *= 4
            right *= 4
            bottom *= 4
            left *= 4



            color = (

                config.GREEN

                if name != "Unknown"

                else

                config.RED

            )



            cv2.rectangle(

                frame,

                (left,top),

                (right,bottom),

                color,

                2

            )



            cv2.putText(

                frame,

                name,

                (left,top-10),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.9,

                color,

                2

            )




        cv2.imshow(

            config.WINDOW_NAME,

            frame

        )



        key = cv2.waitKey(1)



        if key == ord("q"):

            break



    camera.release()


    cv2.destroyAllWindows()



    arduino.close()


    db.close()



    print(
        "System Closed"
    )






# ==========================================
# Run Program
# ==========================================

if __name__ == "__main__":

    start_system()