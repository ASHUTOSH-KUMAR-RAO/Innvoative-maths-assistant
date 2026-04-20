# suggestions/history_suggest.py
# Generates suggestions based on recent query history in the session

from typing import List
from collections import Counter


class HistorySuggester:
    """
    Tracks and analyses user query history to suggest relevant follow-up questions.
    Uses frequency analysis to surface popular and recent queries.
    """

    def __init__(self, max_history: int = 50):
        self.max_history = max_history

    def get_history_suggestions(
        self,
        partial_input: str,
        history: List[str],
        max_results: int = 3,
    ) -> List[str]:
        """
        Find previously asked questions that match the current partial input.
        Prioritises most recently asked and most frequently asked queries.
        """
        if not history:
            return []

        # Count query frequencies
        freq = Counter(history)

        # Sort by frequency (most asked first), then recency
        sorted_history = sorted(
            set(history),
            key=lambda q: (freq[q], history[::-1].index(q)),
            reverse=True
        )

        # Filter by partial input if provided
        if partial_input.strip():
            filtered = [
                q for q in sorted_history
                if partial_input.lower() in q.lower() and q.lower() != partial_input.lower()
            ]
            return filtered[:max_results]

        # Return most recent unique queries
        return list(dict.fromkeys(reversed(history)))[:max_results]

    def get_popular_queries(self, history: List[str], top_n: int = 5) -> List[str]:
        """Return the most frequently asked queries from session history."""
        if not history:
            return []
        freq = Counter(history)
        return [query for query, _ in freq.most_common(top_n)]
