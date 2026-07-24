from ultron.cognition.understanding import UnderstandingEngine
from ultron.core.event_bus import event_bus
from ultron.domain.event import Event, EventType
from ultron.executive.context import ExecutiveContext
from ultron.executive.state import ExecutiveState
from ultron.memory.manager import MemoryManager
from ultron.perception.engine import PerceptionEngine
from ultron.infrastructure.container import container

class Executive:
    """
    Coordinates ULTRON's cognitive pipeline.
    """

    def __init__(self):
        self.state = ExecutiveState.IDLE

        self.memory = container.memory

        self.blackboard = container.blackboard

        self.event_bus = container.event_bus

        self.perception = container.perception

        self.understanding = container.understanding

        self.perception = PerceptionEngine()

        self.understanding = UnderstandingEngine()

    def process(self, text: str):

        self.state = ExecutiveState.PERCEIVING

        perception = self.perception.perceive(text)

        self.memory.sensory.add(perception)

        event_bus.publish(
            Event(
                type=EventType.USER_MESSAGE,
                source="executive",
                payload={
                    "text": text
                },
            )
        )

        self.state = ExecutiveState.UNDERSTANDING

        understanding = self.understanding.understand(
            perception
        )

        context = ExecutiveContext(
            perception=perception,
            understanding=understanding,
        )

        self.memory.working.add(
            {
                "context": context,
            }
        )

        self.state = ExecutiveState.IDLE

        return context