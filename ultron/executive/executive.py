from ultron.domain.event import Event, EventType
from ultron.executive.context import ExecutiveContext
from ultron.executive.state import ExecutiveState
from ultron.core.event_bus import event_bus
from ultron.infrastructure.container import container


class Executive:
    """
    Coordinates ULTRON's cognitive pipeline.
    """

    def __init__(self):
        self.state = ExecutiveState.IDLE

        # Core systems
        self.memory = container.memory
        self.blackboard = container.blackboard
        self.world = container.world

        # Cognitive engines
        self.perception = container.perception
        self.understanding = container.understanding

    def process(self, text: str):
        """
        Process a user request through the cognitive pipeline.
        """

        # --------------------------------------------------
        # Refresh ULTRON's understanding of the environment
        # --------------------------------------------------
        world = self.world.refresh()

        # Store world snapshot in the blackboard
       # self.blackboard.update(world=world)
         
        # --------------------------------------------------
        # Perception
        # --------------------------------------------------
        self.state = ExecutiveState.PERCEIVING

        perception = self.perception.perceive(text)

        self.memory.sensory.add(perception)

        event_bus.publish(
            Event(
                type=EventType.USER_MESSAGE,
                source="executive",
                payload={
                    "text": text,
                },
            )
        )

        # --------------------------------------------------
        # Understanding
        # --------------------------------------------------
        self.state = ExecutiveState.UNDERSTANDING

        understanding = self.understanding.understand(
            perception
        )

        # --------------------------------------------------
        # Create executive context
        # --------------------------------------------------
        context = ExecutiveContext(
            perception=perception,
            understanding=understanding,
        )

        # Store in working memory
        self.memory.working.add(
            {
                "context": context,
            }
        )

        # Store latest perception & understanding
        self.blackboard.update(
            perception=perception,
            understanding=understanding,
        )

        self.state = ExecutiveState.IDLE

        return context