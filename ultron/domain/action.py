from typing import Any

from pydantic import Field

from .base import DomainModel


class Action(DomainModel):
    skill: str

    parameters: dict[str, Any] = Field(default_factory=dict)