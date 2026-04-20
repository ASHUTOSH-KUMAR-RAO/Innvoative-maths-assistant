# math_engine/parser.py
# Detects and classifies the type of math problem from user input

import re
from typing import Tuple


class MathParser:
    """
    Parses user input to detect the type of mathematical operation requested.
    Classifies queries into: equation, derivative, integral, matrix, statistics, simplify.
    """

    # Keyword patterns for each math operation type
    PATTERNS = {
        "derivative": [
            r"\bdifferentiate\b", r"\bderivative\b", r"\bd/dx\b",
            r"\bddx\b", r"\bslope\b", r"\brate of change\b"
        ],
        "integral": [
            r"\bintegrate\b", r"\bintegral\b", r"\b∫\b",
            r"\bantiderivative\b", r"\barea under\b"
        ],
        "matrix": [
            r"\bmatrix\b", r"\bdeterminant\b", r"\binverse\b",
            r"\btranspose\b", r"\beigenvalue\b", r"\brank\b"
        ],
        "statistics": [
            r"\bmean\b", r"\bmedian\b", r"\bvariance\b",
            r"\bstd\b", r"\bstandard deviation\b", r"\bstatistics\b",
            r"\baverage\b", r"\bmode\b"
        ],
        "simplify": [
            r"\bsimplify\b", r"\bexpand\b", r"\bfactor\b", r"\bfactorise\b"
        ],
        "equation": [
            r"\bsolve\b", r"\bequation\b", r"\bfind x\b",
            r"\bfind y\b", r"\broot\b", r"\bzero\b"
        ],
    }

    def detect_operation(self, query: str) -> Tuple[str, str]:
        """
        Detect the type of math operation from user input.
        Returns (operation_type, cleaned_expression).
        """
        query_lower = query.lower()

        for operation, patterns in self.PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    # Extract the mathematical expression from the query
                    expression = self._extract_expression(query)
                    return operation, expression

        # Default: treat as equation solve if '=' found, else simplify
        if '=' in query:
            return "equation", query.strip()
        return "simplify", query.strip()

    def _extract_expression(self, query: str) -> str:
        """
        Extract the core mathematical expression from natural language query.
        Removes action words and returns the math part.
        """
        # Remove common instruction words
        stop_words = [
            "solve", "find", "calculate", "compute", "differentiate",
            "integrate", "simplify", "expand", "factor", "the", "of",
            "derivative", "integral", "please", "me", "can you"
        ]
        result = query.lower()
        for word in stop_words:
            result = re.sub(rf'\b{word}\b', '', result)

        return result.strip()

    def is_math_query(self, query: str) -> bool:
        """
        Quick check: does the query contain any mathematical intent?
        Used for auto-suggestion routing.
        """
        math_indicators = [
            r'\d+', r'[+\-*/^=]', r'\bsin\b', r'\bcos\b', r'\blog\b',
            r'\btan\b', r'\bsqrt\b', r'\bmatrix\b', r'\bsolve\b',
            r'\bderivative\b', r'\bintegral\b', r'\bequation\b'
        ]
        for pattern in math_indicators:
            if re.search(pattern, query.lower()):
                return True
        return False
