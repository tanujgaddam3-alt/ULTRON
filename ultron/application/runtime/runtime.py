from .cycle import CognitiveCycle
from .events import RuntimeEvent
from .state import RuntimeState


class CognitiveRuntime:

    def __init__(self):

        self.state = RuntimeState()

    def run_cycle(
        self,
        event: RuntimeEvent,
    ) -> CognitiveCycle:

        cycle = CognitiveCycle(
            event=event,
        )

        self.state.cycle_count += 1

        self.state.last_cycle = cycle

        return cycle