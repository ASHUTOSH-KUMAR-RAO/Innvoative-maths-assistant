# ui/data_ui.py
# Data Analyser tab — upload, profile, query, and visualise datasets

import os
import streamlit as st
import pandas as pd

from data_engine.analyser import DataAnalyser
from data_engine.visualiser import DataVisualiser
from data_engine.summariser import DataSummariser
from suggestions.auto_suggest import AutoSuggester
from ui.components import render_suggestion_chips, render_empty_state
from utils.helpers import save_uploaded_file
from utils.export import export_dataframe_to_csv


def render_data_tab():
    """Render the Data Analyser tab with upload, summary, query, and charts."""

    analyser = DataAnalyser()
    visualiser = DataVisualiser()
    summariser = DataSummariser()

    st.markdown("### 📊 Data Analyser")

    # ── File Upload ───────────────────────────────────────────
    uploaded_file = st.file_uploader(
        "Upload a dataset (CSV or Excel)",
        type=["csv", "xlsx", "xls"],
        key="data_uploader",
    )

    if uploaded_file:
        file_path = save_uploaded_file(uploaded_file)
        load_result = analyser.load_file(file_path)

        if load_result.get("success"):
            df = analyser.dataframe
            st.session_state.dataframe = df
            st.session_state.data_loaded = True
            st.session_state.data_file_name = uploaded_file.name
            st.success(f"✅ Loaded **{uploaded_file.name}** — {df.shape[0]:,} rows × {df.shape[1]} columns")

    # ── Use session dataframe if available ────────────────────
    df: pd.DataFrame = st.session_state.get("dataframe", None)

    if df is None:
        render_empty_state("📂", "No dataset loaded", "Upload a CSV or Excel file above.")
        return

    analyser.dataframe = df

    # ── Tabs inside Data section ──────────────────────────────
    overview_tab, query_tab, chart_tab = st.tabs(["📋 Overview", "🔍 Query", "📈 Charts"])

    with overview_tab:
        st.markdown(summariser.generate_summary(df, st.session_state.get("data_file_name", "")))
        st.markdown("#### Preview (Top 5 rows)")
        st.dataframe(df.head(), use_container_width=True)
        st.markdown("#### Descriptive Statistics")
        st.dataframe(df.describe().round(4), use_container_width=True)

        # Data quality check
        quality = summariser.detect_data_quality_issues(df)
        if quality["has_issues"]:
            with st.expander("🚨 Data Quality Issues"):
                for issue in quality["issues"]:
                    st.error(issue)
        if quality["has_warnings"]:
            with st.expander("⚠️ Warnings"):
                for warning in quality["warnings"]:
                    st.warning(warning)

        if st.button("📥 Export as CSV", use_container_width=True):
            path = export_dataframe_to_csv(df)
            st.success(f"Saved to `{path}`")

    with query_tab:
        st.markdown("Ask a natural language question about your data:")

        # Auto suggestions for data
        suggester = AutoSuggester()
        suggestions = suggester.get_suggestions(has_data=True)
        selected = render_suggestion_chips(suggestions, key_prefix="data_sugg")

        query_input = st.text_input(
            "Your question",
            value=selected or "",
            placeholder="e.g. What is the max value of Sales?",
            label_visibility="collapsed",
        )

        if st.button("Ask ▶", use_container_width=True) and query_input:
            answer = analyser.query_dataframe(query_input)
            st.markdown(f"**Answer:** {answer}")

    with chart_tab:
        st.markdown("#### Generate Charts")
        col1, col2 = st.columns(2)

        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        all_cols = df.columns.tolist()
        categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

        chart_type = st.selectbox(
            "Chart Type",
            ["Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart",
             "Histogram", "Correlation Heatmap", "Box Plot"]
        )

        if chart_type == "Bar Chart" and categorical_cols and numeric_cols:
            x = st.selectbox("X (Category)", categorical_cols)
            y = st.selectbox("Y (Numeric)", numeric_cols)
            if st.button("Generate ▶"):
                fig = visualiser.bar_chart(df, x, y)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Line Chart" and len(all_cols) >= 2:
            x = st.selectbox("X Axis", all_cols)
            y = st.selectbox("Y Axis", numeric_cols)
            if st.button("Generate ▶"):
                fig = visualiser.line_chart(df, x, y)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Scatter Plot" and len(numeric_cols) >= 2:
            x = st.selectbox("X Axis", numeric_cols)
            y = st.selectbox("Y Axis", numeric_cols, index=min(1, len(numeric_cols)-1))
            if st.button("Generate ▶"):
                fig = visualiser.scatter_plot(df, x, y)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Pie Chart" and categorical_cols and numeric_cols:
            names = st.selectbox("Category Column", categorical_cols)
            values = st.selectbox("Values Column", numeric_cols)
            if st.button("Generate ▶"):
                fig = visualiser.pie_chart(df, names, values)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Histogram" and numeric_cols:
            col = st.selectbox("Column", numeric_cols)
            bins = st.slider("Bins", 5, 100, 30)
            if st.button("Generate ▶"):
                fig = visualiser.histogram(df, col, bins)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Correlation Heatmap":
            if st.button("Generate ▶"):
                fig = visualiser.heatmap(df)
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Box Plot" and numeric_cols:
            col = st.selectbox("Column", numeric_cols)
            if st.button("Generate ▶"):
                fig = visualiser.box_plot(df, col)
                st.plotly_chart(fig, use_container_width=True)
