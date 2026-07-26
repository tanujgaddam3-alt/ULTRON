from __future__ import annotations

from uuid import uuid4

from ultron.domain.understanding import Understanding
from ultron.goals.models import Goal, GoalStatus
from ultron.goals.repository import GoalRepository


class GoalManager:
    """
    Creates and manages long-term goals.
    """

    def __init__(self, repository: GoalRepository):
        self.repository = repository

    def create_goal(
        self,
        title: str,
        description: str = "",
        priority: float = 0.5,
    ) -> Goal:

        goal = Goal(
            id=str(uuid4()),
            title=title,
            description=description,
            priority=priority,
            status=GoalStatus.ACTIVE,
        )

        self.repository.add(goal)

        return goal

    def active_goals(self) -> list[Goal]:
        return self.repository.active()

    def complete(self, goal_id: str) -> None:
        goal = self.repository.get(goal_id)

        if goal is None:
            return

        goal.status = GoalStatus.COMPLETED

    def infer_goal(self, understanding: Understanding) -> Goal:
        """
        Temporary implementation.

        Later this will use intent,
        schemas and memory.
        """

        return self.create_goal(
            title=understanding.intent,
            description=understanding.text,
            priority=0.8,
        )