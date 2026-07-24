from ultron.world.models import WorldSnapshot


class WorldState:
    """
    Stores the latest known world snapshot.
    """

    def __init__(self):
        self.snapshot = WorldSnapshot()

    def update(self, snapshot: WorldSnapshot):
        self.snapshot = snapshot

    def get(self):
        return self.snapshot