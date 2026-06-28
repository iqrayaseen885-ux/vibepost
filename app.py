import json
import time

import pandas as pd
import psutil
import streamlit as st

from services.database import get_history, save_post
from services.generator import generate_post

st.set_page_config(page_title="VibePost", page_icon="✨", layout="wide")

st.markdown(
    """
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e1b4b, #312e81);
    color: white;
}
.block-container {
    padding-top: 2rem;
}
.big-title {
    font-size: 3rem;
    font-weight: 800;
    color: #ffffff;
}
.card {
    background: rgba(255,255,255,0.08);
    padding: 1.2rem;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 1rem;
}
.badge {
    background: #22c55e;
    color: #052e16;
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    font-weight: 700;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="big-title">✨ VibePost</div>', unsafe_allow_html=True)
st.markdown(
    "### Offline CPU-first AI that turns raw thoughts into structured Instagram content."
)

with st.sidebar:
    st.header("🧠 CPU Runtime")
    st.success("Offline Mode Ready")
    st.write("**Model:** llama3.2:latest")
    st.write("**Runtime:** Ollama local CPU")
    st.write("**Cloud APIs:** None")
    st.write("**Storage:** SQLite")
    st.metric("CPU Usage", f"{psutil.cpu_percent()}%")
    st.metric("RAM Usage", f"{psutil.virtual_memory().percent}%")

raw_text = st.text_area(
    "💭 Dump your raw feeling",
    height=180,
    placeholder="Example: ugh it is raining outside and I feel empty, cold coffee, everything feels grey...",
)

col_a, col_b, col_c = st.columns(3)
with col_a:
    st.markdown('<span class="badge">CPU Only</span>', unsafe_allow_html=True)
with col_b:
    st.markdown('<span class="badge">Offline First</span>', unsafe_allow_html=True)
with col_c:
    st.markdown('<span class="badge">SQLite Local</span>', unsafe_allow_html=True)

if st.button("🚀 Generate Structured Post", use_container_width=True):
    if not raw_text.strip():
        st.warning("Please enter some text first.")
    else:
        start = time.time()
        with st.spinner("Running local AI inference on CPU..."):
            result = generate_post(raw_text)
            result["char_count"] = len(result.get("caption", ""))
            save_post(result, raw_text)
            st.session_state["result"] = result
            st.session_state["time_taken"] = round(time.time() - start, 2)

if "result" in st.session_state:
    result = st.session_state["result"]

    st.divider()
    st.subheader("📦 Structured Output")

    c1, c2, c3 = st.columns(3)
    c1.metric("🎭 Vibe", result.get("vibe", ""))
    c2.metric("⏱️ Inference Time", f"{st.session_state.get('time_taken', 0)} sec")
    c3.metric("🔤 Caption Characters", result.get("char_count", 0))

    left, right = st.columns(2)

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.text_area("📸 Caption", result.get("caption", ""), height=130)
        st.text_area("🏷️ Hashtags", " ".join(result.get("hashtags", [])), height=110)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.text_input("🎨 Visual Style", result.get("style", ""))
        st.text_area("🖼️ Image Prompt", result.get("image_prompt", ""), height=120)
        st.text_area("🎬 Reel Idea", result.get("reel_idea", ""), height=100)
        st.markdown("</div>", unsafe_allow_html=True)

    st.subheader("🧾 JSON Schema")
    st.json(result)

    st.download_button(
        "⬇️ Download JSON",
        data=json.dumps(result, indent=2),
        file_name="vibepost_output.json",
        mime="application/json",
    )

    csv_df = pd.DataFrame([result])
    st.download_button(
        "⬇️ Download CSV",
        data=csv_df.to_csv(index=False),
        file_name="vibepost_output.csv",
        mime="text/csv",
    )

st.divider()
st.subheader("🕐 Local SQLite History")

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

st.caption(
    "VibePost runs local AI inference using Ollama on CPU. No OpenAI, Anthropic, or cloud API is used."
)
