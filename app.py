# app.py
# Main Streamlit application entry point for Maths & Data Search Assistant

import streamlit as st

# ── Page Configuration (must be first Streamlit call) ────────
st.set_page_config(
    page_title="Innovative Maths & Data Search Assistant",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Custom CSS ───────────────────────────────────────────
def load_css():
    with open("assets/style.css", "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ── Imports ───────────────────────────────────────────────────
from utils.session import init_session_state
from rag.retriever import VectorRetriever
from ui.components import render_app_header
from ui.sidebar import render_sidebar
from ui.chat_ui import render_chat_tab
from ui.math_ui import render_math_tab
from ui.data_ui import render_data_tab

# ── Initialise Session ────────────────────────────────────────
init_session_state()

# ── Initialise Vector Retriever ───────────────────────────────
@st.cache_resource
def get_retriever():
    """Cached retriever — initialised once per session."""
    return VectorRetriever()

retriever = get_retriever()

# ── Render Header ─────────────────────────────────────────────
render_app_header()

# ── Render Sidebar (file upload + settings) ───────────────────
newly_processed = render_sidebar(retriever)

# Rebuild RAG chain if new documents were just processed
if newly_processed and st.session_state.get("rag_chain"):
    st.session_state.rag_chain.rebuild_chain()

# ── Main Tabs ─────────────────────────────────────────────────
chat_tab, math_tab, data_tab = st.tabs([
    "💬 Chat Assistant",
    "🧮 Maths Solver",
    "📊 Data Analyser",
])

with chat_tab:
    render_chat_tab(retriever)

with math_tab:
    render_math_tab()

with data_tab:
    render_data_tab()
