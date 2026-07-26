from typing import Any

from ultron.memory.episodic import EpisodicMemory
from ultron.memory.procedural import ProceduralMemory
from ultron.memory.semantic import SemanticMemory
from ultron.memory.sensory import SensoryMemory
from ultron.memory.working import WorkingMemory


class MemoryManager:
    """
    Central access point for all memory systems.
    """

    def __init__(self):
        self.sensory = SensoryMemory()
        self.working = WorkingMemory()
        self.episodic = EpisodicMemory()
        self.semantic = SemanticMemory()
        self.procedural = ProceduralMemory()

    def recall(
        self,
        query: str,
    ) -> dict[str, Any]:
        """
        Retrieve relevant information from every memory system.
        """

        return {
            "working": self.working.recall(query),
            "episodic": self.episodic.recall(query),
            "semantic": self.semantic.recall(query),
            "procedural": self.procedural.recall(query),
        }

    def clear_all(self):
        self.sensory.clear()
        self.working.clear()
        self.episodic.clear()
        self.semantic.clear()
        self.procedural.clear()