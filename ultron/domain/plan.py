from enum import Enum

from pydantic import Field

from .base import DomainModel


class PlanStatus(str, Enum):
    DRAFT = "draft"
    READY = "ready"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Plan(DomainModel):
    goal_id: str

    task_ids: list[str] = Field(default_factory=list)

    strategy: str = "sequential"

    status: PlanStatus = PlanStatus.DRAFT

    progress: float = Field(default=0.0, ge=0.0, le=1.0)