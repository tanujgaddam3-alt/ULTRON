from datetime import UTC, datetime
from uuid import uuid4

from pydantic import BaseModel, Field


class AutonomousGoal(BaseModel):
    """
    Represents a long-term ULTRON objective.
    """

    id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    description: str

    priority: int = 1

    status: str = "active"

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )
