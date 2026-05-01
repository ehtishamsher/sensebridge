import requests
import os
import uuid
from PIL import Image
import io
import time

OUTPUT_DIR = "temp/images"


def generate_image(prompt: str) -> dict:
    """
    Generates image using Pollinations AI.
    Completely free — no token or signup needed.
    """
    try:
        if not prompt or not prompt.strip():
            return {
                "success": False,
                "image_path": None,
                "error": "No prompt provided.",
            }

        os.makedirs(OUTPUT_DIR, exist_ok=True)

        # Clean prompt for URL
        clean_prompt = requests.utils.quote(prompt.strip())

        # Pollinations AI free API
        url = f"https://image.pollinations.ai/prompt/{clean_prompt}?width=512&height=512&nologo=true&seed={uuid.uuid4().int % 99999}"

        # Retry up to 3 times
        for attempt in range(3):
            try:
                response = requests.get(url, timeout=90)

                if response.status_code == 429:
                    time.sleep(10)  # wait 10 seconds then retry
                    continue

                if response.status_code != 200:
                    return {
                        "success": False,
                        "image_path": None,
                        "error": f"API Error {response.status_code} — try again in a few seconds",
                    }

                # Save image
                image = Image.open(io.BytesIO(response.content)).convert("RGB")
                filename = f"t2i_{uuid.uuid4().hex[:8]}.png"
                image_path = os.path.join(OUTPUT_DIR, filename)
                image.save(image_path)

                return {"success": True, "image_path": image_path, "error": None}

            except requests.exceptions.Timeout:
                if attempt < 2:
                    time.sleep(5)
                    continue
                return {
                    "success": False,
                    "image_path": None,
                    "error": "Timed out after 3 attempts. Please try again.",
                }

        return {
            "success": False,
            "image_path": None,
            "error": "Rate limited. Please wait 15 seconds and try again.",
        }

    except Exception as e:
        return {"success": False, "image_path": None, "error": str(e)}


def load_image_bytes(image_path: str) -> bytes:
    with open(image_path, "rb") as f:
        return f.read()
