import easyocr
import numpy as np
import cv2
from datetime import datetime


class OCRProcessor:
    def __init__(self):
        print("DEBUG: Initializing EasyOCR Reader (Local Mode)...")
        self.reader = easyocr.Reader(["en"], gpu=False)

    def extract_passport_details(self, image_file):
        image_file.seek(0)
        file_bytes = np.asarray(bytearray(image_file.read()), dtype=np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        print("DEBUG: Running local EasyOCR...")
        lines = self.reader.readtext(img, detail=0)
        print(f"DEBUG: Local OCR found {len(lines)} lines of text.")

        return self._parse_mrz(lines)

    def _parse_mrz(self, lines):
        mrz = [l.replace(" ", "").upper() for l in lines if "<<" in l]
        if len(mrz) < 2:
            return None

        line1, line2 = mrz[0], mrz[1]

        passport_number = line2[0:9].replace("<", "")
        nationality = line2[10:13]
        dob_raw = line2[13:19]

        if not dob_raw.isdigit():
            return None

        surname = line1.split("<<")[0][5:].replace("<", " ").strip()
        given = line1.split("<<")[1].replace("<", " ").strip()

        return {
            "passport_number": passport_number,
            "full_name": f"{given} {surname}",
            "nationality": nationality,
            "dob": self._normalize_dob(dob_raw)
        }

    def _normalize_dob(self, dob):
        yy, mm, dd = dob[:2], dob[2:4], dob[4:]
        year = "19" + yy if int(yy) > 30 else "20" + yy
        return f"{year}-{mm}-{dd}"


def safe_mysql_date(dob):
    try:
        return datetime.strptime(dob, "%Y-%m-%d").date()
    except:
        return None
