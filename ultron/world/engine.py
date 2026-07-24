from ultron.world.observer import WorldObserver
from ultron.world.state import WorldState


class WorldEngine:
    """
    Maintains ULTRON's world model.
    """

    def __init__(self):
        self.state = WorldState()
        self.observer = WorldObserver()

    def refresh(self):

        snapshot = self.observer.observe()

        self.state.update(snapshot)

        return snapshot