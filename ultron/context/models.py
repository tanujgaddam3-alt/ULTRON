from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ultron.cognition.schema.models import ActivatedSchema


@dataclass(slots=True)
class CognitiveContext:
    """
    Unified context for a single reasoning cycle.
    """

    query: str

    schemas: list[ActivatedSchema] = field(default_factory=list)

    memories: dict[str, Any] = field(default_factory=dict)

    world: dict[str, Any] = field(default_factory=dict)

    goals: list[str] = field(default_factory=list)

    predictions: list[str] = field(default_factory=list)

    metadata: dict[str, Any] = field(default_factory=dict)