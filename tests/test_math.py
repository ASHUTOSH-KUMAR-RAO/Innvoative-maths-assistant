# tests/test_math.py
# Unit tests for the Math Solver Engine

import pytest
from math_engine.solver import MathSolver
from math_engine.parser import MathParser


solver = MathSolver()
parser = MathParser()


class TestEquationSolver:

    def test_linear_equation(self):
        result = solver.solve_equation("2*x + 5 = 15")
        assert result["success"] == True
        assert "5" in result["result"]

    def test_quadratic_equation(self):
        result = solver.solve_equation("x**2 - 4 = 0")
        assert result["success"] == True
        assert "2" in result["result"]

    def test_invalid_equation(self):
        result = solver.solve_equation("invalid###")
        assert result["success"] == False


class TestCalculus:

    def test_differentiation(self):
        result = solver.differentiate("x**3", "x")
        assert result["success"] == True
        assert "3*x**2" in result["result"]

    def test_integration(self):
        result = solver.integrate("x**2", "x")
        assert result["success"] == True
        assert "x**3" in result["result"]

    def test_definite_integral(self):
        result = solver.integrate("x**2", "x", 0, 3)
        assert result["success"] == True
        assert "9" in result["result"]


class TestStatistics:

    def test_basic_stats(self):
        data = [10, 20, 30, 40, 50]
        result = solver.statistics(data)
        assert result["success"] == True
        assert result["mean"] == 30.0
        assert result["min"] == 10.0
        assert result["max"] == 50.0

    def test_single_value(self):
        result = solver.statistics([42])
        assert result["success"] == True
        assert result["mean"] == 42.0


class TestMathParser:

    def test_detect_derivative(self):
        op, _ = parser.detect_operation("differentiate x**2")
        assert op == "derivative"

    def test_detect_integral(self):
        op, _ = parser.detect_operation("integrate x**2")
        assert op == "integral"

    def test_detect_equation(self):
        op, _ = parser.detect_operation("solve x + 5 = 10")
        assert op == "equation"

    def test_is_math_query(self):
        assert parser.is_math_query("solve 2x + 3 = 0") == True
        assert parser.is_math_query("what is the weather today") == False
