# suggestions/context_suggest.py
# Generates suggestions based on uploaded document content

from typing import List


class ContextSuggester:
    """
    Generates smart question suggestions based on uploaded document content.
    Analyses document keywords and creates relevant follow-up questions.
    """

    # Keyword-to-suggestion mapping for automatic topic detection
    TOPIC_SUGGESTIONS = {
        "calculus": [
            "Explain the fundamental theorem of calculus",
            "What is the chain rule in differentiation?",
            "Find the integral of the given function",
        ],
        "algebra": [
            "Solve the algebraic equations in the document",
            "What are the key formulas mentioned?",
            "Explain the algebraic concepts covered",
        ],
        "statistics": [
            "Summarise the statistical findings",
            "What are the key statistical measures used?",
            "Explain the data distribution described",
        ],
        "matrix": [
            "Find the determinant of the matrices shown",
            "Explain matrix multiplication steps",
            "What are the eigenvalues of the matrix?",
        ],
        "data": [
            "What insights can be drawn from this data?",
            "Summarise the key data points",
            "What trends are visible in the data?",
        ],
        "machine learning": [
            "What ML algorithms are discussed?",
            "Explain the model evaluation metrics",
            "Summarise the training methodology",
        ],
    }

    def __init__(self):
        self.document_keywords: List[str] = []

    def update_document_keywords(self, text: str):
        """Extract and store keywords from document text for suggestion generation."""
        text_lower = text.lower()
        self.document_keywords = [
            topic for topic in self.TOPIC_SUGGESTIONS.keys()
            if topic in text_lower
        ]

    def get_document_suggestions(self, partial_input: str = "") -> List[str]:
        """
        Return suggestions based on detected document topics.
        Filters by partial input if provided.
        """
        suggestions = []

        for keyword in self.document_keywords:
            topic_suggestions = self.TOPIC_SUGGESTIONS.get(keyword, [])
            suggestions.extend(topic_suggestions)

        # Fallback general document suggestions
        if not suggestions:
            suggestions = [
                "Summarise the key points of this document",
                "What are the main topics covered?",
                "Explain the most important concepts",
                "What conclusions are drawn in this document?",
            ]

        if partial_input.strip():
            filtered = [s for s in suggestions if partial_input.lower() in s.lower()]
            return filtered if filtered else suggestions

        return suggestions[:5]
