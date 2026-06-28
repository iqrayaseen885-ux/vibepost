import json

import pandas as pd
import streamlit as st

from services.database import get_history, save_post
from services.generator import generate_post

st.set_page_config(page_title="VibePost", page_icon="✨", layout="wide")

st.title("✨ VibePost")
st.caption("Offline CPU-first AI content generator for structured Instagram posts.")

with st.sidebar:
    st.header("CPU Runtime")
    st.write("Model: llama3.2:latest")
    st.write("Runtime: Ollama local CPU")
    st.write("Network: Core feature works offline")
    st.write("Storage: SQLite")

raw_text = st.text_area(
    "Dump your raw feeling here",
    height=180,
    placeholder="Example: ugh it is raining outside and I feel empty, cold coffee, everything feels grey...",
)

if st.button("Generate Structured Post"):
    if not raw_text.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Generating locally on CPU..."):
            result = generate_post(raw_text)
            save_post(result, raw_text)
            st.session_state["result"] = result

if "result" in st.session_state:
    result = st.session_state["result"]

    st.subheader("Structured Output")
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Vibe", result.get("vibe", ""))
        st.text_area("Caption", result.get("caption", ""), height=120)
        st.text_area("Hashtags", " ".join(result.get("hashtags", [])), height=100)

    with col2:
        st.text_input("Style", result.get("style", ""))
        st.text_area("Image Prompt", result.get("image_prompt", ""), height=120)
        st.text_area("Reel Idea", result.get("reel_idea", ""), height=100)
        st.metric("Character Count", result.get("char_count", 0))

    st.download_button(
        "Download JSON",
        data=json.dumps(result, indent=2),
        file_name="vibepost_output.json",
        mime="application/json",
    )

st.divider()
st.subheader("Local History")

history = get_history()
if history:
    df = pd.DataFrame(
        history,
        columns=[
            "id",
            "raw_text",
            "vibe",
            "caption",
            "hashtags",
            "style",
            "image_prompt",
            "reel_idea",
            "created_at",
        ],
    )
    st.dataframe(df, use_container_width=True)
else:
    st.info("No saved posts yet.")