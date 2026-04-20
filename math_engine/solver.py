# math_engine/solver.py
# Core mathematical solver using SymPy for symbolic computation

import sympy as sp
from typing import Dict, Any, Optional


class MathSolver:
    """
    Handles symbolic mathematics using SymPy.
    Supports algebra, calculus, matrix operations, and statistics.
    """

    def __init__(self):
        # Common symbols used across math operations
        self.x, self.y, self.z = sp.symbols('x y z')
        self.t, self.n = sp.symbols('t n')

    def solve_equation(self, equation_str: str) -> Dict[str, Any]:
        """
        Solve algebraic equations.
        Example input: '2*x + 5 = 15' or 'x**2 - 4 = 0'
        """
        try:
            # Split equation by '=' and form Eq object
            if '=' in equation_str:
                parts = equation_str.split('=')
                lhs = sp.sympify(parts[0].strip())
                rhs = sp.sympify(parts[1].strip())
                equation = sp.Eq(lhs, rhs)
            else:
                equation = sp.sympify(equation_str)

            # Detect variable and solve
            free_syms = equation.free_symbols
            if not free_syms:
                return {"result": "No variables found in equation", "steps": []}

            variable = list(free_syms)[0]
            solution = sp.solve(equation, variable)

            steps = [
                f"Given equation: {equation_str}",
                f"Solving for: {variable}",
                f"Solution: {variable} = {solution}",
            ]

            return {
                "result": str(solution),
                "latex": sp.latex(solution[0]) if len(solution) == 1 else sp.latex(solution),
                "steps": steps,
                "success": True,
            }
        except Exception as e:
            return {"result": f"Error solving equation: {str(e)}", "success": False}

    def differentiate(self, expr_str: str, var: str = 'x', order: int = 1) -> Dict[str, Any]:
        """
        Compute derivative of an expression.
        Example: differentiate('x**3 + 2*x', 'x')
        """
        try:
            expr = sp.sympify(expr_str)
            variable = sp.Symbol(var)
            derivative = sp.diff(expr, variable, order)

            steps = [
                f"Expression: f({var}) = {expr_str}",
                f"Order of differentiation: {order}",
                f"d/d{var} [{expr}] = {derivative}",
                f"Simplified: {sp.simplify(derivative)}",
            ]

            return {
                "result": str(derivative),
                "simplified": str(sp.simplify(derivative)),
                "latex": sp.latex(derivative),
                "steps": steps,
                "success": True,
            }
        except Exception as e:
            return {"result": f"Error computing derivative: {str(e)}", "success": False}

    def integrate(self, expr_str: str, var: str = 'x',
                  lower: Optional[float] = None, upper: Optional[float] = None) -> Dict[str, Any]:
        """
        Compute definite or indefinite integral.
        Example: integrate('x**2', 'x') or integrate('x**2', 'x', 0, 1)
        """
        try:
            expr = sp.sympify(expr_str)
            variable = sp.Symbol(var)

            if lower is not None and upper is not None:
                # Definite integral
                result = sp.integrate(expr, (variable, lower, upper))
                integral_type = f"Definite integral from {lower} to {upper}"
            else:
                # Indefinite integral
                result = sp.integrate(expr, variable)
                integral_type = "Indefinite integral"

            steps = [
                f"Expression: {expr_str}",
                f"Type: {integral_type}",
                f"∫ {expr} d{var} = {result}",
            ]

            if lower is None:
                steps.append("+ C (constant of integration)")

            return {
                "result": str(result),
                "latex": sp.latex(result),
                "steps": steps,
                "success": True,
            }
        except Exception as e:
            return {"result": f"Error computing integral: {str(e)}", "success": False}

    def matrix_operations(self, matrix_data: list, operation: str) -> Dict[str, Any]:
        """
        Perform matrix operations: determinant, inverse, transpose, eigenvalues.
        Example: matrix_data = [[1,2],[3,4]], operation = 'determinant'
        """
        try:
            matrix = sp.Matrix(matrix_data)
            result = {}

            if operation == "determinant":
                det = matrix.det()
                result = {"result": str(det), "latex": sp.latex(det)}

            elif operation == "inverse":
                if matrix.det() == 0:
                    return {"result": "Matrix is singular — inverse does not exist.", "success": False}
                inv = matrix.inv()
                result = {"result": str(inv), "latex": sp.latex(inv)}

            elif operation == "transpose":
                trans = matrix.T
                result = {"result": str(trans), "latex": sp.latex(trans)}

            elif operation == "eigenvalues":
                eigenvals = matrix.eigenvals()
                result = {"result": str(eigenvals), "latex": sp.latex(eigenvals)}

            elif operation == "rank":
                rank = matrix.rank()
                result = {"result": str(rank), "latex": str(rank)}

            result["success"] = True
            result["matrix"] = sp.latex(matrix)
            return result

        except Exception as e:
            return {"result": f"Matrix operation error: {str(e)}", "success": False}

    def statistics(self, data: list) -> Dict[str, Any]:
        """
        Compute descriptive statistics for a list of numbers.
        Returns mean, median, variance, std deviation, and more.
        """
        try:
            sym_data = [sp.Rational(str(x)) for x in data]

            mean = sp.Rational(sum(sym_data), len(sym_data))
            sorted_data = sorted(sym_data)
            n = len(sorted_data)
            median = (
                sorted_data[n // 2] if n % 2 != 0
                else sp.Rational(sorted_data[n // 2 - 1] + sorted_data[n // 2], 2)
            )
            variance = sum((x - mean) ** 2 for x in sym_data) / len(sym_data)
            std_dev = sp.sqrt(variance)

            return {
                "count": len(data),
                "mean": float(mean),
                "median": float(median),
                "variance": float(variance),
                "std_deviation": float(std_dev),
                "min": float(min(sym_data)),
                "max": float(max(sym_data)),
                "range": float(max(sym_data) - min(sym_data)),
                "success": True,
            }
        except Exception as e:
            return {"result": f"Statistics error: {str(e)}", "success": False}

    def simplify_expression(self, expr_str: str) -> Dict[str, Any]:
        """Simplify a mathematical expression."""
        try:
            expr = sp.sympify(expr_str)
            simplified = sp.simplify(expr)
            expanded = sp.expand(expr)
            factored = sp.factor(expr)

            return {
                "original": expr_str,
                "simplified": str(simplified),
                "expanded": str(expanded),
                "factored": str(factored),
                "latex_simplified": sp.latex(simplified),
                "success": True,
            }
        except Exception as e:
            return {"result": f"Simplification error: {str(e)}", "success": False}
