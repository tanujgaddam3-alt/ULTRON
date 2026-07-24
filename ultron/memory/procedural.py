from ultron.interfaces.memory import MemoryStore


class ProceduralMemory(MemoryStore):
    """
    Stores learned procedures and workflows.
    """

    def __init__(self):
        self._procedures: dict[str, list[str]] = {}

    def add(self, item):
        if not isinstance(item, dict):
            raise TypeError("ProceduralMemory expects a dictionary.")
        self._procedures.update(item)

    def get(self):
        return self._procedures.copy()

    def clear(self):
        self._procedures.clear()