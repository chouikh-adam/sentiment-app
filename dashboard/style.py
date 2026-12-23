"""Thème moderne du tableau de bord : fond sombre, accents cyan/violet, cartes."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
  background: radial-gradient(1100px 560px at 8% -10%, rgba(34,211,238,.16), transparent 60%),
              radial-gradient(900px 500px at 100% 0%, rgba(168,85,247,.16), transparent 60%),
              #070B14;
}
[data-testid="stSidebar"] { background: rgba(13,18,32,.92); border-right: 1px solid rgba(34,211,238,.15); }
[data-testid="stSidebarNav"] a { border-radius: 10px; margin: 2px 6px; }
[data-testid="stSidebarNav"] a[aria-current="page"] {
  background: linear-gradient(90deg, rgba(34,211,238,.22), rgba(168,85,247,.22)); }
h1 { font-weight: 800 !important; letter-spacing: -.5px;
  background: linear-gradient(90deg,#22D3EE,#A855F7); -webkit-background-clip: text; color: transparent !important; }
h2, h3 { font-weight: 700 !important; }
[data-testid="stMetric"], [data-testid="stVerticalBlockBorderWrapper"] {
  background: rgba(17,24,39,.72); border: 1px solid rgba(34,211,238,.18) !important;
  border-radius: 16px; transition: transform .2s, box-shadow .2s; }
[data-testid="stMetric"] { padding: 14px 18px; }
[data-testid="stMetric"]:hover, [data-testid="stVerticalBlockBorderWrapper"]:hover {
  box-shadow: 0 8px 28px rgba(34,211,238,.14); }
[data-testid="stMetricValue"] { font-weight: 800; color: #22D3EE; }
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button, [data-testid="stPageLink"] a {
  border-radius: 12px; font-weight: 700; border: 0;
  background: linear-gradient(90deg,#22D3EE,#A855F7); color: #070B14 !important;
  transition: transform .15s, box-shadow .15s; }
.stButton > button:hover, .stFormSubmitButton > button:hover, [data-testid="stPageLink"] a:hover {
  transform: translateY(-2px); box-shadow: 0 6px 24px rgba(168,85,247,.35); color: #070B14 !important; }
[data-testid="stPageLink"] a p { color: #070B14 !important; font-weight: 700; }
.stTextInput input, .stTextArea textarea { border-radius: 12px !important; }
[data-testid="stAlert"] { border-radius: 14px; }
[data-testid="stExpander"] { border-radius: 14px; border: 1px solid rgba(255,255,255,.08); }
.sa-hero { padding: 18px 24px; border-radius: 18px; margin-bottom: 8px;
  background: linear-gradient(135deg, rgba(34,211,238,.12), rgba(168,85,247,.12));
  border: 1px solid rgba(34,211,238,.25); display:flex; gap:10px; flex-wrap:wrap; align-items:center; }
.sa-hero b { font-size: 18px; margin-right: 8px; }
.sa-pill { padding: 5px 12px; border-radius: 999px; font-size: 13px;
  background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.12); }
.sa-pill i { color:#22D3EE; font-style: normal; font-weight: 700; }
#MainMenu, footer { visibility: hidden; }
</style>
"""


def appliquer() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="sa-hero"><b>📊 sentiment-app</b>'
        '<span class="sa-pill">Analyse de sentiment · <i>TP3–TP6</i></span>'
        '<span class="sa-pill">Assistant RAG local · <i>TP7</i></span>'
        '<span class="sa-pill">Docker · <i>TP6</i></span>'
        '<span class="sa-pill">Pipeline Kubeflow · <i>TP8</i></span></div>',
        unsafe_allow_html=True,
    )
