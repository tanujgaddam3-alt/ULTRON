from pydantic import Field

from ultron.domain.base import DomainModel


class Hypothesis(DomainModel):
    """
    One possible solution.
    """

    description: str

    reasoning: str

    confidence: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
    )