from pathlib import Path

import streamlit as st

st.set_page_config(page_title="XeTrạm", page_icon="🚲", layout="wide")
st.markdown("<style>.block-container{padding:3rem 1rem 0}</style>", unsafe_allow_html=True)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
if hasattr(st, "iframe"):  # Streamlit bản mới
    st.iframe(html, height=850)
else:
    import streamlit.components.v1 as components
    components.html(html, height=850, scrolling=True)
