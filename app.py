"""
Secrets of Old Dubai: Sand Whispers
A 3D "build the Al Fahidi Fort" game, wrapped for Streamlit.

Run locally:   streamlit run app.py
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Secrets of Old Dubai · Sand Whispers",
    page_icon="🏰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Retro sand-coloured page, no Streamlit chrome, game fills the width.
st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"] {visibility: hidden; height: 0;}
      .stApp {
        background-color: #e6cf9c;
        background-image: repeating-conic-gradient(from 45deg at 50% 50%,
                          rgba(176,74,40,.07) 0 25%, transparent 0 50%);
        background-size: 46px 46px;
      }
      .block-container {padding: 0.6rem 0.8rem 0 0.8rem !important; max-width: 100% !important;}
      iframe {border: 3px double #c8952a; border-radius: 14px; background: #1b1b1b;}
      [data-testid="stSidebar"] {background: #f3e4bf;}
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("🏺 Game window")
    height = st.slider("Height (pixels)", 600, 1100, 820, step=20,
                       help="Make it taller or shorter to fit your screen.")
    st.caption(
        "The game needs an internet connection the first time it loads "
        "(it fetches Three.js and the Arabic-style fonts)."
    )

html_path = Path(__file__).parent / "game.html"
if not html_path.exists():
    st.error("game.html is missing. Keep it in the same folder as app.py.")
else:
    components.html(html_path.read_text(encoding="utf-8"), height=height, scrolling=False)
