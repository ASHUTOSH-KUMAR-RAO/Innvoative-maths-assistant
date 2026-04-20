# ui/math_ui.py
# Math Solver tab — equation solving, calculus, matrices, statistics

import streamlit as st
from math_engine.solver import MathSolver
from math_engine.parser import MathParser
from math_engine.formatter import MathFormatter
from ui.components import render_empty_state


def render_math_tab():
    """Render the Math Solver tab with operation selector and input form."""

    solver = MathSolver()
    parser = MathParser()
    formatter = MathFormatter()

    st.markdown("### 🧮 Mathematics Solver")
    st.caption("Solve equations, compute derivatives/integrals, matrix ops, and statistics.")

    # ── Operation Selector ────────────────────────────────────
    operation = st.selectbox(
        "Select Operation",
        ["Solve Equation", "Differentiate", "Integrate", "Matrix Operation",
         "Statistics", "Simplify Expression"],
        help="Choose the type of math operation to perform"
    )

    # ── Input Forms per Operation ─────────────────────────────
    result = None

    if operation == "Solve Equation":
        expr = st.text_input("Enter equation", placeholder="e.g. 2*x**2 + 3*x - 5 = 0")
        if st.button("Solve ▶", use_container_width=True) and expr:
            result = solver.solve_equation(expr)
            formatted = formatter.format_result(result, "equation")
            st.markdown(formatted)

    elif operation == "Differentiate":
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            expr = st.text_input("Expression", placeholder="e.g. x**3 + 2*x**2 - x + 5")
        with col2:
            var = st.text_input("Variable", value="x")
        with col3:
            order = st.number_input("Order", min_value=1, max_value=5, value=1)
        if st.button("Differentiate ▶", use_container_width=True) and expr:
            result = solver.differentiate(expr, var, order)
            st.markdown(formatter.format_result(result, "derivative"))
            if result.get("latex"):
                st.latex(result["latex"])

    elif operation == "Integrate":
        col1, col2 = st.columns([3, 1])
        with col1:
            expr = st.text_input("Expression", placeholder="e.g. x**2 + 3*x")
        with col2:
            var = st.text_input("Variable", value="x")
        definite = st.checkbox("Definite Integral")
        if definite:
            c1, c2 = st.columns(2)
            with c1: lower = st.number_input("Lower bound", value=0.0)
            with c2: upper = st.number_input("Upper bound", value=1.0)
        if st.button("Integrate ▶", use_container_width=True) and expr:
            result = solver.integrate(
                expr, var,
                lower if definite else None,
                upper if definite else None
            )
            st.markdown(formatter.format_result(result, "integral"))
            if result.get("latex"):
                st.latex(result["latex"])

    elif operation == "Matrix Operation":
        st.caption("Enter matrix as Python list, e.g. [[1,2],[3,4]]")
        matrix_input = st.text_area("Matrix", placeholder="[[1, 2], [3, 4]]", height=100)
        op = st.selectbox("Operation", ["determinant", "inverse", "transpose", "eigenvalues", "rank"])
        if st.button("Calculate ▶", use_container_width=True) and matrix_input:
            try:
                import ast
                matrix_data = ast.literal_eval(matrix_input)
                result = solver.matrix_operations(matrix_data, op)
                st.markdown(formatter.format_result(result, "matrix"))
                if result.get("latex"):
                    st.latex(result["latex"])
            except Exception as e:
                st.error(f"Invalid matrix format: {e}")

    elif operation == "Statistics":
        data_input = st.text_input(
            "Enter numbers (comma-separated)",
            placeholder="e.g. 10, 20, 30, 40, 50, 60"
        )
        if st.button("Analyse ▶", use_container_width=True) and data_input:
            try:
                data = [float(x.strip()) for x in data_input.split(",")]
                result = solver.statistics(data)
                st.markdown(formatter.format_result(result, "statistics"))
            except Exception as e:
                st.error(f"Invalid data: {e}")

    elif operation == "Simplify Expression":
        expr = st.text_input("Expression to simplify", placeholder="e.g. sin(x)**2 + cos(x)**2")
        if st.button("Simplify ▶", use_container_width=True) and expr:
            result = solver.simplify_expression(expr)
            st.markdown(formatter.format_result(result, "simplify"))
            if result.get("latex_simplified"):
                st.latex(result["latex_simplified"])
