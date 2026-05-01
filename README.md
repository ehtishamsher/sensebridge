# 🧠 SenseBridge — Multimodal AI Assistant

A web application combining 4 AI modalities for accessibility.

## 🚀 Quick Start

### Step 1 — Install System Tools
- **FFmpeg:** https://ffmpeg.org/download.html (add to PATH)
- **Tesseract OCR:** https://github.com/UB-Mannheim/tesseract/wiki

### Step 2 — Install Python Libraries
```bash
pip install -r requirements.txt
```

### Step 3 — Add HuggingFace Token
- Go to https://huggingface.co/settings/tokens
- Create a free token
- Paste it in `.env` file

### Step 4 — Run the App
```bash
streamlit run app.py
```

## 📁 Project Structure
```
sensebridge/
├── app.py              ← Main Streamlit web app
├── database.py         ← SQLite database manager
├── modules/
│   ├── stt.py          ← Speech to Text (Whisper)
│   ├── tts.py          ← Text to Speech (gTTS)
│   ├── img2text.py     ← Image to Text (BLIP + OCR)
│   └── txt2img.py      ← Text to Image (HuggingFace API)
├── temp/               ← Auto-created: temp files
├── history/            ← Auto-created: SQLite DB
├── requirements.txt
└── .env                ← Your API token (never share this)
```

## 🛠️ Tech Stack
| Module | Technology |
|--------|-----------|
| Speech to Text | OpenAI Whisper (base) |
| Text to Speech | Google gTTS |
| Image to Text | Salesforce BLIP + Tesseract OCR |
| Text to Image | SDXL-Turbo via HuggingFace API |
| Web Framework | Streamlit |
| Database | SQLite |

## ⚠️ Common Issues
| Problem | Fix |
|---------|-----|
| Whisper crashes | Install FFmpeg and add to PATH |
| Tesseract error | Set correct path in `img2text.py` |
| Torch install fails | `pip install torch --index-url https://download.pytorch.org/whl/cpu` |
| HuggingFace 503 | Model cold-starting — wait 20 sec and retry |