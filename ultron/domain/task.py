from datetime import UTC, datetime
from uuid import uuid4

from pydantic import Field

from .base import DomainModel
from .enums import Priority, TaskStatus


class Task(DomainModel):
    """
    Executable unit of work.
    """

    id: str = Field(default_factory=lambda: str(uuid4()))

    goal_id: str

    title: str

    description: str = ""

    status: TaskStatus = TaskStatus.PENDING

    priority: Priority = Priority.MEDIUM

    dependencies: list[str] = Field(default_factory=list)

    assigned_skill: str | None = None

    retries: int = 0

    max_retries: int = 3

    progress: float = Field(
        default=0,
        ge=0,
        le=100,
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    completed_at: datetime | None = None