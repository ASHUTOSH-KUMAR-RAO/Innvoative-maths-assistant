# tests/test_suggestions.py
# Unit tests for the Auto Suggestion Engine

import pytest
from suggestions.auto_suggest import AutoSuggester
from suggestions.history_suggest import HistorySuggester
from suggestions.context_suggest import ContextSuggester


class TestAutoSuggester:

    def setup_method(self):
        self.suggester = AutoSuggester()

    def test_returns_list(self):
        result = self.suggester.get_suggestions()
        assert isinstance(result, list)

    def test_max_suggestions_respected(self):
        result = self.suggester.get_suggestions(max_suggestions=3)
        assert len(result) <= 3

    def test_suggestions_with_documents(self):
        result = self.suggester.get_suggestions(has_documents=True)
        assert len(result) > 0

    def test_suggestions_with_data(self):
        result = self.suggester.get_suggestions(has_data=True)
        assert any("data" in s.lower() or "chart" in s.lower()
                   or "column" in s.lower() for s in result)

    def test_partial_input_filter(self):
        result = self.suggester.get_suggestions(partial_input="solve")
        for suggestion in result:
            assert "solve" in suggestion.lower()

    def test_no_duplicates(self):
        result = self.suggester.get_suggestions(max_suggestions=10)
        assert len(result) == len(set(result))


class TestHistorySuggester:

    def setup_method(self):
        self.suggester = HistorySuggester()

    def test_empty_history(self):
        result = self.suggester.get_history_suggestions("test", [])
        assert result == []

    def test_matches_partial_input(self):
        history = ["Solve quadratic equation", "Find derivative of x", "Show bar chart"]
        result = self.suggester.get_history_suggestions("solve", history)
        assert any("Solve" in r for r in result)

    def test_popular_queries(self):
        history = ["query A", "query A", "query A", "query B", "query B"]
        popular = self.suggester.get_popular_queries(history, top_n=2)
        assert popular[0] == "query A"
        assert "query B" in popular

    def test_max_results_respected(self):
        history = [f"query {i}" for i in range(20)]
        result = self.suggester.get_history_suggestions("", history, max_results=3)
        assert len(result) <= 3


class TestContextSuggester:

    def setup_method(self):
        self.suggester = ContextSuggester()

    def test_update_keywords(self):
        self.suggester.update_document_keywords("This document covers calculus and matrix algebra")
        assert "calculus" in self.suggester.document_keywords
        assert "matrix" in self.suggester.document_keywords

    def test_suggestions_based_on_keywords(self):
        self.suggester.update_document_keywords("statistics and data analysis")
        result = self.suggester.get_document_suggestions()
        assert len(result) > 0

    def test_fallback_suggestions_when_no_keywords(self):
        self.suggester.document_keywords = []
        result = self.suggester.get_document_suggestions()
        assert len(result) > 0
