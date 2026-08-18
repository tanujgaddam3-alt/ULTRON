from typing import Any

from ultron.interfaces.memory import MemoryStore


class SemanticMemory(MemoryStore):
    """
    Stores long-term factual knowledge.
    """

    def __init__(self):
        self._facts: dict[str, dict[str, Any]] = {}

    def add(
    self,
    item: dict[str, Any],
) -> None:

     if not isinstance(item, dict):
        raise TypeError(
            "SemanticMemory expects a dictionary."
        )

     for key, value in item.items():

        self._facts[key] = {
            "value": value,
            "confidence": 1.0,
            "source": "unknown",
        }

    def get(
        self,
    ) -> dict[str, Any]:
        return self._facts.copy()

    def recall(
    self,
    query: str,
) -> dict[str, Any]:

     query = query.lower()

     return {
        key: data
        for key, data in self._facts.items()
        if query in key.lower()
        or query in str(data["value"]).lower()
    }
    def add_knowledge(
    self,
    key: str,
    value: Any,
    confidence: float = 1.0,
    source: str = "learning",
) -> None:

     self._facts[key] = {
        "value": value,
        "confidence": confidence,
        "source": source,
    }

    def clear(
        self,
    ) -> None:
        self._facts.clear()