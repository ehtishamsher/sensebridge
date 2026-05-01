from gtts import gTTS
import os
import uuid
from datetime import datetime

# Supported languages
LANGUAGES = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
}


def text_to_speech(text: str, language: str = "English") -> dict:
    """
    Converts text to speech and saves as .mp3 file.

    Args:
        text:     The text to convert
        language: Language name (must be key in LANGUAGES dict)

    Returns:
        dict with keys: 'success', 'audio_path', 'error'
    """
    try:
        if not text or not text.strip():
            return {"success": False, "audio_path": None, "error": "No text provided."}

        lang_code = LANGUAGES.get(language, "en")

        # Generate unique filename
        filename = f"tts_{uuid.uuid4().hex[:8]}_{datetime.now().strftime('%H%M%S')}.mp3"
        audio_path = os.path.join("temp", "audio", filename)

        os.makedirs("temp/audio", exist_ok=True)

        # Convert and save
        tts = gTTS(text=text.strip(), lang=lang_code, slow=False)
        tts.save(audio_path)

        return {"success": True, "audio_path": audio_path, "error": None}

    except Exception as e:
        return {"success": False, "audio_path": None, "error": str(e)}


def read_audio_bytes(audio_path: str) -> bytes:
    """Read saved audio file as bytes for Streamlit st.audio()"""
    with open(audio_path, "rb") as f:
        return f.read()


def get_language_list():
    """Return list of supported language names for Streamlit selectbox."""
    return list(LANGUAGES.keys())
