# rag/ingestion.py
# Handles loading and processing of all supported file formats

import os
import json
import pandas as pd
from pathlib import Path
from typing import List, Optional

from langchain.schema import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    CSVLoader,
    TextLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader,
    WebBaseLoader,
    WikipediaLoader,
)


class DocumentIngestion:
    """
    Handles ingestion of multiple file formats into LangChain Documents.
    Supported: PDF, CSV, Excel, DOCX, TXT, JSON, Web URL, Wikipedia
    """

    def __init__(self, upload_dir: str = "./uploads"):
        self.upload_dir = upload_dir
        os.makedirs(upload_dir, exist_ok=True)

    def load_pdf(self, file_path: str) -> List[Document]:
        """Load and extract text from PDF files."""
        try:
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            print(f"[INFO] Loaded {len(documents)} pages from PDF: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load PDF: {e}")
            return []

    def load_csv(self, file_path: str) -> List[Document]:
        """Load and extract content from CSV files."""
        try:
            loader = CSVLoader(file_path=file_path)
            documents = loader.load()
            print(f"[INFO] Loaded {len(documents)} rows from CSV: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load CSV: {e}")
            return []

    def load_excel(self, file_path: str) -> List[Document]:
        """Load and extract content from Excel (.xlsx/.xls) files."""
        try:
            loader = UnstructuredExcelLoader(file_path)
            documents = loader.load()
            print(f"[INFO] Loaded Excel file: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load Excel: {e}")
            return []

    def load_docx(self, file_path: str) -> List[Document]:
        """Load and extract content from Word (.docx) files."""
        try:
            loader = Docx2txtLoader(file_path)
            documents = loader.load()
            print(f"[INFO] Loaded DOCX file: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load DOCX: {e}")
            return []

    def load_txt(self, file_path: str) -> List[Document]:
        """Load plain text (.txt) files."""
        try:
            loader = TextLoader(file_path, encoding="utf-8")
            documents = loader.load()
            print(f"[INFO] Loaded TXT file: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load TXT: {e}")
            return []

    def load_json(self, file_path: str) -> List[Document]:
        """Load and convert JSON files into Documents."""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            content = json.dumps(data, indent=2)
            documents = [Document(page_content=content, metadata={"source": file_path})]
            print(f"[INFO] Loaded JSON file: {file_path}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load JSON: {e}")
            return []

    def load_web_url(self, url: str) -> List[Document]:
        """Scrape and load content from a web URL."""
        try:
            loader = WebBaseLoader(url)
            documents = loader.load()
            print(f"[INFO] Loaded web URL: {url}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load URL: {e}")
            return []

    def load_wikipedia(self, query: str, lang: str = "en") -> List[Document]:
        """Fetch Wikipedia articles based on a search query."""
        try:
            loader = WikipediaLoader(query=query, lang=lang, load_max_docs=2)
            documents = loader.load()
            print(f"[INFO] Loaded Wikipedia articles for query: {query}")
            return documents
        except Exception as e:
            print(f"[ERROR] Failed to load Wikipedia: {e}")
            return []

    def load_file(self, file_path: str) -> List[Document]:
        """
        Auto-detect file type and load accordingly.
        Routes to the correct loader based on file extension.
        """
        ext = Path(file_path).suffix.lower()
        loaders = {
            ".pdf":  self.load_pdf,
            ".csv":  self.load_csv,
            ".xlsx": self.load_excel,
            ".xls":  self.load_excel,
            ".docx": self.load_docx,
            ".txt":  self.load_txt,
            ".json": self.load_json,
        }
        loader_fn = loaders.get(ext)
        if loader_fn:
            return loader_fn(file_path)
        else:
            print(f"[WARNING] Unsupported file format: {ext}")
            return []

    def load_multiple_files(self, file_paths: List[str]) -> List[Document]:
        """Load multiple files and combine all documents into one list."""
        all_documents = []
        for path in file_paths:
            docs = self.load_file(path)
            all_documents.extend(docs)
        print(f"[INFO] Total documents loaded: {len(all_documents)}")
        return all_documents
