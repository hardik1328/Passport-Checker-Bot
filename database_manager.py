import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


class DatabaseManager:
    def __init__(self):
        self.config = {
            "host": os.getenv("DB_HOST", "localhost"),
            "user": os.getenv("DB_USER", "root"),
            "password": os.getenv("DB_PASSWORD", "Hardik@123"),
            "database": os.getenv("DB_NAME", "passport"),
            "port": int(os.getenv("DB_PORT", 3306)),
        }

    def verify_passport(self, passport_number, full_name, nationality, dob):
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)

            query = """
                SELECT passport_no
                FROM passport_details
                WHERE passport_no = %s
                AND UPPER(TRIM(full_name)) = %s
                AND UPPER(TRIM(nationality)) = %s
                AND date_of_birth = %s
                LIMIT 1
            """

            cursor.execute(query, (
                passport_number.upper(),
                full_name.upper(),
                nationality.upper(),
                dob
            ))

            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return result is not None

        except Exception as e:
            print("Database Error:", e)
            return False

    def verify_by_number(self, passport_number):
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)

            cursor.execute(
                "SELECT passport_no FROM passport_details WHERE passport_no = %s",
                (passport_number.upper(),)
            )

            result = cursor.fetchone()
            cursor.close()
            conn.close()

            return (
                "YES, you are our customer and we can process your loan."
                if result else
                "Sorry, you are not our customer"
            )

        except Exception as e:
            print("Database Error:", e)
            return "Sorry, you are not our customer"
