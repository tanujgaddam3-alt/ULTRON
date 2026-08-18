from .models import (
    SemanticMemoryItem,
    MemoryAssociation,
)

from .manager import (
    SemanticMemoryManager,
)

from .repository import (
    SemanticMemoryRepository,
)

class SemanticMemory:
    """
    Backward compatible semantic memory store.

    Temporary bridge between old MemoryManager
    and new semantic memory architecture.
    """


    def __init__(self):

        self.memories = []


    def add(
        self,
        memory,
    ):

        self.memories.append(
            memory
        )

        return memory


    def recall(
        self,
        query: str,
    ):

        query = query.lower()

        results = []

        for memory in self.memories:

            text = str(memory).lower()

            if query in text:

                results.append(memory)


        return results


    def search(
        self,
        query: str,
    ):

        return self.recall(query)