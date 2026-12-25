import base64
import json
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="XeTrạm", page_icon="🚲", layout="wide")
st.markdown("<style>.block-container{padding:3rem 1rem 0}</style>", unsafe_allow_html=True)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
# Ảnh xe: đặt xe1, xe2, xe3 (.jpg, .png, .webp) cạnh app.py
photos = []
for i in (1, 2, 3):
    found = next((f for ext in ("jpg", "jpeg", "png", "webp") if (f := Path(__file__).with_name(f"xe{i}.{ext}")).exists()), None)
    mime = {"jpg": "jpeg"}.get(found.suffix[1:], found.suffix[1:]) if found else ""
    photos.append(f"data:image/{mime};base64,{base64.b64encode(found.read_bytes()).decode()}" if found else "")
html = html.replace("<script>", f"<script>window.PHOTOS={json.dumps(photos)};</script><script>", 1)

if hasattr(st, "iframe"):  # Streamlit bản mới
    st.iframe(html, height=850)
else:
    import streamlit.components.v1 as components
    components.html(html, height=850, scrolling=True)
