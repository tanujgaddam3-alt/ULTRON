from __future__ import annotations

from ultron.cognition.context.builder import CognitiveContextBuilder
from ultron.cognition.context.models import CognitiveContext
from ultron.cognition.schema.engine import SchemaEngine
from ultron.memory.manager import MemoryManager


class ContextEngine:
    """
    Builds the unified cognitive context for a reasoning cycle.
    """

    def __init__(
        self,
        memory: MemoryManager,
        schema: SchemaEngine,
    ):
        self._memory = memory
        self._schema = schema

    def build(
        self,
        query: str,
        goals: list[str] | None = None,
        world: dict | None = None,
    ) -> CognitiveContext:

        builder = CognitiveContextBuilder()

        builder.begin(query)

        memories = self._memory.recall(query)
        builder.add_memories(memories)

        schemas = self._schema.activate(query)
        builder.add_schemas(schemas)

        builder.add_world(world or {})

        builder.add_goals(goals or [])

        return builder.build()