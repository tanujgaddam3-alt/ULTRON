from ultron.interfaces.memory import MemoryStore


class SemanticMemory(MemoryStore):
    """
    Stores long-term facts.
    """

    def __init__(self):
        self._facts: dict[str, object] = {}

    def add(self, item):
        if not isinstance(item, dict):
            raise TypeError("SemanticMemory expects a dictionary.")
        self._facts.update(item)

    def get(self):
        return self._facts.copy()

    def clear(self):
        self._facts.clear()