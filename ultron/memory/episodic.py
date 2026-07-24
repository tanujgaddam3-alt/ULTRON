from ultron.domain.experience import Experience
from ultron.interfaces.memory import MemoryStore


class EpisodicMemory(MemoryStore):
    """
    Stores experiences.
    """

    def __init__(self):
        self._episodes: list[Experience] = []

    def add(self, item: Experience):
        self._episodes.append(item)

    def get(self):
        return self._episodes.copy()

    def clear(self):
        self._episodes.clear()