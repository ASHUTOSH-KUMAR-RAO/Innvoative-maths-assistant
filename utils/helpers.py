# utils/helpers.py
# Common utility functions used across the entire application

import os
import re
import hashlib
from pathlib import Path
from typing import List


def save_uploaded_file(uploaded_file, upload_dir: str = "./uploads") -> str:
    """
    Save a Streamlit uploaded file to disk and return its path.
    Creates the upload directory if it doesn't exist.
    """
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    print(f"[INFO] File saved: {file_path}")
    return file_path


def get_file_hash(file_path: str) -> str:
    """Generate MD5 hash of a file to detect duplicates."""
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def format_file_size(size_bytes: int) -> str:
    """Convert file size in bytes to a human-readable string."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.1f} MB"
    return f"{size_bytes / (1024 ** 3):.1f} GB"


def clean_text(text: str) -> str:
    """Remove excessive whitespace and special characters from text."""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)\[\]]', '', text)
    return text.strip()


def truncate_text(text: str, max_length: int = 200) -> str:
    """Truncate text to a maximum length with ellipsis."""
    return text[:max_length] + "..." if len(text) > max_length else text


def get_file_extension(file_name: str) -> str:
    """Return the lowercase file extension."""
    return Path(file_name).suffix.lower()


def is_valid_url(url: str) -> bool:
    """Basic URL validation check."""
    pattern = re.compile(
        r'^(https?://)'
        r'([a-zA-Z0-9.-]+)'
        r'(\.[a-zA-Z]{2,})'
        r'(:[0-9]{1,5})?'
        r'(/.*)?$'
    )
    return bool(pattern.match(url))


def format_source_citation(source_doc) -> str:
    """Format a LangChain source document into a readable citation."""
    metadata = source_doc.metadata
    source = metadata.get("source", "Unknown")
    page = metadata.get("page", None)
    citation = f"📄 **Source:** `{os.path.basename(source)}`"
    if page is not None:
        citation += f" — Page {page + 1}"
    return citation
