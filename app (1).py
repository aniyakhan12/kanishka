import base64, json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Bittu da Birthday 🎀", page_icon="🎀", layout="wide")
st.markdown("""<style>
header,footer,#MainMenu,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important}
.block-container{padding:0!important;max-width:100%!important}
[data-testid="stVerticalBlock"]{gap:0}
iframe{height:100vh!important;height:100dvh!important;display:block}
</style>""", unsafe_allow_html=True)

here = Path(__file__).parent
photo = "data:image/jpeg;base64," + base64.b64encode((here / "friend.jpg").read_bytes()).decode()
letter = json.dumps((here / "letter.txt").read_text(encoding="utf-8").strip()).replace("<", "\\u003c")
html = (here / "index.html").read_text(encoding="utf-8")
components.html(html.replace("{{PHOTO}}", photo).replace("__LETTER__", letter), height=800, scrolling=True)
