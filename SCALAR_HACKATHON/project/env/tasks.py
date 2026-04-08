"""Task definitions for the AI Work Assistant Environment."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Task:
    """Structured task data used by the environment and grader."""

    name: str
    difficulty: int
    reward: float
    description: str
    input_data: object
    expected_output: Dict[str, object]


def get_default_tasks() -> List[Task]:
    """Return the three beginner-friendly tasks for this project."""

    return [
        Task(
            name="email_triage",
            difficulty=1,
            reward=1.0,
            description="Classify a refund complaint email and assign a priority.",
            input_data=(
                "Hello, I was charged twice for my recent order and still have not "
                "received my refund. Please fix this today."
            ),
            expected_output={
                "classification": "refund_request",
                "priority": "high",
            },
        ),
        Task(
            name="data_cleaning",
            difficulty=2,
            reward=2.0,
            description="Clean a small dataset by removing duplicates and filling missing values.",
            input_data=[
                {"id": 1, "name": "Alice", "email": "alice@example.com"},
                {"id": 1, "name": "Alice", "email": "alice@example.com"},
                {"id": 2, "name": "Bob", "email": ""},
                {"id": 3, "name": "", "email": "carol@example.com"},
            ],
            expected_output={
                "cleaned_data": [
                    {"id": 1, "name": "Alice", "email": "alice@example.com"},
                    {"id": 2, "name": "Bob", "email": "unknown@example.com"},
                    {"id": 3, "name": "Unknown", "email": "carol@example.com"},
                ]
            },
        ),
        Task(
            name="customer_support",
            difficulty=2,
            reward=1.5,
            description="Write a polite response to an angry customer message.",
            input_data=(
                "This is the second time your app has crashed during checkout. "
                "I am very frustrated and want this fixed now."
            ),
            expected_output={
                "response": (
                    "I am sorry for the frustration. Thank you for reporting this issue. "
                    "We are looking into it right away and will help resolve your checkout problem."
                )
            },
        ),
    ]
