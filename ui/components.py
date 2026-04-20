# ui/components.py
# Reusable UI components used across multiple pages

import streamlit as st
from typing import List, Dict


def render_chat_message(role: str, content: str):
    """Render a styled chat message bubble."""
    icon = "🧑‍💻" if role == "user" else "🤖"
    css_class = "user" if role == "user" else "assistant"
    label = "You" if role == "user" else "Assistant"

    st.markdown(f"""
    <div class="chat-message {css_class}">
        <div class="message-role {css_class}">{icon} {label}</div>
        <div>{content}</div>
    </div>
    """, unsafe_allow_html=True)


def render_suggestion_chips(suggestions: List[str], key_prefix: str = "sugg"):
    """
    Render clickable suggestion chips below the input box.
    Returns the selected suggestion string or None.
    """
    if not suggestions:
        return None

    st.markdown('<div class="suggestions-container">', unsafe_allow_html=True)
    cols = st.columns(min(len(suggestions), 3))

    for i, suggestion in enumerate(suggestions[:6]):
        with cols[i % 3]:
            if st.button(
                f"💡 {suggestion[:45]}{'...' if len(suggestion) > 45 else ''}",
                key=f"{key_prefix}_{i}",
                use_container_width=True,
            ):
                return suggestion

    st.markdown('</div>', unsafe_allow_html=True)
    return None


def render_source_citations(source_docs: List):
    """Render source document citations below an assistant response."""
    if not source_docs:
        return
    with st.expander("📚 View Sources", expanded=False):
        for i, doc in enumerate(source_docs, 1):
            metadata = doc.metadata
            source = metadata.get("source", "Unknown")
            page = metadata.get("page", None)
            st.markdown(f"""
            <div class="source-box">
                <strong>Source {i}:</strong> {source}
                {"— Page " + str(page + 1) if page is not None else ""}
            </div>
            """, unsafe_allow_html=True)
            with st.expander(f"Preview Source {i}", expanded=False):
                st.write(doc.page_content[:300] + "...")


def render_metric_cards(metrics: Dict[str, str]):
    """Render a row of metric cards."""
    cols = st.columns(len(metrics))
    for col, (label, value) in zip(cols, metrics.items()):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


def render_app_header():
    """Render the animated app title header."""
    st.markdown("""
    <div class="app-header">
        <h1 class="app-title">🧮 Innovative Maths & Data Search Assistant</h1>
        <p class="app-subtitle">Powered by LangChain · Groq · ChromaDB · SymPy</p>
    </div>
    """, unsafe_allow_html=True)


def render_empty_state(icon: str, message: str, hint: str = ""):
    """Render an empty state placeholder."""
    st.markdown(f"""
    <div style="text-align:center; padding: 3rem; color: #8892b0;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">{icon}</div>
        <div style="font-size: 1.1rem; font-weight: 600; color: #a0aec0;">{message}</div>
        {"<div style='font-size:0.85rem; margin-top:0.5rem;'>" + hint + "</div>" if hint else ""}
    </div>
    """, unsafe_allow_html=True)
