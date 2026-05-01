import sqlite3
import os
from datetime import datetime

DB_PATH = "history/history.db"


def init_db():
    """Initialize database and create all tables if they don't exist."""
    os.makedirs("history", exist_ok=True)
    os.makedirs("temp/audio", exist_ok=True)
    os.makedirs("temp/images", exist_ok=True)
    os.makedirs("assets", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS stt_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            filename    TEXT,
            language    TEXT,
            transcript  TEXT,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS tts_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            input_text  TEXT,
            language    TEXT,
            audio_path  TEXT,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS i2t_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            image_path  TEXT,
            caption     TEXT,
            ocr_text    TEXT,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS t2i_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            prompt      TEXT,
            image_path  TEXT,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    """)

    conn.commit()
    conn.close()


# ── STT ──────────────────────────────────────────────────
def save_stt(filename, language, transcript):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO stt_history (filename, language, transcript) VALUES (?, ?, ?)",
        (filename, language, transcript),
    )
    conn.commit()
    conn.close()


def get_stt_history(limit=10):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT filename, language, transcript, created_at FROM stt_history ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


# ── TTS ──────────────────────────────────────────────────
def save_tts(input_text, language, audio_path):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO tts_history (input_text, language, audio_path) VALUES (?, ?, ?)",
        (input_text, language, audio_path),
    )
    conn.commit()
    conn.close()


def get_tts_history(limit=10):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT input_text, language, audio_path, created_at FROM tts_history ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


# ── IMAGE TO TEXT ─────────────────────────────────────────
def save_i2t(image_path, caption, ocr_text):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO i2t_history (image_path, caption, ocr_text) VALUES (?, ?, ?)",
        (image_path, caption, ocr_text),
    )
    conn.commit()
    conn.close()


def get_i2t_history(limit=10):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT image_path, caption, ocr_text, created_at FROM i2t_history ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


# ── TEXT TO IMAGE ─────────────────────────────────────────
def save_t2i(prompt, image_path):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO t2i_history (prompt, image_path) VALUES (?, ?)",
        (prompt, image_path),
    )
    conn.commit()
    conn.close()


def get_t2i_history(limit=10):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT prompt, image_path, created_at FROM t2i_history ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows
