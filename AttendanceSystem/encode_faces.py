"""
=========================================
Face Encoding Module

Face Recognition Attendance System

Purpose:
- Read registered face images
- Generate face encodings
- Save encodings.pkl
=========================================
"""


import os
import cv2
import pickle
import face_recognition
import config



# =====================================
# Load Images
# =====================================

def load_images():

    images = []

    names = []


    if not os.path.exists(config.IMAGE_FOLDER):

        os.makedirs(
            config.IMAGE_FOLDER
        )


        print(
            "Created images folder"
        )


        return images, names



    for filename in os.listdir(
        config.IMAGE_FOLDER
    ):


        if filename.lower().endswith(
            (".jpg",".jpeg",".png")
        ):


            path = os.path.join(
                config.IMAGE_FOLDER,
                filename
            )


            img = cv2.imread(
                path
            )


            if img is not None:


                images.append(
                    img
                )


                # remove extension

                name = os.path.splitext(
                    filename
                )[0]


                names.append(
                    name
                )


                print(
                    "Loaded:",
                    filename
                )


    return images, names





# =====================================
# Create Encodings
# =====================================

def create_encodings(images):


    encode_list = []


    for index, img in enumerate(images):


        print(
            "Encoding:",
            index + 1
        )


        # Convert BGR to RGB

        rgb_img = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )


        # Find face location

        face_locations = (
            face_recognition
            .face_locations(rgb_img)
        )


        if len(face_locations) == 0:


            print(
                "No face found - skipped"
            )


            continue



        # Encode face

        encoding = (
            face_recognition
            .face_encodings(
                rgb_img,
                face_locations
            )[0]
        )


        encode_list.append(
            encoding
        )


    return encode_list





# =====================================
# Save Encoding File
# =====================================

def save_encodings(
        encodings,
        names
):


    data = {


        "encodings":
        encodings,


        "names":
        names

    }



    with open(
        config.ENCODING_FILE,
        "wb"
    ) as file:


        pickle.dump(
            data,
            file
        )



    print(
        "\n✅ Encoding saved:"
    )


    print(
        config.ENCODING_FILE
    )





# =====================================
# Main Program
# =====================================

def main():


    print(
        "Loading images..."
    )


    images, names = load_images()



    if len(images) == 0:


        print(
            "No images found"
        )


        return



    print(
        "\nCreating encodings..."
    )


    encodings = create_encodings(
        images
    )



    if len(encodings) == 0:


        print(
            "No faces encoded"
        )


        return



    # Remove names without encoding

    names = names[:len(encodings)]



    save_encodings(
        encodings,
        names
    )



    print(
        "\nDone!"
    )





if __name__ == "__main__":

    main()  