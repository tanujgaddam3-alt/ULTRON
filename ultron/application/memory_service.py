from ultron.infrastructure.container import container


class MemoryService:

    def __init__(self):

        self.memory = container.memory

    def remember(self, item):

        self.memory.semantic.store(item)

    def recall(self):

        return self.memory.semantic.retrieve_all()