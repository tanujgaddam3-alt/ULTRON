from typing import Any

from ultron.interfaces.memory import MemoryStore


class SemanticMemory(MemoryStore):
    """
    Stores long-term factual knowledge.
    """

    def __init__(self):
        self._facts: dict[str, Any] = {}

    def add(
        self,
        item: dict[str, Any],
    ) -> None:

        if not isinstance(item, dict):
            raise TypeError("SemanticMemory expects a dictionary.")

        self._facts.update(item)

    def get(
        self,
    ) -> dict[str, Any]:
        return self._facts.copy()

    def recall(
        self,
        query: str,
    ) -> dict[str, Any]:
        """
        Retrieve facts relevant to a query.
        """

        query = query.lower()

        return {
            key: value
            for key, value in self._facts.items()
            if query in key.lower()
            or query in str(value).lower()
        }

    def clear(
        self,
    ) -> None:
        self._facts.clear()