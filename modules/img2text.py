from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import pytesseract
import torch
import os
import uuid
import io

# ── Tesseract path for Windows ────────────────────────────
# Change this if Tesseract is installed in a different location
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# ── BLIP model (loaded once and cached) ──────────────────
_processor = None
_model = None


def load_blip():
    global _processor, _model
    if _processor is None or _model is None:
        print("Loading BLIP model... (first time only, ~30 seconds)")
        _processor = BlipProcessor.from_pretrained(
            "Salesforce/blip-image-captioning-base"
        )
        _model = BlipForConditionalGeneration.from_pretrained(
            "Salesforce/blip-image-captioning-base"
        )
        _model.eval()
    return _processor, _model


def generate_caption(image: Image.Image) -> str:
    """
    Takes a PIL Image and returns a natural language description.
    """
    try:
        processor, model = load_blip()

        # Ensure RGB
        image = image.convert("RGB")

        # Preprocess image — use images= keyword
        inputs = processor(images=image, return_tensors="pt")

        # Generate caption
        with torch.no_grad():
            output = model.generate(**inputs, max_new_tokens=100, num_beams=4)

        caption = processor.decode(output[0], skip_special_tokens=True)
        return caption.strip() if caption.strip() else "Could not generate caption"

    except Exception as e:
        return f"Caption error: {str(e)}"


def extract_ocr_text(image: Image.Image) -> str:
    """
    Uses Tesseract OCR to extract any printed/written
    text found inside the image.
    """
    try:
        # Convert to RGB if needed
        if image.mode != "RGB":
            image = image.convert("RGB")

        ocr_text = pytesseract.image_to_string(image).strip()

        if not ocr_text:
            return "No text found in image."
        return ocr_text

    except Exception as e:
        return f"OCR error: {str(e)}"


def analyze_image(uploaded_file) -> dict:
    """
    Main function called from app.py.
    Takes Streamlit uploaded file, returns caption + OCR text.

    Returns:
        dict with keys: 'success', 'caption', 'ocr_text',
                        'image_path', 'error'
    """
    try:
        # Open image
        image = Image.open(uploaded_file).convert("RGB")

        # Save a copy to temp/images
        os.makedirs("temp/images", exist_ok=True)
        filename = f"i2t_{uuid.uuid4().hex[:8]}.png"
        image_path = os.path.join("temp", "images", filename)
        image.save(image_path)

        # Run BLIP captioning
        caption = generate_caption(image)

        # Run OCR
        ocr_text = extract_ocr_text(image)

        return {
            "success": True,
            "caption": caption,
            "ocr_text": ocr_text,
            "image_path": image_path,
            "error": None,
        }

    except Exception as e:
        return {
            "success": False,
            "caption": "",
            "ocr_text": "",
            "image_path": None,
            "error": str(e),
        }


def analyze_image_from_path(image_path: str) -> dict:
    """Analyze image from file path. Used in Smart Flow pipeline."""
    try:
        image = Image.open(image_path).convert("RGB")
        caption = generate_caption(image)
        ocr_text = extract_ocr_text(image)
        return {
            "success": True,
            "caption": caption,
            "ocr_text": ocr_text,
            "image_path": image_path,
            "error": None,
        }
    except Exception as e:
        return {
            "success": False,
            "caption": "",
            "ocr_text": "",
            "image_path": None,
            "error": str(e),
        }
