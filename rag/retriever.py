# rag/retriever.py
# Manages ChromaDB vector store — add, retrieve, reset documents
# rag/retriever.py — sirf import line change karo

from langchain_chroma import Chroma
from typing import List, Optional
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from rag.embeddings import get_embeddings
from config.settings import VECTORDB_PATH, COLLECTION_NAME, TOP_K_RESULTS


class VectorRetriever:
    """
    Manages the ChromaDB vector store for document storage and retrieval.
    Supports adding documents, similarity search, and resetting the store.
    """

    def __init__(self):
        self.embeddings = get_embeddings()
        self.vectorstore: Optional[Chroma] = None
        self._load_existing_store()

    def _load_existing_store(self):
        """Load an existing ChromaDB store if it exists."""
        try:
            self.vectorstore = Chroma(
                collection_name=COLLECTION_NAME,
                embedding_function=self.embeddings,
                persist_directory=VECTORDB_PATH,
            )
            count = self.vectorstore._collection.count()
            print(f"[INFO] Loaded existing ChromaDB store with {count} documents")
        except Exception as e:
            print(f"[INFO] No existing store found, will create on first upload: {e}")
            self.vectorstore = None

    def add_documents(self, documents: List[Document]) -> bool:
        """
        Add new documents to the ChromaDB vector store.
        Creates a new store if one doesn't exist.
        """
        try:
            if self.vectorstore is None:
                # Create a new vector store
                self.vectorstore = Chroma.from_documents(
                    documents=documents,
                    embedding=self.embeddings,
                    collection_name=COLLECTION_NAME,
                    persist_directory=VECTORDB_PATH,
                )
            else:
                # Add to existing store
                self.vectorstore.add_documents(documents)

            self.vectorstore.persist()
            print(f"[INFO] Successfully added {len(documents)} chunks to ChromaDB")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to add documents: {e}")
            return False

    def similarity_search(self, query: str, k: int = TOP_K_RESULTS) -> List[Document]:
        """
        Perform semantic similarity search against stored documents.
        Returns top-k most relevant document chunks.
        """
        if self.vectorstore is None:
            print("[WARNING] No documents in vector store yet")
            return []
        try:
            results = self.vectorstore.similarity_search(query, k=k)
            print(f"[INFO] Found {len(results)} relevant chunks for query")
            return results
        except Exception as e:
            print(f"[ERROR] Similarity search failed: {e}")
            return []

    def similarity_search_with_score(self, query: str, k: int = TOP_K_RESULTS):
        """Return search results along with relevance scores."""
        if self.vectorstore is None:
            return []
        try:
            return self.vectorstore.similarity_search_with_score(query, k=k)
        except Exception as e:
            print(f"[ERROR] Scored search failed: {e}")
            return []

    def get_retriever(self, k: int = TOP_K_RESULTS):
        """Return a LangChain-compatible retriever object for use in chains."""
        if self.vectorstore is None:
            return None
        return self.vectorstore.as_retriever(search_kwargs={"k": k})

    def reset_store(self):
        """Delete all documents from the vector store and reset it."""
        try:
            if self.vectorstore:
                self.vectorstore.delete_collection()
                self.vectorstore = None
            print("[INFO] Vector store reset successfully")
        except Exception as e:
            print(f"[ERROR] Failed to reset store: {e}")

    def get_document_count(self) -> int:
        """Return the total number of stored document chunks."""
        if self.vectorstore is None:
            return 0
        return self.vectorstore._collection.count()
