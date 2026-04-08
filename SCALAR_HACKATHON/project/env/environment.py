"""Environment logic for the AI Work Assistant project."""

from __future__ import annotations

import random
from typing import Dict, List, Tuple

from .grader import TaskGrader
from .tasks import Task, get_default_tasks


class AIWorkEnv:
    """A simple RL environment for assistant-style work tasks.

    The environment keeps a current task and a progress value from 0.0 to 1.0.
    Actions are intentionally simple:

    - 0: ignore the task
    - 1: work on the task
    - 2: ask for help
    """

    def __init__(self, seed: int = 42) -> None:
        self.random = random.Random(seed)
        self.grader = TaskGrader()
        self.task_pool: List[Task] = get_default_tasks()
        self.current_task: Task | None = None
        self.progress = 0.0
        self.context: List[str] = []

    def reset(self) -> Dict[str, object]:
        """Start a new episode with a random task."""

        self.current_task = self.random.choice(self.task_pool)
        self.progress = 0.0
        self.context = [f"Task selected: {self.current_task.name}"]
        return self.get_state()

    def step(self, action: int) -> Tuple[Dict[str, object], float, bool, Dict[str, object]]:
        """Apply an action, grade it, and return the next environment state."""

        if self.current_task is None:
            raise RuntimeError("Call reset() before step().")

        # Progress updates are deterministic so the environment is easy to learn.
        progress_gain = self._progress_from_action(action)
        self.progress = min(1.0, self.progress + progress_gain)

        grade_result = self.grader.grade(self.current_task, action)
        done = self.progress >= 1.0

        self.context.append(f"Action {action} applied")
        self.context.append(grade_result["feedback"])

        info = {
            "action": action,
            "progress_gain": progress_gain,
            "feedback": grade_result["feedback"],
            "task_completed": done,
        }

        return self.get_state(), float(grade_result["reward"]), done, info

    def get_state(self) -> Dict[str, object]:
        """Return the current observation dictionary."""

        if self.current_task is None:
            return {
                "task_type": "",
                "input": "",
                "context": [],
                "progress": 0.0,
            }

        return {
            "task_type": self.current_task.name,
            "input": self.current_task.input_data,
            "context": list(self.context),
            "progress": round(self.progress, 2),
        }

    def _progress_from_action(self, action: int) -> float:
        """Map each action to a fixed progress update."""

        if action == 1:
            return 0.5
        if action == 2:
            return 0.25
        if action == 0:
            return 0.0
        return 0.0

# Backward-compatible alias for older imports in this project.
AIWorkAssistantEnvironment = AIWorkEnv
