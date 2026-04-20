# ui/sidebar.py
# Sidebar component: file upload, settings, session controls

import os
import streamlit as st
from typing import List

from config.settings import AVAILABLE_MODELS, ALLOWED_EXTENSIONS
from utils.helpers import save_uploaded_file, format_file_size
from utils.session import (
    mark_file_processed, is_file_processed,
    clear_chat, reset_session
)
from rag.ingestion import DocumentIngestion
from rag.chunking import DocumentChunker
from rag.retriever import VectorRetriever


def render_sidebar(retriever: VectorRetriever) -> List[str]:
    """
    Render the full sidebar with file upload, settings, and controls.
    Returns a list of newly processed file paths.
    """
    newly_processed = []

    with st.sidebar:
        st.markdown("### 📁 Upload Documents")

        # ── File Upload ──────────────────────────────────────
        uploaded_files = st.file_uploader(
            label="Upload files (PDF, CSV, DOCX, XLSX, TXT, JSON)",
            type=["pdf", "csv", "xlsx", "xls", "docx", "txt", "json"],
            accept_multiple_files=True,
            help="Upload documents to search and query using AI",
        )

        if uploaded_files:
            ingestion = DocumentIngestion()
            chunker = DocumentChunker(
                chunk_size=st.session_state.get("chunk_size", 1000),
                chunk_overlap=200,
            )

            for file in uploaded_files:
                file_path = save_uploaded_file(file)

                if not is_file_processed(file_path):
                    with st.spinner(f"Processing {file.name}..."):
                        docs = ingestion.load_file(file_path)
                        if docs:
                            chunks = chunker.split_documents(docs)
                            success = retriever.add_documents(chunks)
                            if success:
                                mark_file_processed(file_path)
                                newly_processed.append(file_path)
                                st.success(f"✅ {file.name} processed!")
                            else:
                                st.error(f"❌ Failed to process {file.name}")
                        else:
                            st.warning(f"⚠️ Could not extract text from {file.name}")
                else:
                    st.info(f"ℹ️ {file.name} already loaded")

        # ── Web URL Input ────────────────────────────────────
        st.markdown("### 🌐 Load from Web URL")
        url_input = st.text_input("Paste a URL to load", placeholder="https://example.com/article")
        if st.button("Load URL", use_container_width=True) and url_input:
            ingestion = DocumentIngestion()
            chunker = DocumentChunker()
            with st.spinner("Fetching URL..."):
                docs = ingestion.load_web_url(url_input)
                if docs:
                    chunks = chunker.split_documents(docs)
                    retriever.add_documents(chunks)
                    st.success("✅ URL content loaded!")
                else:
                    st.error("❌ Could not fetch URL content")

        # ── Wikipedia Search ─────────────────────────────────
        st.markdown("### 📖 Wikipedia Search")
        wiki_query = st.text_input("Search Wikipedia", placeholder="e.g. Calculus")
        if st.button("Load Wikipedia", use_container_width=True) and wiki_query:
            ingestion = DocumentIngestion()
            chunker = DocumentChunker()
            with st.spinner("Fetching Wikipedia..."):
                docs = ingestion.load_wikipedia(wiki_query)
                if docs:
                    chunks = chunker.split_documents(docs)
                    retriever.add_documents(chunks)
                    st.success(f"✅ Wikipedia: '{wiki_query}' loaded!")
                else:
                    st.error("❌ No Wikipedia results found")

        # ── Document Stats ───────────────────────────────────
        doc_count = retriever.get_document_count()
        if doc_count > 0:
            st.markdown("### 📊 Document Stats")
            st.metric("Chunks in Vector DB", doc_count)
            files = st.session_state.get("processed_files", [])
            st.metric("Files Processed", len(files))

# ── Settings ─────────────────────────────────────────
        st.markdown("---")
        st.markdown("### ⚙️ Settings")

        selected = st.session_state.get("selected_model", AVAILABLE_MODELS[0])
        safe_index = AVAILABLE_MODELS.index(selected) if selected in AVAILABLE_MODELS else 0

        st.session_state.selected_model = st.selectbox(
            "LLM Model",
            AVAILABLE_MODELS,
            index=safe_index,
        )

        st.session_state.temperature = st.slider(
            "Temperature", min_value=0.0, max_value=1.0,
            value=st.session_state.get("temperature", 0.5), step=0.1,
            help="Higher = more creative, Lower = more precise",
        )

        st.session_state.top_k = st.slider(
            "RAG Top-K Results", min_value=1, max_value=10,
            value=st.session_state.get("top_k", 5), step=1,
            help="Number of document chunks to retrieve",
        )
        # ── Controls ─────────────────────────────────────────
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                clear_chat()
                st.rerun()
        with col2:
            if st.button("🔄 Reset All", use_container_width=True):
                retriever.reset_store()
                reset_session()
                st.rerun()

    return newly_processed
