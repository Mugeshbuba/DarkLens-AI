
from pathlib import Path

import pytesseract
from PIL import Image, ImageOps


def extract_text_from_image(image_path: str):
    """
    Extract text from an uploaded screenshot using Tesseract OCR.
    """

    try:
        image_path = Path(image_path)

        if not image_path.exists():
            return {
                "status": "error",
                "message": "Screenshot file not found."
            }

        with Image.open(image_path) as image:

            # Convert image into RGB format
            image = ImageOps.exif_transpose(image)
            image = image.convert("RGB")

            # Extract text from the screenshot
            extracted_text = pytesseract.image_to_string(
                image,
                lang="eng"
            )

        return {
            "status": "success",
            "extracted_text": extracted_text.strip(),
            "message": "Text extracted successfully."
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
