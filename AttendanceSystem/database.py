"""
=========================================
Database Module
Face Recognition Attendance System
=========================================
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime
import config


class Database:

    def __init__(self):

        self.connection = None
        self.cursor = None

        self.connect()


    # ------------------------------------
    # Connect MySQL
    # ------------------------------------
    def connect(self):

        try:

            self.connection = mysql.connector.connect(

                host=config.DB_HOST,
                port=config.DB_PORT,
                user=config.DB_USER,
                password=config.DB_PASSWORD,
                database=config.DB_NAME

            )

            self.cursor = self.connection.cursor(dictionary=True)

            print("✅ Connected to MySQL")

        except Error as e:

            print("❌ Database Error")
            print(e)


    # ------------------------------------
    # Find Student by Image Name
    # ------------------------------------
    def get_student(self, image_name):

        sql = """
        SELECT *
        FROM students
        WHERE image_name=%s
        """

        self.cursor.execute(sql, (image_name,))

        return self.cursor.fetchone()


    # ------------------------------------
    # Check Attendance Today
    # ------------------------------------
    def attendance_exists(self, student_id):

        today = datetime.now().date()

        sql = """
        SELECT *
        FROM attendance
        WHERE student_id=%s
        AND attendance_date=%s
        """

        self.cursor.execute(sql, (student_id, today))

        result = self.cursor.fetchone()

        return result is not None


    # ------------------------------------
    # Save Attendance
    # ------------------------------------
    def save_attendance(self, student_id):

        if config.ALLOW_ONE_ATTENDANCE_PER_DAY:

            if self.attendance_exists(student_id):

                print("Attendance already recorded.")

                return False

        now = datetime.now()

        sql = """
        INSERT INTO attendance
        (
            student_id,
            attendance_date,
            attendance_time,
            status
        )

        VALUES
        (
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (

            student_id,

            now.date(),

            now.time().strftime("%H:%M:%S"),

            "Present"

        )

        self.cursor.execute(sql, values)

        self.connection.commit()

        print("Attendance Saved")

        return True


    # ------------------------------------
    # Save Unknown Face
    # ------------------------------------
    def save_unknown_face(self, filename):

        now = datetime.now()

        sql = """
        INSERT INTO unknown_faces
        (
            image_name,
            detected_date,
            detected_time
        )

        VALUES
        (
            %s,
            %s,
            %s
        )
        """

        values = (

            filename,

            now.date(),

            now.time().strftime("%H:%M:%S")

        )

        self.cursor.execute(sql, values)

        self.connection.commit()

        print("Unknown Face Saved")


    # ------------------------------------
    # Get All Students
    # ------------------------------------
    def get_all_students(self):

        sql = """
        SELECT *
        FROM students
        """

        self.cursor.execute(sql)

        return self.cursor.fetchall()


    # ------------------------------------
    # Count Students
    # ------------------------------------
    def total_students(self):

        sql = """
        SELECT COUNT(*) AS total
        FROM students
        """

        self.cursor.execute(sql)

        result = self.cursor.fetchone()

        return result["total"]


    # ------------------------------------
    # Count Attendance Today
    # ------------------------------------
    def attendance_today(self):

        today = datetime.now().date()

        sql = """
        SELECT COUNT(*) AS total
        FROM attendance
        WHERE attendance_date=%s
        """

        self.cursor.execute(sql, (today,))

        result = self.cursor.fetchone()

        return result["total"]


    # ------------------------------------
    # Close Connection
    # ------------------------------------
    def close(self):

        if self.connection:

            self.cursor.close()

            self.connection.close()

            print("Database Closed")


# =====================================
# Testing
# =====================================

if __name__ == "__main__":

    db = Database()

    print(db.total_students())

    print(db.attendance_today())

    db.close()