# rag/embeddings.py
# Initializes HuggingFace embedding model for vector generation

# rag/embeddings.py
from langchain_huggingface import HuggingFaceEmbeddings
from config.settings import EMBEDDING_MODEL


def get_embeddings() -> HuggingFaceEmbeddings:
    """Load HuggingFace embedding model."""
    print(f"[INFO] Loading embedding model: {EMBEDDING_MODEL}")
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    return embeddings
