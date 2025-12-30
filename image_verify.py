from verifier import PassportVerifier
from io import BytesIO


def verify_passport_from_image(image_path):
    verifier = PassportVerifier()

    # Read image as bytes (like Streamlit uploader)
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    image_file = BytesIO(image_bytes)
    image_file.name = image_path  # optional, but good practice

    result = verifier.verify(image_file)

    print("\n================ RESULT ================\n")
    print(result)
    print("\n=======================================\n")


if __name__ == "__main__":
    IMAGE_PATH = "passport_second.jpeg"
    verify_passport_from_image(IMAGE_PATH)
