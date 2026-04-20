# rag/chain.py
# Builds the LangChain RAG chain for question answering over documents

from typing import Optional, Dict, Any
from langchain_groq import ChatGroq
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

from rag.retriever import VectorRetriever
from config.settings import (
    GROQ_API_KEY,
    DEFAULT_MODEL,
    DEFAULT_TEMPERATURE,
    DEFAULT_MAX_TOKENS,
)


# Custom prompt template for the RAG assistant
RAG_PROMPT_TEMPLATE = """
You are an Innovative Maths and Data Search Assistant. You are highly knowledgeable
in mathematics, data analysis, and general research.

Use the following retrieved context to answer the user's question accurately.
If the answer is not found in the context, say so clearly but still try to help
using your general knowledge.

Always cite the source when possible (e.g., "Based on page 3 of your document...").
Be concise, clear, and structured in your responses.

Context:
{context}

Chat History:
{chat_history}

Question: {question}

Answer:
"""


class RAGChain:
    """
    Conversational RAG chain that retrieves relevant document chunks
    and generates answers using Groq LLM with memory.
    """

    def __init__(
        self,
        retriever: VectorRetriever,
        model_name: str = DEFAULT_MODEL,
        temperature: float = DEFAULT_TEMPERATURE,
    ):
        self.retriever = retriever
        self.model_name = model_name
        self.temperature = temperature
        self.chain: Optional[ConversationalRetrievalChain] = None
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer",
        )
        self._build_chain()

    def _build_chain(self):
        """Initialize the Groq LLM and build the conversational retrieval chain."""
        try:
            llm = ChatGroq(
                api_key=GROQ_API_KEY,
                model_name=self.model_name,
                temperature=self.temperature,
                max_tokens=DEFAULT_MAX_TOKENS,
            )

            langchain_retriever = self.retriever.get_retriever()
            if langchain_retriever is None:
                print("[WARNING] Retriever not ready — no documents loaded yet")
                return

            prompt = PromptTemplate(
                input_variables=["context", "chat_history", "question"],
                template=RAG_PROMPT_TEMPLATE,
            )

            self.chain = ConversationalRetrievalChain.from_llm(
                llm=llm,
                retriever=langchain_retriever,
                memory=self.memory,
                return_source_documents=True,
                combine_docs_chain_kwargs={"prompt": prompt},
            )
            print(f"[INFO] RAG chain built successfully with model: {self.model_name}")
        except Exception as e:
            print(f"[ERROR] Failed to build RAG chain: {e}")

    def query(self, question: str) -> Dict[str, Any]:
        """
        Run a question through the RAG chain.
        Returns the answer and source documents.
        """
        if self.chain is None:
            return {
                "answer": "Please upload documents first before asking questions.",
                "source_documents": [],
            }
        try:
            response = self.chain({"question": question})
            return {
                "answer": response.get("answer", "No answer generated."),
                "source_documents": response.get("source_documents", []),
            }
        except Exception as e:
            print(f"[ERROR] Query failed: {e}")
            return {"answer": f"Error: {str(e)}", "source_documents": []}

    def rebuild_chain(self, model_name: str = None, temperature: float = None):
        """Rebuild the chain with updated model or temperature settings."""
        if model_name:
            self.model_name = model_name
        if temperature is not None:
            self.temperature = temperature
        self.memory.clear()
        self._build_chain()

    def clear_memory(self):
        """Clear the conversation history/memory."""
        self.memory.clear()
        print("[INFO] Conversation memory cleared")
