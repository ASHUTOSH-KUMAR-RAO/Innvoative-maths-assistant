# utils/session.py
# Manages Streamlit session state across the application

import streamlit as st
from typing import List, Dict, Any


def init_session_state():
    """
    Initialise all required session state variables on first load.
    Prevents KeyError when accessing state variables.
    """
    defaults = {
        # Chat history: list of {"role": "user"/"assistant", "content": "..."}
        "chat_history":         [],
        # Raw list of user query strings for suggestion engine
        "query_history":        [],
        # List of processed file paths already ingested into ChromaDB
        "processed_files":      [],
        # Whether documents have been loaded into vector store
        "documents_loaded":     False,
        # Currently loaded dataframe (for data analysis tab)
        "dataframe":            None,
        # Name of the currently loaded data file
        "data_file_name":       "",
        # Whether a data file is loaded
        "data_loaded":          False,
        # Selected Groq model
        "selected_model":       "llama3-70b-8192",
        # LLM temperature setting
        "temperature":          0.5,
        # Number of RAG results to retrieve
        "top_k":                5,
        # RAG chain instance (rebuilt when model/docs change)
        "rag_chain":            None,
        # Vector retriever instance
        "retriever":            None,
        # Active tab index
        "active_tab":           "💬 Chat",
        # Export file paths for download
        "export_files":         [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def add_message(role: str, content: str):
    """Add a message to chat history."""
    st.session_state.chat_history.append({"role": role, "content": content})


def add_query_to_history(query: str):
    """Track user queries for the suggestion engine."""
    st.session_state.query_history.append(query)
    # Keep only last 50 queries
    if len(st.session_state.query_history) > 50:
        st.session_state.query_history = st.session_state.query_history[-50:]


def clear_chat():
    """Clear chat history and reset the RAG memory."""
    st.session_state.chat_history = []
    if st.session_state.rag_chain:
        st.session_state.rag_chain.clear_memory()


def reset_session():
    """Full session reset — clears all data, chat, and loaded files."""
    keys_to_reset = [
        "chat_history", "query_history", "processed_files",
        "documents_loaded", "dataframe", "data_file_name",
        "data_loaded", "rag_chain", "retriever", "export_files"
    ]
    for key in keys_to_reset:
        if key in st.session_state:
            del st.session_state[key]
    init_session_state()


def mark_file_processed(file_path: str):
    """Record that a file has been ingested into ChromaDB."""
    if file_path not in st.session_state.processed_files:
        st.session_state.processed_files.append(file_path)
    st.session_state.documents_loaded = True


def is_file_processed(file_path: str) -> bool:
    """Check if a file has already been ingested."""
    return file_path in st.session_state.processed_files
