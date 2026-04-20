# tests/test_data.py
# Unit tests for Data Engine — analyser, visualiser, summariser

import pytest
import pandas as pd
import numpy as np
import tempfile
import os

from data_engine.analyser import DataAnalyser
from data_engine.summariser import DataSummariser


@pytest.fixture
def sample_df():
    """Reusable sample dataframe for all data tests."""
    return pd.DataFrame({
        "Name":   ["Alice", "Bob", "Charlie", "David", "Eve"],
        "Score":  [85, 92, 78, 95, 88],
        "Grade":  ["A", "A", "B", "A", "A"],
        "Absent": [2, 0, 5, 1, 3],
    })


@pytest.fixture
def sample_csv(sample_df):
    """Create a temporary CSV file from sample dataframe."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f:
        sample_df.to_csv(f, index=False)
        return f.name


class TestDataAnalyser:

    def setup_method(self):
        self.analyser = DataAnalyser()

    def test_load_csv(self, sample_csv):
        result = self.analyser.load_file(sample_csv)
        assert result["success"] == True
        assert self.analyser.dataframe is not None
        assert self.analyser.dataframe.shape == (5, 4)
        os.unlink(sample_csv)

    def test_get_summary(self, sample_df):
        self.analyser.dataframe = sample_df
        summary = self.analyser.get_summary()
        assert summary["rows"] == 5
        assert summary["columns"] == 4
        assert "Score" in summary["numeric_columns"]

    def test_query_max(self, sample_df):
        self.analyser.dataframe = sample_df
        answer = self.analyser.query_dataframe("What is the max of Score?")
        assert "95" in answer

    def test_query_mean(self, sample_df):
        self.analyser.dataframe = sample_df
        answer = self.analyser.query_dataframe("What is the mean of Score?")
        assert "87.6" in answer

    def test_query_no_data(self):
        answer = self.analyser.query_dataframe("anything")
        assert "No data loaded" in answer

    def test_get_top_rows(self, sample_df):
        self.analyser.dataframe = sample_df
        rows = self.analyser.get_top_rows(3)
        assert len(rows) == 3

    def test_unsupported_format(self):
        result = self.analyser.load_file("test.xyz")
        assert result["success"] == False


class TestDataSummariser:

    def setup_method(self):
        self.summariser = DataSummariser()

    def test_generate_summary(self, sample_df):
        summary = self.summariser.generate_summary(sample_df, "test.csv")
        assert "5" in summary
        assert "Score" in summary

    def test_detect_no_issues(self, sample_df):
        result = self.summariser.detect_data_quality_issues(sample_df)
        assert result["has_issues"] == False

    def test_detect_high_nulls(self):
        df = pd.DataFrame({
            "A": [1, None, None, None, None],
            "B": [1, 2, 3, 4, 5],
        })
        result = self.summariser.detect_data_quality_issues(df)
        assert result["has_issues"] == True

    def test_detect_duplicates(self, sample_df):
        df_with_dups = pd.concat([sample_df, sample_df]).reset_index(drop=True)
        result = self.summariser.detect_data_quality_issues(df_with_dups)
        assert result["has_warnings"] == True
