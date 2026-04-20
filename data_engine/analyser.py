# data_engine/analyser.py
# Handles data loading, profiling, and natural language analysis using Pandas

import os
import json
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, List


class DataAnalyser:
    """
    Loads and analyses tabular datasets (CSV, Excel).
    Provides automated data profiling and natural language query routing.
    """

    def __init__(self):
        self.dataframe: Optional[pd.DataFrame] = None
        self.file_name: str = ""

    def load_file(self, file_path: str) -> Dict[str, Any]:
        """
        Load a CSV or Excel file into a Pandas DataFrame.
        Returns a summary of the loaded data.
        """
        try:
            ext = os.path.splitext(file_path)[1].lower()

            if ext == ".csv":
                self.dataframe = pd.read_csv(file_path)
            elif ext in [".xlsx", ".xls"]:
                self.dataframe = pd.read_excel(file_path)
            else:
                return {"success": False, "error": f"Unsupported format: {ext}"}

            self.file_name = os.path.basename(file_path)
            print(f"[INFO] Loaded data file: {self.file_name} — Shape: {self.dataframe.shape}")
            return {"success": True, "summary": self.get_summary()}

        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_summary(self) -> Dict[str, Any]:
        """
        Generate a quick summary/profile of the loaded dataset.
        Includes shape, columns, dtypes, null counts, and basic stats.
        """
        if self.dataframe is None:
            return {}

        df = self.dataframe
        null_counts = df.isnull().sum().to_dict()
        null_percent = (df.isnull().mean() * 100).round(2).to_dict()

        return {
            "file_name": self.file_name,
            "rows": int(df.shape[0]),
            "columns": int(df.shape[1]),
            "column_names": df.columns.tolist(),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "null_counts": null_counts,
            "null_percent": null_percent,
            "duplicate_rows": int(df.duplicated().sum()),
            "numeric_columns": df.select_dtypes(include=[np.number]).columns.tolist(),
            "categorical_columns": df.select_dtypes(include=["object", "category"]).columns.tolist(),
        }

    def get_statistics(self) -> Dict[str, Any]:
        """Return descriptive statistics for all numeric columns."""
        if self.dataframe is None:
            return {}
        stats = self.dataframe.describe().round(4)
        return stats.to_dict()

    def get_top_rows(self, n: int = 5) -> List[Dict]:
        """Return the first N rows of the dataframe as a list of dicts."""
        if self.dataframe is None:
            return []
        return self.dataframe.head(n).to_dict(orient="records")

    def filter_data(self, column: str, value: Any) -> Optional[pd.DataFrame]:
        """Filter dataframe by a column value."""
        if self.dataframe is None or column not in self.dataframe.columns:
            return None
        return self.dataframe[self.dataframe[column] == value]

    def get_column_values(self, column: str) -> List:
        """Get all values from a specific column (for plotting)."""
        if self.dataframe is None or column not in self.dataframe.columns:
            return []
        return self.dataframe[column].dropna().tolist()

    def query_dataframe(self, query: str) -> str:
        """
        Execute a natural language query against the dataframe.
        Handles common patterns like max, min, average, count, unique.
        """
        if self.dataframe is None:
            return "No data loaded. Please upload a file first."

        df = self.dataframe
        query_lower = query.lower()

        try:
            # Find column mentioned in query
            target_col = None
            for col in df.columns:
                if col.lower() in query_lower:
                    target_col = col
                    break

            if target_col:
                col_data = df[target_col]

                if any(word in query_lower for word in ["max", "maximum", "highest", "largest"]):
                    return f"Maximum value in '{target_col}': **{col_data.max()}**"

                elif any(word in query_lower for word in ["min", "minimum", "lowest", "smallest"]):
                    return f"Minimum value in '{target_col}': **{col_data.min()}**"

                elif any(word in query_lower for word in ["mean", "average"]):
                    return f"Mean of '{target_col}': **{col_data.mean():.4f}**"

                elif any(word in query_lower for word in ["sum", "total"]):
                    return f"Sum of '{target_col}': **{col_data.sum()}**"

                elif any(word in query_lower for word in ["unique", "distinct"]):
                    unique_vals = col_data.unique().tolist()[:10]
                    return f"Unique values in '{target_col}': **{unique_vals}**"

                elif any(word in query_lower for word in ["count", "how many"]):
                    return f"Count of '{target_col}': **{col_data.count()}** non-null values"

                elif any(word in query_lower for word in ["null", "missing", "nan"]):
                    return f"Null values in '{target_col}': **{col_data.isnull().sum()}**"

            # General queries
            if any(word in query_lower for word in ["shape", "size", "dimension"]):
                return f"Dataset shape: **{df.shape[0]} rows × {df.shape[1]} columns**"

            if any(word in query_lower for word in ["column", "columns", "features"]):
                return f"Columns: **{', '.join(df.columns.tolist())}**"

            return "Query not understood. Try asking about specific columns (e.g., 'What is the max of Sales?')"

        except Exception as e:
            return f"Error processing query: {str(e)}"
