# data_engine/summariser.py
# Auto-generates a human-readable summary of uploaded datasets

import pandas as pd
import numpy as np
from typing import Dict, Any


class DataSummariser:
    """
    Generates intelligent, human-readable summaries of datasets.
    Used to provide quick insights before deep analysis.
    """

    def generate_summary(self, df: pd.DataFrame, file_name: str = "") -> str:
        """
        Generate a comprehensive markdown summary of the dataframe.
        Includes shape, types, nulls, and key statistics.
        """
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
        null_counts = df.isnull().sum()
        total_nulls = int(null_counts.sum())

        summary = [
            f"## 📊 Dataset Summary — `{file_name}`\n",
            f"**Shape:** {df.shape[0]:,} rows × {df.shape[1]} columns",
            f"**Numeric Columns ({len(numeric_cols)}):** {', '.join(numeric_cols) if numeric_cols else 'None'}",
            f"**Categorical Columns ({len(categorical_cols)}):** {', '.join(categorical_cols) if categorical_cols else 'None'}",
            f"**Total Missing Values:** {total_nulls} ({(total_nulls / df.size * 100):.1f}%)",
            f"**Duplicate Rows:** {int(df.duplicated().sum())}",
        ]

        # Add top insights for numeric columns
        if numeric_cols:
            summary.append("\n### 🔢 Numeric Column Insights")
            for col in numeric_cols[:5]:  # Limit to first 5 columns
                summary.append(
                    f"- **{col}**: min={df[col].min():.2f}, "
                    f"max={df[col].max():.2f}, "
                    f"mean={df[col].mean():.2f}, "
                    f"nulls={int(null_counts[col])}"
                )

        # Add top insights for categorical columns
        if categorical_cols:
            summary.append("\n### 🏷️ Categorical Column Insights")
            for col in categorical_cols[:5]:
                top_val = df[col].mode()[0] if not df[col].mode().empty else "N/A"
                unique_count = df[col].nunique()
                summary.append(
                    f"- **{col}**: {unique_count} unique values, "
                    f"most common = '{top_val}'"
                )

        return "\n".join(summary)

    def detect_data_quality_issues(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Identify common data quality issues in the dataset."""
        issues = []
        warnings = []

        # Check for high null percentage
        null_percent = (df.isnull().mean() * 100)
        for col in df.columns:
            if null_percent[col] > 50:
                issues.append(f"'{col}' has {null_percent[col]:.1f}% missing values")
            elif null_percent[col] > 20:
                warnings.append(f"'{col}' has {null_percent[col]:.1f}% missing values")

        # Check for duplicate rows
        dup_count = df.duplicated().sum()
        if dup_count > 0:
            warnings.append(f"{dup_count} duplicate rows found")

        # Check for constant columns
        for col in df.columns:
            if df[col].nunique() == 1:
                issues.append(f"'{col}' has only one unique value (constant column)")

        return {
            "issues": issues,
            "warnings": warnings,
            "has_issues": len(issues) > 0,
            "has_warnings": len(warnings) > 0,
        }
