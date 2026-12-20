from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="For Mitali", page_icon="✨", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"] {display: none !important;}
      .stApp {background: #07060a;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {display: block; border: none; height: 100vh !important; height: 100dvh !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=False)
