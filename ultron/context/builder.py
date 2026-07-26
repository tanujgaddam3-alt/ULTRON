from __future__ import annotations

from ultron.cognition.context.models import CognitiveContext


class CognitiveContextBuilder:
    """
    Incrementally constructs a CognitiveContext.
    """

    def __init__(self):
        self._context: CognitiveContext | None = None

    def begin(
        self,
        query: str,
    ) -> None:

        self._context = CognitiveContext(query=query)

    def add_memories(
        self,
        memories,
    ) -> None:

        self._context.memories = memories

    def add_schemas(
        self,
        schemas,
    ) -> None:

        self._context.schemas = schemas

    def add_world(
        self,
        world,
    ) -> None:

        self._context.world = world

    def add_goals(
        self,
        goals,
    ) -> None:

        self._context.goals = goals

    def add_predictions(
        self,
        predictions,
    ) -> None:

        self._context.predictions = predictions

    def build(
        self,
    ) -> CognitiveContext:

        if self._context is None:
            raise RuntimeError("Context has not been started.")

        context = self._context
        self._context = None

        return context