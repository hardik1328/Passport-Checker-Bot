from ocr_processor import OCRProcessor, safe_mysql_date
from database_manager import DatabaseManager


NATIONALITY_MAP = {
    "IND": "INDIAN",
    "USA": "USA",
    "CAN": "CANADA",
    "GBR": "UK"
}


class PassportVerifier:
    def __init__(self):
        self.ocr = OCRProcessor()
        self.db = DatabaseManager()

    def verify(self, image_file):
        details = self.ocr.extract_passport_details(image_file)
        print("DEBUG OCR DETAILS:", details)

        if not details:
            return "Sorry, you are not our customer"

        for field in ["passport_number", "full_name", "nationality", "dob"]:
            if not details.get(field):
                return "Sorry, you are not our customer"

        # 🔥 FIX: normalize nationality
        details["nationality"] = NATIONALITY_MAP.get(
            details["nationality"], details["nationality"]
        )

        dob = safe_mysql_date(details["dob"])
        if dob is None:
            return "Sorry, you are not our customer"

        is_match = self.db.verify_passport(
            details["passport_number"],
            details["full_name"],
            details["nationality"],
            dob
        )

        return (
            "YES, you are our customer and we can process your loan."
            if is_match
            else "Sorry, you are not our customer"
        )

    def verify_by_number(self, passport_number):
        return self.db.verify_by_number(passport_number)
