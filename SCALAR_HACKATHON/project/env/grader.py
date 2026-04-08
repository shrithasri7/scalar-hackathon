"""Deterministic grading logic for the AI Work Assistant Environment."""

from __future__ import annotations

from typing import Any, Dict

from .tasks import Task


def grade(task_type: str, action_output: object, expected_output: Dict[str, object]) -> float:
    """Return a score between 0.0 and 1.0 for a task output."""

    score = 0.0

    if task_type == "email_triage":
        score = _grade_email(action_output, expected_output)
    elif task_type == "data_cleaning":
        score = _grade_data_cleaning(action_output, expected_output)
    elif task_type == "customer_support":
        score = _grade_customer_support(action_output, expected_output)

    score = min(score, 1.0)
    score = max(score, 0.0)
    return float(score)


def _grade_email(action_output: object, expected_output: Dict[str, object]) -> float:
    """Grade email classification with partial credit."""

    if not isinstance(action_output, dict):
        return 0.0

    score = 0.0

    if action_output.get("classification") == expected_output.get("classification"):
        score += 0.5

    if action_output.get("priority") == expected_output.get("priority"):
        score += 0.5

    score = min(score, 1.0)
    score = max(score, 0.0)
    return float(score)


def _grade_data_cleaning(action_output: object, expected_output: Dict[str, object]) -> float:
    """Grade cleaned tabular data using record-by-record matching."""

    if not isinstance(action_output, dict):
        return 0.0

    predicted = action_output.get("cleaned_data")
    expected = expected_output.get("cleaned_data")

    if not isinstance(predicted, list) or not isinstance(expected, list) or not expected:
        return 0.0

    matches = 0
    for index, expected_row in enumerate(expected):
        if index < len(predicted) and predicted[index] == expected_row:
            matches += 1

    score = round(matches / len(expected), 2)
    score = min(score, 1.0)
    score = max(score, 0.0)
    return float(score)


def _grade_customer_support(action_output: object, expected_output: Dict[str, object]) -> float:
    """Grade customer support replies using a few polite keywords."""

    if not isinstance(action_output, dict):
        return 0.0

    reply = str(action_output.get("response", "")).lower()
    if not reply:
        return 0.0

    score = 0.0

    polite_keywords = ["sorry", "help"]
    for keyword in polite_keywords:
        if keyword in reply:
            score += 0.4

    expected_reply = str(expected_output.get("response", "")).lower()
    if "thank you" in reply and "thank you" in expected_reply:
        score += 0.2

    score = round(score, 2)
    score = min(score, 1.0)
    score = max(score, 0.0)
    return float(score)


class TaskGrader:
    """Small wrapper class used by the environment."""

    def grade(self, task: Task, action_output: Any) -> Dict[str, object]:
        """Return a score and feedback for a task attempt."""

        normalized_output = self._normalize_output(task, action_output)
        score = grade(task.name, normalized_output, task.expected_output)

        return {
            "success": score >= 0.8,
            "reward": float(score),
            "score": float(score),
            "feedback": self._feedback_message(task.name, score),
        }

    def _normalize_output(self, task: Task, action_output: Any) -> Dict[str, object]:
        """Convert simple integer actions into deterministic example outputs."""

        if isinstance(action_output, dict):
            return action_output

        if action_output == 1:
            return dict(task.expected_output)

        if action_output == 2:
            if task.name == "email_triage":
                return {
                    "classification": task.expected_output.get("classification"),
                    "priority": "medium",
                }
            if task.name == "data_cleaning":
                expected_rows = task.expected_output.get("cleaned_data", [])
                return {"cleaned_data": expected_rows[:2]}
            if task.name == "customer_support":
                return {"response": "Sorry for the issue. I will help you."}

        return {}

    def _feedback_message(self, task_type: str, score: float) -> str:
        """Create a short deterministic feedback message."""

        if score == 1.0:
            return f"{task_type} solved correctly."
        if score >= 0.5:
            return f"{task_type} partially correct."
        return f"{task_type} needs improvement."
