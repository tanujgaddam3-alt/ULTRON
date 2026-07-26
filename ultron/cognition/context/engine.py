from __future__ import annotations

from ultron.cognition.attention.engine import AttentionEngine
from ultron.cognition.context.builder import CognitiveContextBuilder
from ultron.cognition.context.models import CognitiveContext
from ultron.cognition.schema.engine import SchemaEngine
from ultron.domain.understanding import Understanding
from ultron.goals.manager import GoalManager
from ultron.memory.manager import MemoryManager


class ContextEngine:
    """
    Builds the CognitiveContext used by
    every reasoning cycle.
    """

    def __init__(
        self,
        memory_manager: MemoryManager,
        goal_manager: GoalManager,
        schema_engine: SchemaEngine,
        attention_engine: AttentionEngine,
    ):
        self.memory = memory_manager
        self.goals = goal_manager
        self.schemas = schema_engine
        self.attention = attention_engine

    def build(
        self,
        understanding: Understanding,
    ) -> CognitiveContext:

        query = understanding.summary

        goals = self.goals.active_goals()

        memories = self.memory.recall(query)

        schemas = self.schemas.activate(query)

        attention = {}

        return (
            CognitiveContextBuilder()
            .begin(query, understanding)
            .goals(goals)
            .memories(memories)
            .schemas(schemas)
            .attention(attention)
            .build()
        )