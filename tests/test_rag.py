# tests/test_rag.py
# Unit tests for RAG pipeline — ingestion, chunking, retriever

import os
import pytest
import tempfile
from rag.ingestion import DocumentIngestion
from rag.chunking import DocumentChunker
from langchain.schema import Document


class TestDocumentIngestion:

    def setup_method(self):
        self.ingestion = DocumentIngestion()

    def test_load_txt_file(self):
        # Create a temporary txt file and test loading
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as f:
            f.write("This is a test document about mathematics and calculus.")
            temp_path = f.name

        docs = self.ingestion.load_txt(temp_path)
        assert len(docs) > 0
        assert "mathematics" in docs[0].page_content
        os.unlink(temp_path)

    def test_load_json_file(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False, encoding="utf-8"
        ) as f:
            f.write('{"topic": "algebra", "content": "Linear equations"}')
            temp_path = f.name

        docs = self.ingestion.load_json(temp_path)
        assert len(docs) > 0
        os.unlink(temp_path)

    def test_unsupported_format(self):
        docs = self.ingestion.load_file("test.unsupported")
        assert docs == []

    def test_load_multiple_files(self):
        paths = []
        for i in range(3):
            with tempfile.NamedTemporaryFile(
                mode="w", suffix=".txt", delete=False, encoding="utf-8"
            ) as f:
                f.write(f"Test document number {i}")
                paths.append(f.name)

        docs = self.ingestion.load_multiple_files(paths)
        assert len(docs) == 3

        for p in paths:
            os.unlink(p)


class TestDocumentChunker:

    def setup_method(self):
        self.chunker = DocumentChunker(chunk_size=100, chunk_overlap=20)

    def test_split_documents(self):
        docs = [Document(page_content="word " * 200, metadata={"source": "test"})]
        chunks = self.chunker.split_documents(docs)
        assert len(chunks) > 1

    def test_chunk_size_respected(self):
        docs = [Document(page_content="word " * 200, metadata={})]
        chunks = self.chunker.split_documents(docs)
        for chunk in chunks:
            assert len(chunk.page_content) <= 150  # with some tolerance

    def test_split_text(self):
        text = "sentence. " * 100
        parts = self.chunker.split_text(text)
        assert len(parts) > 1

    def test_empty_document(self):
        docs = [Document(page_content="", metadata={})]
        chunks = self.chunker.split_documents(docs)
        assert isinstance(chunks, list)
