from pydantic import Field

from ultron.domain.base import DomainModel

from .hypothesis import Hypothesis


class ReasoningResult(DomainModel):
    selected: Hypothesis

    candidates: list[Hypothesis] = Field(default_factory=list)

    confidence: float = 0.0