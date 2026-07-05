from typing import Tuple


def get_score_color(score: float) -> Tuple[str, str]:
    """Return (text_color, background_color) for a 0–100 score."""
    if score >= 80:
        return "#2e7d32", "#e8f5e9"  # green
    if score >= 60:
        return "#f57c00", "#fff3e0"  # orange
    return "#c62828", "#ffebee"      # red


def get_score_emoji(score: float) -> str:
    """
    Returns a professional score label.
    (Function name kept unchanged for compatibility.)
    """
    if score >= 90:
        return "Excellent"
    if score >= 80:
        return "Strong"
    if score >= 70:
        return "Good"
    if score >= 60:
        return "Needs Improvement"
    return "Poor"


def get_severity_style(severity: str) -> Tuple[str, str, str]:
    """
    Return (label, text_color, background_color) for an IssueDetail severity.
    """
    level = (severity or "").lower()

    if level in ("critical", "high"):
        return "Critical", "#c62828", "#ffebee"

    if level == "medium":
        return "Medium", "#f57c00", "#fff3e0"

    return "Low", "#2e7d32", "#e8f5e9"