import whisper
import os
import tempfile

# Load model once and cache it (base = fastest, good accuracy)
_model = None


def load_model():
    global _model
    if _model is None:
        _model = whisper.load_model("base")
    return _model


def transcribe_audio(audio_file) -> dict:
    """
    Takes an uploaded audio file from Streamlit,
    saves it temporarily, runs Whisper, returns result.

    Returns:
        dict with keys: 'text', 'language', 'success', 'error'
    """
    try:
        model = load_model()

        # Save uploaded file to temp location
        suffix = (
            os.path.splitext(audio_file.name)[-1]
            if hasattr(audio_file, "name")
            else ".wav"
        )
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=suffix, dir="temp/audio"
        ) as tmp:
            tmp.write(audio_file.read())
            tmp_path = tmp.name

        # Run transcription
        result = model.transcribe(tmp_path)

        # Cleanup temp file
        os.remove(tmp_path)

        return {
            "success": True,
            "text": result["text"].strip(),
            "language": result.get("language", "unknown"),
            "error": None,
        }

    except Exception as e:
        return {"success": False, "text": "", "language": "unknown", "error": str(e)}


def transcribe_from_path(file_path: str) -> dict:
    """
    Transcribe audio from a file path directly.
    Used in Smart Flow pipeline.
    """
    try:
        model = load_model()
        result = model.transcribe(file_path)
        return {
            "success": True,
            "text": result["text"].strip(),
            "language": result.get("language", "unknown"),
            "error": None,
        }
    except Exception as e:
        return {"success": False, "text": "", "language": "unknown", "error": str(e)}
