# suggestions/auto_suggest.py
# Main auto-suggestion engine that combines all suggestion sources

from typing import List
from suggestions.context_suggest import ContextSuggester
from suggestions.history_suggest import HistorySuggester


class AutoSuggester:
    """
    Central suggestion engine that aggregates suggestions from:
    1. Context-based suggestions (from uploaded documents)
    2. History-based suggestions (from recent queries)
    3. Static domain-based suggestions (math/data keywords)
    """

    # Default math suggestions shown before any document is uploaded
    MATH_SUGGESTIONS = [
        "Solve 2x² + 3x - 5 = 0",
        "Find the derivative of x³ + 2x² - x",
        "Integrate x² from 0 to 5",
        "Calculate mean, median and std of [10, 20, 30, 40, 50]",
        "Find the determinant of [[1,2],[3,4]]",
        "Simplify sin²(x) + cos²(x)",
        "Solve the system of equations: 2x + y = 10, x - y = 2",
    ]

    # Default data analysis suggestions
    DATA_SUGGESTIONS = [
        "Show me the top 5 rows of the data",
        "What are the column names?",
        "Show correlation heatmap",
        "What is the max value in [column]?",
        "Plot a bar chart of the data",
        "Show data distribution histogram",
        "Are there any missing values?",
    ]

    # General assistant suggestions
    GENERAL_SUGGESTIONS = [
        "Summarize the uploaded document",
        "What are the key topics in this document?",
        "Explain the main concepts",
        "Search Wikipedia for [topic]",
        "Analyse the uploaded dataset",
    ]

    def __init__(self):
        self.context_suggester = ContextSuggester()
        self.history_suggester = HistorySuggester()

    def get_suggestions(
        self,
        partial_input: str = "",
        has_documents: bool = False,
        has_data: bool = False,
        session_history: List[str] = None,
        max_suggestions: int = 6,
    ) -> List[str]:
        """
        Get relevant suggestions based on current context and user input.
        Combines multiple suggestion sources and deduplicates.
        """
        suggestions = []

        # 1. History-based suggestions (highest priority — personalised)
        if session_history:
            history_suggestions = self.history_suggester.get_history_suggestions(
                partial_input, session_history
            )
            suggestions.extend(history_suggestions[:2])

        # 2. Context-based suggestions from documents
        if has_documents:
            context_suggestions = self.context_suggester.get_document_suggestions(partial_input)
            suggestions.extend(context_suggestions[:2])

        # 3. Domain-specific suggestions
        if has_data:
            suggestions.extend(self.DATA_SUGGESTIONS[:3])
        else:
            suggestions.extend(self.MATH_SUGGESTIONS[:3])

        # 4. General suggestions as fallback
        if len(suggestions) < max_suggestions:
            suggestions.extend(self.GENERAL_SUGGESTIONS[:2])

        # Filter by partial input if provided
        if partial_input.strip():
            filtered = [s for s in suggestions
                       if partial_input.lower() in s.lower()]
            if filtered:
                suggestions = filtered

        # Deduplicate while preserving order
        seen = set()
        unique_suggestions = []
        for s in suggestions:
            if s not in seen:
                seen.add(s)
                unique_suggestions.append(s)

        return unique_suggestions[:max_suggestions]
