from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import Field

from ultron.domain.base import DomainModel
from ultron.domain.enums import Priority, GoalStatus


class Goal(DomainModel):
    """
    Represents a long-term objective pursued by ULTRON.
    """

    name: str
    description: str = ""

    status: GoalStatus = GoalStatus.PENDING
    priority: Priority = Priority.MEDIUM

    progress: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
    )

    parent_goal: UUID | None = None

    subgoals: list[UUID] = Field(default_factory=list)

    deadline: datetime | None = None

    constraints: list[str] = Field(default_factory=list)

    metadata: dict[str, Any] = Field(default_factory=dict)