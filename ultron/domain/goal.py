from datetime import datetime
from uuid import uuid4

from pydantic import Field

from .base import DomainModel
from .enums import GoalStatus, Priority
from datetime import datetime, UTC


class Goal(DomainModel):

    id: str = Field(default_factory=lambda: str(uuid4()))

    name: str

    description: str = ""

    status: GoalStatus = GoalStatus.PENDING

    priority: Priority = Priority.MEDIUM

    progress: float = Field(
        default=0.0,
        ge=0,
        le=100,
    )

    parent_goal: str | None = None

    child_goals: list[str] = Field(default_factory=list)

    success_criteria: list[str] = Field(default_factory=list)

    constraints: list[str] = Field(default_factory=list)

    created_at: datetime = Field(
           default_factory=lambda: datetime.now(UTC)
    )

    completed_at: datetime | None = None