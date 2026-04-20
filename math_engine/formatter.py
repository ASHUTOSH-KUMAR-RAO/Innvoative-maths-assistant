# math_engine/formatter.py
# Formats mathematical results for clean display in Streamlit UI

from typing import Dict, Any


class MathFormatter:
    """
    Formats math solver output for display.
    Handles step-by-step formatting and LaTeX rendering.
    """

    def format_result(self, result: Dict[str, Any], operation: str) -> str:
        """
        Format a math result dictionary into a clean markdown string.
        """
        if not result.get("success", False):
            return f"❌ **Error:** {result.get('result', 'Unknown error')}"

        output = []

        # Header based on operation
        headers = {
            "equation":   "## 🔢 Equation Solution",
            "derivative": "## 📐 Derivative Result",
            "integral":   "## ∫ Integral Result",
            "matrix":     "## 🔲 Matrix Operation Result",
            "statistics": "## 📊 Statistical Analysis",
            "simplify":   "## ✏️ Simplified Expression",
        }
        output.append(headers.get(operation, "## 🧮 Math Result"))

        # Format steps if available
        if "steps" in result and result["steps"]:
            output.append("\n**Step-by-step Solution:**")
            for i, step in enumerate(result["steps"], 1):
                output.append(f"{i}. {step}")

        # Final result
        output.append(f"\n**Result:** `{result.get('result', 'N/A')}`")

        # Statistics special formatting
        if operation == "statistics":
            output.append(self._format_statistics(result))

        return "\n".join(output)

    def _format_statistics(self, result: Dict[str, Any]) -> str:
        """Format statistics results into a readable table-like string."""
        return f"""
| Metric | Value |
|--------|-------|
| Count | {result.get('count', 'N/A')} |
| Mean | {result.get('mean', 'N/A'):.4f} |
| Median | {result.get('median', 'N/A'):.4f} |
| Std Dev | {result.get('std_deviation', 'N/A'):.4f} |
| Variance | {result.get('variance', 'N/A'):.4f} |
| Min | {result.get('min', 'N/A')} |
| Max | {result.get('max', 'N/A')} |
| Range | {result.get('range', 'N/A')} |
"""
