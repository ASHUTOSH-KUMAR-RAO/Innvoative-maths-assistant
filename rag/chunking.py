# rag/chunking.py
# Splits large documents into smaller chunks for vector storage

from typing import List
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter


class DocumentChunker:
    """
    Splits documents into overlapping chunks for better RAG retrieval.
    Uses RecursiveCharacterTextSplitter for intelligent splitting.
    """

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Args:
            chunk_size: Maximum number of characters per chunk
            chunk_overlap: Number of overlapping characters between chunks
        """
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""],
        )

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split a list of documents into smaller chunks."""
        chunks = self.splitter.split_documents(documents)
        print(f"[INFO] Split {len(documents)} documents into {len(chunks)} chunks")
        return chunks

    def split_text(self, text: str) -> List[str]:
        """Split a raw string into chunks (used for direct text input)."""
        return self.splitter.split_text(text)
