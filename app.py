from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Shh. The bee is sleeping.", page_icon="🐝", layout="wide")

# Make the page fill the whole screen and hide Streamlit's own bars
st.markdown(
    """
    <style>
    header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
    .stApp {background: #0c1438;}
    .stApp iframe {position: fixed; inset: 0; width: 100vw !important; height: 100vh !important;
                   height: 100dvh !important; border: 0; z-index: 9999;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Works even if the file was saved as "index (1).html"
folder = Path(__file__).parent
pages = sorted(folder.glob("index*.html"))
if not pages:
    st.error("index.html is missing. Upload it to GitHub next to app.py.")
    st.stop()

st.iframe(pages[0].read_text(encoding="utf-8"), height=700)
