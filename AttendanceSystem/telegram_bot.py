"""
=========================================
Telegram Bot Module
Face Recognition Attendance System
=========================================
"""

import requests
import config
from datetime import datetime


class TelegramBot:


    def __init__(self):

        self.token = config.BOT_TOKEN
        self.chat_id = config.CHAT_ID

        self.url = (
            f"https://api.telegram.org/"
            f"bot{self.token}"
        )



    # ------------------------------------
    # Send Text Message
    # ------------------------------------
    def send_message(self, message):

        try:

            api_url = self.url + "/sendMessage"


            data = {

                "chat_id": self.chat_id,

                "text": message,

                "parse_mode": "HTML"

            }


            response = requests.post(
                api_url,
                data=data
            )


            if response.status_code == 200:

                print("Telegram message sent")

                return True

            else:

                print(
                    "Telegram Error:",
                    response.text
                )

                return False


        except Exception as e:

            print(
                "Telegram Connection Error:",
                e
            )

            return False



    # ------------------------------------
    # Send Attendance Message
    # ------------------------------------
    def send_attendance(
            self,
            name,
            student_id
    ):


        now = datetime.now()


        message = f"""
<b>✅ Attendance Recorded</b>


👤 Name:
{name}


🆔 Student ID:
{student_id}


📅 Date:
{now.strftime("%d-%m-%Y")}


⏰ Time:
{now.strftime("%H:%M:%S")}


Status:
Present
"""


        return self.send_message(message)



    # ------------------------------------
    # Send Unknown Face Alert
    # ------------------------------------
    def send_unknown_alert(self):


        now = datetime.now()


        message = f"""
<b>⚠ Unknown Person Detected</b>


📅 Date:
{now.strftime("%d-%m-%Y")}


⏰ Time:
{now.strftime("%H:%M:%S")}


Status:
Access Denied
"""


        return self.send_message(message)



    # ------------------------------------
    # Send Image
    # ------------------------------------
    def send_photo(self, image_path, caption=""):


        try:


            api_url = self.url + "/sendPhoto"


            with open(
                image_path,
                "rb"
            ) as photo:


                files = {

                    "photo": photo

                }


                data = {

                    "chat_id":
                    self.chat_id,

                    "caption":
                    caption

                }


                response = requests.post(

                    api_url,

                    files=files,

                    data=data

                )


            if response.status_code == 200:

                print(
                    "Telegram photo sent"
                )

                return True

            else:

                print(
                    response.text
                )

                return False


        except Exception as e:

            print(
                "Photo Error:",
                e
            )

            return False



# =====================================
# Test Telegram Bot
# =====================================

if __name__ == "__main__":


    bot = TelegramBot()


    bot.send_message(
        "🤖 Face Recognition System Started"
    )