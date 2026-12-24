"""
=========================================
Arduino Communication Module
Face Recognition Attendance System

Arduino:
Green LED -> Pin 13
Red LED   -> Pin 12

Python sends:

'1' = Known Face (Green LED)
'0' = Unknown Face (Red LED)
=========================================
"""

import serial
import time
import config


class ArduinoController:


    def __init__(self):

        self.arduino = None

        self.connect()



    # ------------------------------------
    # Connect Arduino
    # ------------------------------------
    def connect(self):

        try:

            self.arduino = serial.Serial(

                port=config.ARDUINO_PORT,

                baudrate=config.BAUD_RATE,

                timeout=1

            )


            time.sleep(2)


            print(
                "✅ Arduino Connected:",
                config.ARDUINO_PORT
            )


            return True


        except Exception as e:


            print(
                "❌ Arduino Connection Failed"
            )

            print(e)


            return False



    # ------------------------------------
    # Send Data
    # ------------------------------------
    def send_signal(self, signal):


        if self.arduino is None:


            print(
                "Arduino not connected"
            )

            return False



        try:


            self.arduino.write(

                signal.encode()

            )


            print(
                "Arduino Signal:",
                signal
            )


            return True



        except Exception as e:


            print(
                "Arduino Send Error:",
                e
            )


            return False



    # ------------------------------------
    # Known Face
    # ------------------------------------
    def face_recognized(self):


        self.send_signal("1")



    # ------------------------------------
    # Unknown Face
    # ------------------------------------
    def face_unknown(self):


        self.send_signal("0")



    # ------------------------------------
    # Close Arduino
    # ------------------------------------
    def close(self):


        if self.arduino:


            self.arduino.close()


            print(
                "Arduino Disconnected"
            )



# =====================================
# Test Arduino
# =====================================

if __name__ == "__main__":


    arduino = ArduinoController()


    while True:


        command = input(
            """
Enter:
1 = Green LED
0 = Red LED
q = Exit

Command:
"""
        )


        if command == "1":

            arduino.face_recognized()


        elif command == "0":

            arduino.face_unknown()


        elif command == "q":

            break



    arduino.close()