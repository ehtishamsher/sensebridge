# 🧠 SenseBridge — Multimodal AI Assistant for Accessibility

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![FYP](https://img.shields.io/badge/Project-FYP%202025-orange?style=for-the-badge)](.)

**A web-based AI application combining 4 modalities — Speech to Text, Text to Speech, Image to Text, and Text to Image — built for accessibility and assistive technology.**

</div>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Real Life Use Cases](#-real-life-use-cases)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running the App](#-running-the-app)
- [Database](#-database)
- [Common Issues](#-common-issues)
- [Team](#-team)

---

## 🌍 Overview

SenseBridge is an AI-powered accessibility tool that acts as a **sensory bridge** between people with disabilities and the world around them. It combines four cutting-edge AI modalities into one unified, easy-to-use web application:

| Modality | Technology | Purpose |
|---|---|---|
| 🎤 Speech to Text | OpenAI Whisper | Convert spoken audio to written text |
| 🔊 Text to Speech | Google gTTS | Read any text aloud in multiple languages |
| 🖼️ Image to Text | Salesforce BLIP + Tesseract OCR | Describe images and extract text |
| 🎨 Text to Image | Pollinations AI | Generate images from text descriptions |

---

## ✨ Features

### 🎤 Speech to Text
- Supports **90+ languages** including Urdu, English, Arabic
- Auto-detects spoken language
- Upload MP3, WAV, M4A, OGG, FLAC formats
- Powered by **OpenAI Whisper base model**

### 🔊 Text to Speech
- Converts any text to natural human speech
- Supports **English, Urdu, Arabic, Hindi, French, Spanish**
- Download generated audio as MP3
- Max 2000 characters per conversion

### 🖼️ Image to Text
- **Scene Description** — BLIP AI describes what is in the image
- **OCR Text Extraction** — Tesseract reads printed/handwritten text
- One-click "Read Aloud" button sends description to TTS
- Supports JPG, PNG, WEBP, BMP formats

### 🎨 Text to Image
- Generate realistic images from text descriptions
- 5 art styles: Realistic, Cartoon, Oil Painting, Sketch, Digital Art
- Powered by **Pollinations AI** — no API key required
- Download generated images as PNG

### 🔄 Smart Flow Pipeline
- Chains all 4 modalities automatically
- Upload one image → get description → hear it → see AI-generated version
- Full progress tracking with step-by-step results

### 📋 History Sidebar
- All operations saved to SQLite database
- View last 5 results for each modality
- Persistent across sessions

---

## 🌟 Real Life Use Cases

### 👁️ Visually Impaired Users
- Point camera at medicine label → app reads it aloud
- Upload any document → get full audio description
- Navigate surroundings through image descriptions

### 👂 Hearing Impaired Users
- Convert any spoken conversation to text in real-time
- Generate visual diagrams to communicate symptoms to doctors
- Read captions instead of listening to audio content

### 👴 Elderly Users
- Speak instead of type — full voice input support
- Large, clear interface with intuitive navigation
- Multi-language support for native language comfort

### 🏥 Healthcare Settings
- Patients describe symptoms via text → visual body diagram generated
- Medical reports photographed → text extracted and read aloud
- Doctor voice notes → converted to text for records

### 📚 Students & Education
- Photograph textbook pages → extract and read text
- Convert lecture notes to audio for revision
- Generate visual diagrams from concept descriptions

---

## 🛠️ Tech Stack

### AI Models
| Model | Task | Source |
|---|---|---|
| OpenAI Whisper (base) | Speech Recognition | Local / CPU |
| Salesforce BLIP | Image Captioning | HuggingFace |
| Google Tesseract v5 | OCR Text Extraction | Local |
| Pollinations AI | Image Generation | Free API |
| Google gTTS | Text to Speech | Free API |

### Frameworks & Libraries
```
streamlit>=1.28.0       — Web application framework
openai-whisper          — Speech to text
gTTS                    — Text to speech
transformers>=4.35.0    — BLIP image captioning
torch>=2.0.0            — Deep learning backend
Pillow>=10.0.0          — Image processing
pytesseract             — OCR wrapper
requests                — API calls
python-dotenv           — Environment variables
numpy                   — Numerical computing
opencv-python           — Computer vision
```

### Database
```
SQLite3 (built-in Python) — Zero configuration, lightweight
```

### System Tools
```
FFmpeg v8.1     — Audio file processing for Whisper
Tesseract v5.5  — OCR engine
```

---

## 📁 Project Structure

```
SenseBridge/
│
├── app.py                  ← Main Streamlit web application
├── database.py             ← SQLite database manager
│
├── modules/
│   ├── __init__.py         ← Package initializer
│   ├── stt.py              ← Speech to Text (Whisper)
│   ├── tts.py              ← Text to Speech (gTTS)
│   ├── img2text.py         ← Image to Text (BLIP + Tesseract)
│   └── txt2img.py          ← Text to Image (Pollinations AI)
│
├── assets/                 ← Static assets
├── history/                ← Auto-created: SQLite database
├── temp/
│   ├── audio/              ← Auto-created: generated audio files
│   └── images/             ← Auto-created: generated images
│
├── .env                    ← Environment variables (not in git)
├── .gitignore              ← Git ignore rules
├── requirements.txt        ← Python dependencies
└── README.md               ← This file
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.9 or higher
- Windows 10/11
- Internet connection (for gTTS and Pollinations API)

### Step 1 — Install System Tools

**FFmpeg** (required for Speech to Text):
1. Download from `https://www.gyan.dev/ffmpeg/builds/` → `ffmpeg-release-essentials.zip`
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to System PATH
4. Verify: `ffmpeg -version`

**Tesseract OCR** (required for OCR in Image to Text):
1. Download from `https://github.com/UB-Mannheim/tesseract/wiki`
2. Run installer → install to `C:\Program Files\Tesseract-OCR\`
3. Verify: `tesseract --version`

### Step 2 — Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/SenseBridge.git
cd SenseBridge
```

### Step 3 — Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### Step 4 — Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 5 — Environment Setup
Create a `.env` file in the root directory:
```
HUGGINGFACE_API_TOKEN=your_token_here
```

---

## 🚀 Running the App

```bash
# Activate virtual environment
.venv\Scripts\activate

# Run the app
streamlit run app.py
```

App opens automatically at:
```
http://localhost:8501
```

---

## 🗄️ Database

SenseBridge uses **SQLite** for storing history. Auto-created on first run at `history/history.db`.

### Tables
```sql
stt_history   — filename, language, transcript, timestamp
tts_history   — input_text, language, audio_path, timestamp
i2t_history   — image_path, caption, ocr_text, timestamp
t2i_history   — prompt, image_path, timestamp
```

---

## ⚠️ Common Issues

| Problem | Solution |
|---|---|
| Whisper crashes on audio | Install FFmpeg and add to PATH |
| Tesseract error | Verify path in `modules/img2text.py` |
| Torch install fails | `pip install torch --index-url https://download.pytorch.org/whl/cpu` |
| BLIP slow first load | Normal — downloads 990MB model once, cached after |
| Image generation timeout | Free API rate limit — wait 10 seconds and retry |
| `.env` not loading | Ensure no quotes around token value |

---

## 👨‍💻 Team

| Name | Role |
|---|---|
| [Your Name] | AI/ML Developer |
| [Team Member] | Frontend & Integration |
| [Team Member] | Documentation & Testing |

**Supervisor:** [Supervisor Name]  
**Institution:** [Your University]  
**Year:** 2024–2025

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

**Built with ❤️ for accessibility and inclusion**

⭐ Star this repo if you found it helpful!

</div>