
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from starlette.concurrency import run_in_threadpool

from app.services.browser_service import inspect_website
from app.services.ocr_service import extract_text_from_image
from app.detectors.false_urgency import detect_false_urgency
from app.detectors.basket_sneaking import detect_basket_sneaking
from app.detectors.drip_pricing import detect_drip_pricing
from app.detectors.confirm_shaming import detect_confirm_shaming


app = FastAPI(
    title="DarkLens AI",
    description="A Hybrid Screenshot-Based and Journey-Aware Framework for Detecting Deceptive Design Patterns",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://darklens-ai.mugeshbabu77.workers.dev",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Project screenshot storage directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_TYPES = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/webp": ".webp"
}

MAX_FILE_SIZE = 10 * 1024 * 1024


class AuditRequest(BaseModel):
    website_url: HttpUrl


@app.get("/")
def home():
    return {
        "message": "Welcome to DarkLens AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "DarkLens AI"
    }


@app.post("/audit")
async def start_audit(request: AuditRequest):

    website_url = str(request.website_url)

    try:
        result = await run_in_threadpool(
            inspect_website,
            website_url
        )

        if result["status"] == "error":
            raise HTTPException(
                status_code=400,
                detail=result
            )

        page_text = result.get("page_text", "")

        detector_results = {
            "false_urgency": detect_false_urgency(page_text),
            "basket_sneaking": detect_basket_sneaking(page_text),
            "drip_pricing": detect_drip_pricing(page_text),
            "confirm_shaming": detect_confirm_shaming(page_text),
        }

        result["dark_pattern_analysis"] = detector_results

        result["message"] = (
            "Website inspection and initial dark pattern analysis completed."
        )

        return result

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error) or type(error).__name__
        )


@app.post("/upload-screenshot")
async def upload_screenshot(
    file: UploadFile = File(...)
):

    if file.content_type not in ALLOWED_TYPES:        raise HTTPException(
            status_code=400,
            detail="Only PNG, JPG and WEBP images are allowed."
        )

    file_content = await file.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image size must not exceed 10 MB."
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )

    extension = ALLOWED_TYPES[file.content_type]

    # Generate a safe filename
    filename = f"{uuid4().hex}{extension}"

    file_path = SCREENSHOT_DIR / filename

    # Save screenshot
    file_path.write_bytes(file_content)

    # Extract text using OCR
    ocr_result = await run_in_threadpool(
        extract_text_from_image,
        str(file_path)
    )

    return {
        "status": "success",
        "filename": filename,
        "original_filename": file.filename,
        "file_size": len(file_content),
        "ocr_status": ocr_result["status"],
        "extracted_text": ocr_result.get("extracted_text", ""),
        "ocr_message": ocr_result["message"],
        "message": "Screenshot uploaded and processed successfully!"
    }


