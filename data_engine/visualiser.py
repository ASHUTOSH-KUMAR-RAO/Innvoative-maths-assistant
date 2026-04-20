# data_engine/visualiser.py
# Generates interactive Plotly charts from dataframe data

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Optional, List


class DataVisualiser:
    """
    Creates interactive visualisations using Plotly Express.
    Supports: Bar, Line, Scatter, Pie, Histogram, Heatmap, Box plots.
    """

    def __init__(self, theme: str = "plotly_dark"):
        self.theme = theme

    def bar_chart(self, df: pd.DataFrame, x: str, y: str, title: str = "") -> go.Figure:
        """Generate a bar chart for categorical vs numeric comparison."""
        fig = px.bar(df, x=x, y=y, title=title or f"{y} by {x}",
                     template=self.theme, color=y, color_continuous_scale="Viridis")
        fig.update_layout(title_font_size=18)
        return fig

    def line_chart(self, df: pd.DataFrame, x: str, y: str, title: str = "") -> go.Figure:
        """Generate a line chart for trend/time-series visualisation."""
        fig = px.line(df, x=x, y=y, title=title or f"{y} over {x}",
                      template=self.theme, markers=True)
        fig.update_traces(line_color="#7B68EE")
        return fig

    def scatter_plot(self, df: pd.DataFrame, x: str, y: str,
                     color: Optional[str] = None, title: str = "") -> go.Figure:
        """Generate a scatter plot showing correlation between two variables."""
        fig = px.scatter(df, x=x, y=y, color=color,
                         title=title or f"{x} vs {y}",
                         template=self.theme, trendline="ols")
        return fig

    def pie_chart(self, df: pd.DataFrame, names: str, values: str, title: str = "") -> go.Figure:
        """Generate a pie chart showing distribution/proportion."""
        fig = px.pie(df, names=names, values=values,
                     title=title or f"Distribution of {names}",
                     template=self.theme, hole=0.3)
        return fig

    def histogram(self, df: pd.DataFrame, column: str, bins: int = 30, title: str = "") -> go.Figure:
        """Generate a histogram for frequency distribution of a column."""
        fig = px.histogram(df, x=column, nbins=bins,
                           title=title or f"Distribution of {column}",
                           template=self.theme, color_discrete_sequence=["#7B68EE"])
        return fig

    def heatmap(self, df: pd.DataFrame, title: str = "Correlation Heatmap") -> go.Figure:
        """Generate a correlation heatmap for numeric columns."""
        numeric_df = df.select_dtypes(include="number")
        corr_matrix = numeric_df.corr().round(2)

        fig = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns.tolist(),
            y=corr_matrix.columns.tolist(),
            colorscale="RdBu",
            zmid=0,
            text=corr_matrix.values,
            texttemplate="%{text}",
        ))
        fig.update_layout(title=title, template=self.theme, title_font_size=18)
        return fig

    def box_plot(self, df: pd.DataFrame, column: str, title: str = "") -> go.Figure:
        """Generate a box plot to show data distribution and outliers."""
        fig = px.box(df, y=column, title=title or f"Box Plot — {column}",
                     template=self.theme, color_discrete_sequence=["#7B68EE"])
        return fig

    def auto_chart(self, df: pd.DataFrame, query: str) -> Optional[go.Figure]:
        """
        Auto-select chart type based on natural language query.
        Example: 'show bar chart of sales by region'
        """
        query_lower = query.lower()
        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

        if "bar" in query_lower and len(categorical_cols) > 0 and len(numeric_cols) > 0:
            return self.bar_chart(df, categorical_cols[0], numeric_cols[0])

        elif "line" in query_lower and len(numeric_cols) >= 2:
            return self.line_chart(df, numeric_cols[0], numeric_cols[1])

        elif "scatter" in query_lower and len(numeric_cols) >= 2:
            return self.scatter_plot(df, numeric_cols[0], numeric_cols[1])

        elif "pie" in query_lower and len(categorical_cols) > 0 and len(numeric_cols) > 0:
            return self.pie_chart(df, categorical_cols[0], numeric_cols[0])

        elif "heatmap" in query_lower or "correlation" in query_lower:
            return self.heatmap(df)

        elif "histogram" in query_lower or "distribution" in query_lower and len(numeric_cols) > 0:
            return self.histogram(df, numeric_cols[0])

        elif "box" in query_lower and len(numeric_cols) > 0:
            return self.box_plot(df, numeric_cols[0])

        # Default to histogram if only one numeric column
        if len(numeric_cols) == 1:
            return self.histogram(df, numeric_cols[0])

        return None
