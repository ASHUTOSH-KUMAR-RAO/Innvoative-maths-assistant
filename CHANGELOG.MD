# Changelog

All notable changes to **Innovative Maths & Data Search Assistant** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned
- Multi-language support
- Cloud deployment on Streamlit Cloud
- User authentication and session persistence
- Advanced chart export (PNG, PDF)

---

## [1.0.0] - 2026-04-20

### Added
- **Chat Assistant** — RAG-powered Q&A over uploaded documents with source citations
- **Maths Solver** — SymPy-based engine supporting equation solving, derivatives, integrals, matrix ops, and statistics
- **Data Analyser** — Auto-profiling of CSV/Excel datasets with natural language query support and interactive Plotly charts
- **Multi-Format Document Ingestion** — Support for PDF, CSV, Excel, DOCX, TXT, and JSON uploads
- **ChromaDB Vector Store** — Local persistent semantic search using HuggingFace `all-MiniLM-L6-v2` embeddings
- **Groq LLM Integration** — Support for `llama3-70b-8192`, `mixtral-8x7b`, and `gemma2` models
- **Web & Wikipedia Loader** — Load content directly from any URL or Wikipedia article via sidebar
- **Auto Suggestions** — Smart query chips based on document context and conversation history
- **Chat Memory** — Conversational history with follow-up question support
- **Export** — Chat export as TXT/JSON, data export as CSV
- **Custom Dark Theme** — Streamlit UI with custom CSS dark theme

### Tech Stack Established
- LangChain `0.3.14` + LangChain Community `0.3.14`
- LangChain Groq `0.2.3` + LangChain HuggingFace `0.1.2`
- ChromaDB `0.6.3` + LangChain Chroma `0.2.2`
- Streamlit `1.42.0`
- SymPy `1.13.3`, Pandas `2.2.3`, Plotly `5.24.1`

---

## [0.2.0] - Initial Beta

### Added
- Basic Streamlit UI scaffold
- Initial LangChain RAG pipeline
- ChromaDB integration for vector storage
- SymPy math engine prototype

### Fixed
- `NameError: Document not defined` — added missing LangChain imports
- `ImportError: LanguageModelInput` — resolved LangChain version mismatch
- `AttributeError: register_pytree_node` — pinned compatible `torch` + `transformers` versions
- ChromaDB dependency conflict — aligned `chromadb==0.6.3` with `langchain-chroma==0.2.2`

---

## [0.1.0] - Project Init

### Added
- Project structure created
- Conda environment setup with Python 3.11
- Initial `requirements.txt`
- `.env` support via `python-dotenv`
