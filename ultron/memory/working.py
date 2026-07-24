from ultron.interfaces.memory import MemoryStore


class WorkingMemory(MemoryStore):
    """
    Stores the current context and active reasoning state.
    """

    def __init__(self):
        self._state: dict[str, object] = {}

    def add(self, item):
        if not isinstance(item, dict):
            raise TypeError("WorkingMemory expects a dictionary.")
        self._state.update(item)

    def get(self):
        return self._state.copy()

    def clear(self):
        self._state.clear()