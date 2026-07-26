from __future__ import annotations

from enum import Enum
from pydantic import Field

from ultron.domain.base import DomainModel


class GoalStatus(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"


class Goal(DomainModel):
    """
    Represents an objective ULTRON is trying to achieve.
    """

    id: str

    title: str

    description: str = ""

    priority: float = 0.5

    status: GoalStatus = GoalStatus.PENDING

    parent_goal: str | None = None

    metadata: dict[str, object] = Field(default_factory=dict)