import streamlit as st
import os
from PIL import Image
from database import (
    init_db,
    save_stt,
    save_tts,
    save_i2t,
    save_t2i,
    get_stt_history,
    get_tts_history,
    get_i2t_history,
    get_t2i_history,
)
from modules import (
    transcribe_audio,
    text_to_speech,
    read_audio_bytes,
    get_language_list,
    analyze_image,
    generate_image,
)

# ── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="SenseBridge",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Initialize DB ─────────────────────────────────────────
init_db()

# ── Custom CSS ────────────────────────────────────────────
st.markdown(
    """
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1F4E79;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
  .result-box {
    background: #f0f7ff;
    color: #000000;  /* 👈 ADD THIS */
    border-left: 4px solid #2E75B6;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin-top: 1rem;
    font-size: 0.95rem;
}
    .success-badge {
        background: #d4edda;
        color: #155724;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    .error-badge {
        background: #f8d7da;
        color: #721c24;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
    }
    div[data-testid="stTabs"] button {
        font-size: 1rem;
        font-weight: 600;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ── Header ────────────────────────────────────────────────
st.markdown('<div class="main-title">🧠 SenseBridge</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">A Multimodal AI Assistant for Accessibility</div>',
    unsafe_allow_html=True,
)
st.divider()

# ── Sidebar ───────────────────────────────────────────────
with st.sidebar:
    st.image("https://via.placeholder.com/200x60?text=SenseBridge", width=200)
    st.markdown("---")
    st.markdown("### 📌 About")
    st.info(
        "SenseBridge combines 4 AI modalities:\n\n🎤 Speech → Text\n\n🔊 Text → Speech\n\n🖼️ Image → Text\n\n🎨 Text → Image"
    )

    st.markdown("---")
    st.markdown("### 🕓 Recent History")
    history_tab = st.selectbox(
        "View history for:", ["STT", "TTS", "Image to Text", "Text to Image"]
    )

    if history_tab == "STT":
        rows = get_stt_history(5)
        for r in rows:
            st.caption(f"🎤 {r[0]} | {r[3][:10]}")
            st.write(r[2][:80] + "..." if len(r[2]) > 80 else r[2])
            st.markdown("---")

    elif history_tab == "TTS":
        rows = get_tts_history(5)
        for r in rows:
            st.caption(f"🔊 {r[1]} | {r[3][:10]}")
            st.write(r[0][:80] + "..." if len(r[0]) > 80 else r[0])
            st.markdown("---")

    elif history_tab == "Image to Text":
        rows = get_i2t_history(5)
        for r in rows:
            st.caption(f"🖼️ {r[3][:10]}")
            st.write(r[1][:80] + "..." if len(r[1]) > 80 else r[1])
            st.markdown("---")

    elif history_tab == "Text to Image":
        rows = get_t2i_history(5)
        for r in rows:
            st.caption(f"🎨 {r[2][:10]}")
            st.write(r[0][:80] + "..." if len(r[0]) > 80 else r[0])
            if r[1] and os.path.exists(r[1]):
                st.image(r[1], width=150)
            st.markdown("---")

    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    st.caption("Version 1.0.0 | FYP Project")

# ── TABS ──────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "🎤 Speech to Text",
        "🔊 Text to Speech",
        "🖼️ Image to Text",
        "🎨 Text to Image",
        "🔄 Smart Flow",
    ]
)


# ══════════════════════════════════════════════════════════
# TAB 1 — SPEECH TO TEXT
# ══════════════════════════════════════════════════════════
with tab1:
    st.subheader("🎤 Speech to Text")
    st.write("Upload an audio file and convert it to text using OpenAI Whisper.")

    col1, col2 = st.columns([2, 1])

    with col1:
        audio_file = st.file_uploader(
            "Upload Audio File",
            type=["mp3", "wav", "m4a", "ogg", "flac"],
            help="Supported formats: MP3, WAV, M4A, OGG, FLAC",
        )

        if audio_file:
            st.audio(audio_file)
            st.caption(
                f"File: {audio_file.name} | Size: {round(audio_file.size/1024, 1)} KB"
            )

        transcribe_btn = st.button(
            "🎯 Transcribe", type="primary", disabled=not audio_file
        )

    with col2:
        st.markdown("#### ℹ️ Tips")
        st.info(
            "• Supports 90+ languages\n• Auto-detects language\n• Works with Urdu & English\n• Clear audio = better results"
        )

    if transcribe_btn and audio_file:
        with st.spinner(
            "🔄 Transcribing audio... This may take 30–60 seconds on first run."
        ):
            audio_file.seek(0)
            result = transcribe_audio(audio_file)

        if result["success"]:
            st.markdown(
                '<span class="success-badge">✅ Transcription Complete</span>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="result-box">{result["text"]}</div>',
                unsafe_allow_html=True,
            )
            st.caption(f"Detected language: **{result['language'].upper()}**")

            # Save to DB
            save_stt(audio_file.name, result["language"], result["text"])

            # Copy button
            st.code(result["text"], language=None)

            # Send to TTS button (store in session state)
            if st.button("➡️ Send to Text-to-Speech"):
                st.session_state["tts_prefill"] = result["text"]
                st.info("✅ Text copied! Go to the 🔊 Text to Speech tab.")
        else:
            st.error(f"❌ Error: {result['error']}")


# ══════════════════════════════════════════════════════════
# TAB 2 — TEXT TO SPEECH
# ══════════════════════════════════════════════════════════
with tab2:
    st.subheader("🔊 Text to Speech")
    st.write("Type or paste any text and hear it spoken aloud.")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Check if prefilled from Tab 1
        prefill_text = st.session_state.get("tts_prefill", "")

        tts_input = st.text_area(
            "Enter Text",
            value=prefill_text,
            height=180,
            placeholder="Type or paste your text here...",
            max_chars=2000,
        )
        st.caption(f"{len(tts_input)}/2000 characters")

        lang_col, btn_col = st.columns([1, 1])
        with lang_col:
            selected_lang = st.selectbox("Language", get_language_list())
        with btn_col:
            st.write("")
            st.write("")
            speak_btn = st.button(
                "🔊 Convert to Speech", type="primary", disabled=not tts_input.strip()
            )

    with col2:
        st.markdown("#### ℹ️ Tips")
        st.info(
            "• Supports Urdu, English, Arabic\n• Max 2000 characters\n• Download audio after conversion\n• Works great for long texts"
        )

    if speak_btn and tts_input.strip():
        with st.spinner("🔄 Generating audio..."):
            result = text_to_speech(tts_input, selected_lang)

        if result["success"]:
            st.markdown(
                '<span class="success-badge">✅ Audio Generated</span>',
                unsafe_allow_html=True,
            )
            audio_bytes = read_audio_bytes(result["audio_path"])
            st.audio(audio_bytes, format="audio/mp3")

            # Download button
            st.download_button(
                label="⬇️ Download Audio",
                data=audio_bytes,
                file_name="sensebridge_tts.mp3",
                mime="audio/mp3",
            )

            # Save to DB
            save_tts(tts_input, selected_lang, result["audio_path"])
        else:
            st.error(f"❌ Error: {result['error']}")


# ══════════════════════════════════════════════════════════
# TAB 3 — IMAGE TO TEXT
# ══════════════════════════════════════════════════════════
with tab3:
    st.subheader("🖼️ Image to Text")
    st.write("Upload an image — get a description and any text found inside it.")

    col1, col2 = st.columns([1, 1])

    with col1:
        img_file = st.file_uploader(
            "Upload Image",
            type=["jpg", "jpeg", "png", "webp", "bmp"],
            help="Supported: JPG, PNG, WEBP, BMP",
        )

        if img_file:
            image = Image.open(img_file)
            st.image(image, caption="Uploaded Image", width="stretch")

        analyze_btn = st.button(
            "🔍 Analyze Image", type="primary", disabled=not img_file
        )

    with col2:
        st.markdown("#### ℹ️ What this detects:")
        st.info(
            "📸 **Scene Description**\nDescribes people, objects, setting, actions\n\n📄 **OCR Text**\nReads printed/handwritten text in the image"
        )

        if img_file and analyze_btn:
            with st.spinner(
                "🔄 Analyzing image... BLIP model loading on first run (~30 sec)"
            ):
                img_file.seek(0)
                result = analyze_image(img_file)

            if result["success"]:
                st.markdown(
                    '<span class="success-badge">✅ Analysis Complete</span>',
                    unsafe_allow_html=True,
                )

                st.markdown("#### 📝 Scene Description")
                st.markdown(
                    f'<div class="result-box">{result["caption"]}</div>',
                    unsafe_allow_html=True,
                )

                st.markdown("#### 📄 Text Found in Image (OCR)")
                st.markdown(
                    f'<div class="result-box">{result["ocr_text"]}</div>',
                    unsafe_allow_html=True,
                )

                # Save to DB
                save_i2t(result["image_path"], result["caption"], result["ocr_text"])

                # Send caption to TTS
                if st.button("🔊 Read Description Aloud"):
                    tts_result = text_to_speech(result["caption"], "English")
                    if tts_result["success"]:
                        st.audio(
                            read_audio_bytes(tts_result["audio_path"]),
                            format="audio/mp3",
                        )

                # Send to T2I
                if st.button("🎨 Generate Related Image"):
                    st.session_state["t2i_prefill"] = result["caption"]
                    st.info("✅ Caption sent! Go to 🎨 Text to Image tab.")
            else:
                st.error(f"❌ Error: {result['error']}")


# ══════════════════════════════════════════════════════════
# TAB 4 — TEXT TO IMAGE
# ══════════════════════════════════════════════════════════
with tab4:
    st.subheader("🎨 Text to Image")
    st.write("Describe anything — AI will generate an image from your words.")

    col1, col2 = st.columns([2, 1])

    with col1:
        prefill_prompt = st.session_state.get("t2i_prefill", "")

        prompt_input = st.text_area(
            "Describe the image you want:",
            value=prefill_prompt,
            height=120,
            placeholder="e.g. A calm hospital room with a doctor and patient, realistic photo style",
        )

        style = st.selectbox(
            "Style", ["Realistic", "Cartoon", "Oil Painting", "Sketch", "Digital Art"]
        )

        full_prompt = f"{prompt_input}, {style.lower()} style" if prompt_input else ""

        generate_btn = st.button(
            "🎨 Generate Image", type="primary", disabled=not prompt_input.strip()
        )

    with col2:
        st.markdown("#### ℹ️ Tips for good results")
        st.info(
            "• Be descriptive and specific\n• Add style preference\n• First generation may take 20 sec\n• Uses HuggingFace free API"
        )
        st.warning("⚠️ Requires HuggingFace token in .env file")

    if generate_btn and prompt_input.strip():
        with st.spinner("🔄 Generating image via HuggingFace API... (~10–20 seconds)"):
            result = generate_image(full_prompt)

        if result["success"]:
            st.markdown(
                '<span class="success-badge">✅ Image Generated</span>',
                unsafe_allow_html=True,
            )
            st.image(result["image_path"], caption=prompt_input, width="stretch")

            with open(result["image_path"], "rb") as f:
                st.download_button(
                    label="⬇️ Download Image",
                    data=f.read(),
                    file_name="sensebridge_generated.png",
                    mime="image/png",
                )

            # Save to DB
            save_t2i(prompt_input, result["image_path"])
        else:
            st.error(f"❌ Error: {result['error']}")


# ══════════════════════════════════════════════════════════
# TAB 5 — SMART FLOW
# ══════════════════════════════════════════════════════════
with tab5:
    st.subheader("🔄 Smart Flow — Full AI Pipeline")
    st.write(
        "Upload one image and watch all 4 AI modalities work together automatically."
    )

    st.markdown("""
    ```
    📷 Your Image → 🖼️ Description → 🔊 Read Aloud → 🎨 New AI Image
    ```
    """)

    st.divider()

    flow_img = st.file_uploader(
        "Upload Image to Start Pipeline",
        type=["jpg", "jpeg", "png", "webp"],
        key="flow_uploader",
    )

    if flow_img:
        st.image(flow_img, caption="Input Image", width=300)

    run_btn = st.button(
        "▶️ Run Full Pipeline",
        type="primary",
        disabled=not flow_img,
        use_container_width=True,
    )

    if run_btn and flow_img:
        progress = st.progress(0, text="Starting pipeline...")

        # ── STEP 1: Image to Text ──────────────────────────
        with st.spinner("Step 1/3 — Analyzing image with BLIP..."):
            flow_img.seek(0)
            i2t_result = analyze_image(flow_img)
        progress.progress(33, text="Step 1 complete — Image described ✅")

        if not i2t_result["success"]:
            st.error(f"Step 1 failed: {i2t_result['error']}")
            st.stop()

        st.success("✅ Step 1 — Image Description")
        st.markdown(
            f'<div class="result-box">📝 {i2t_result["caption"]}</div>',
            unsafe_allow_html=True,
        )
        save_i2t(
            i2t_result["image_path"], i2t_result["caption"], i2t_result["ocr_text"]
        )

        # ── STEP 2: Text to Speech ─────────────────────────
        with st.spinner("Step 2/3 — Converting description to audio..."):
            tts_result = text_to_speech(i2t_result["caption"], "English")
        progress.progress(66, text="Step 2 complete — Audio generated ✅")

        if tts_result["success"]:
            st.success("✅ Step 2 — Audio Description")
            audio_bytes = read_audio_bytes(tts_result["audio_path"])
            st.audio(audio_bytes, format="audio/mp3")
            save_tts(i2t_result["caption"], "English", tts_result["audio_path"])
        else:
            st.warning(f"Step 2 warning: {tts_result['error']}")

        # ── STEP 3: Text to Image ──────────────────────────
        with st.spinner("Step 3/3 — Generating new AI image from description..."):
            t2i_result = generate_image(i2t_result["caption"])
        progress.progress(100, text="Pipeline complete! 🎉")

        if t2i_result["success"]:
            st.success("✅ Step 3 — AI Generated Image")
            st.image(
                t2i_result["image_path"],
                caption="AI Generated from Description",
                width="stretch",
            )

            with open(t2i_result["image_path"], "rb") as f:
                st.download_button(
                    "⬇️ Download Generated Image",
                    f.read(),
                    "smart_flow_output.png",
                    "image/png",
                )

            save_t2i(i2t_result["caption"], t2i_result["image_path"])
        else:
            st.error(f"Step 3 failed: {t2i_result['error']}")

        st.balloons()
        st.markdown("### 🎉 Pipeline Complete!")
        st.markdown(f"""
        | Step | Module | Status |
        |------|--------|--------|
        | 1 | Image to Text (BLIP) | ✅ Done |
        | 2 | Text to Speech (gTTS) | {'✅ Done' if tts_result['success'] else '⚠️ Failed'} |
        | 3 | Text to Image (SDXL) | {'✅ Done' if t2i_result['success'] else '⚠️ Failed'} |
        """)
