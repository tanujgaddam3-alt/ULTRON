from pydantic import Field

from ultron.domain.base import DomainModel
from ultron.domain.understanding import Understanding


class ReasoningContext(DomainModel):
    """
    Input to the reasoning pipeline.
    """

    understanding: Understanding

    retrieved_facts: list[str] = Field(default_factory=list)

    retrieved_episodes: list[str] = Field(default_factory=list)

    active_goal: str | None = None