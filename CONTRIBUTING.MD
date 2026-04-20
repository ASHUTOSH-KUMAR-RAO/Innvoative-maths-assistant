
# Contributing to Innovative Maths & Data Search Assistant

Thank you for your interest in contributing! 🎉
This guide will help you get started quickly.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [How to Contribute](#how-to-contribute)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Coding Standards](#coding-standards)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

---

## Code of Conduct

Be respectful, inclusive, and constructive. Any form of harassment or toxic behaviour will not be tolerated.

---

## Getting Started

### 1. Fork & Clone

```bash
git clone https://github.com/yourusername/maths-assistants.git
cd maths-assistants
```

### 2. Create Conda Environment

```bash
conda create -n maths-assistant python=3.11 -y
conda activate maths-assistant
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

```bash
cp .env.example .env
# Add your GROQ_API_KEY in .env
```

### 4. Run the App

```bash
streamlit run app.py
```

---

## Project Structure

```
maths-assistants/
├── app.py                  # Main Streamlit entry point
├── config/settings.py      # Central configuration
├── rag/                    # RAG pipeline (ingest, chunk, embed, retrieve)
├── math_engine/            # SymPy-based math solver
├── data_engine/            # Pandas analyser + Plotly visualiser
├── suggestions/            # Auto-suggestion engine
├── ui/                     # Streamlit UI components
├── utils/                  # Helpers, session management, export
├── assets/style.css        # Custom dark theme CSS
├── vectordb/               # ChromaDB persistent storage
├── uploads/                # Temporary uploaded files
└── exports/                # Exported chat and data files
```

---

## How to Contribute

### Option A — Fix a Bug

1. Check [Issues](https://github.com/yourusername/maths-assistants/issues) for existing bug reports
2. Comment on the issue to claim it
3. Create a branch: `git checkout -b fix/your-bug-name`
4. Fix it, test it, push it

### Option B — Add a Feature

1. Open a Feature Request issue first and discuss it
2. Once approved, create a branch: `git checkout -b feat/your-feature-name`
3. Implement and test your feature
4. Submit a Pull Request

### Option C — Improve Docs

Typos, unclear instructions, missing examples — all welcome!
Branch: `git checkout -b docs/what-you-improved`

---

## Pull Request Guidelines

- Keep PRs focused — one feature or fix per PR
- Write a clear PR title: `fix: resolve chromadb version conflict` or `feat: add PDF export`
- Reference the related issue: `Closes #42`
- Make sure the app runs without errors before submitting
- Add comments to complex code sections

### Commit Message Format

```
type: short description

Examples:
feat: add Wikipedia loader to sidebar
fix: resolve LanguageModelInput import error
docs: update README with deployment steps
refactor: simplify RAG chain pipeline
chore: pin torch==2.1.0 for compatibility
```

---

## Coding Standards

- **Python version:** 3.11+
- **Formatter:** Use `black` — `pip install black && black .`
- **Linter:** Use `flake8` — `pip install flake8 && flake8 .`
- **Type hints:** Encouraged for all new functions
- **Docstrings:** Add for all public functions and classes

```python
# Good example
def get_embeddings(model_name: str = "all-MiniLM-L6-v2") -> HuggingFaceEmbeddings:
    """
    Load and return HuggingFace embeddings model.

    Args:
        model_name: HuggingFace model identifier

    Returns:
        HuggingFaceEmbeddings instance
    """
```

---

## Reporting Bugs

Open a GitHub Issue with:

- **Title:** Short, clear description
- **Steps to reproduce:** Numbered list
- **Expected behaviour:** What should happen
- **Actual behaviour:** What actually happens
- **Environment:** OS, Python version, key package versions
- **Error logs:** Paste the full traceback

---

## Suggesting Features

Open a GitHub Issue with the `enhancement` label and describe:

- What problem it solves
- How you imagine it working
- Any alternatives you considered

---

## Questions?

Open a Discussion on GitHub or reach out via Issues. Happy contributing! 🚀
