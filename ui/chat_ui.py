# ui/chat_ui.py
# Chat interface tab — main conversational RAG assistant

import streamlit as st
from typing import Optional

from rag.chain import RAGChain
from rag.retriever import VectorRetriever
from suggestions.auto_suggest import AutoSuggester
from ui.components import (
    render_chat_message, render_suggestion_chips,
    render_source_citations, render_empty_state
)
from utils.session import add_message, add_query_to_history
from utils.export import export_chat_to_txt, export_chat_to_json


def render_chat_tab(retriever: VectorRetriever):
    """Render the full Chat tab UI with RAG-powered conversation."""

    # ── Rebuild RAG chain if model settings changed ──────────
    model = st.session_state.get("selected_model", "llama3-70b-8192")
    temp = st.session_state.get("temperature", 0.5)

    if st.session_state.get("rag_chain") is None and st.session_state.get("documents_loaded"):
        st.session_state.rag_chain = RAGChain(retriever, model_name=model, temperature=temp)

    # ── Chat History Display ──────────────────────────────────
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
            render_empty_state(
                "💬",
                "Start a conversation!",
                "Upload documents in the sidebar, then ask anything."
            )
        else:
            for msg in st.session_state.chat_history:
                render_chat_message(msg["role"], msg["content"])

    # ── Auto Suggestions ──────────────────────────────────────
    suggester = AutoSuggester()
    suggestions = suggester.get_suggestions(
        has_documents=st.session_state.get("documents_loaded", False),
        has_data=st.session_state.get("data_loaded", False),
        session_history=st.session_state.get("query_history", []),
    )

    selected_suggestion = render_suggestion_chips(suggestions, key_prefix="chat_sugg")

    # ── Input Area ────────────────────────────────────────────
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        with col1:
            user_input = st.text_input(
                label="Ask anything",
                value=selected_suggestion or "",
                placeholder="Ask a question about your documents, maths, or data...",
                label_visibility="collapsed",
            )
        with col2:
            submitted = st.form_submit_button("Send 🚀", use_container_width=True)

    # ── Process Query ─────────────────────────────────────────
    if submitted and user_input.strip():
        query = user_input.strip()
        add_message("user", query)
        add_query_to_history(query)

        with st.spinner("Thinking..."):
            if not st.session_state.get("documents_loaded"):
                response = "Please upload documents first using the sidebar to enable document search."
                sources = []
            else:
                if st.session_state.rag_chain is None:
                    st.session_state.rag_chain = RAGChain(
                        retriever, model_name=model, temperature=temp
                    )
                result = st.session_state.rag_chain.query(query)
                response = result.get("answer", "No response generated.")
                sources = result.get("source_documents", [])

        add_message("assistant", response)
        st.rerun()

    # ── Export Controls ───────────────────────────────────────
    if st.session_state.chat_history:
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Export as TXT", use_container_width=True):
                path = export_chat_to_txt(st.session_state.chat_history)
                st.success(f"Saved to `{path}`")
        with col2:
            if st.button("📥 Export as JSON", use_container_width=True):
                path = export_chat_to_json(st.session_state.chat_history)
                st.success(f"Saved to `{path}`")
