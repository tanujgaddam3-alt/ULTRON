from ultron.cognition.reasoning.hypothesis import Hypothesis
from ultron.cognition.context.models import CognitiveContext
from ultron.domain.action_types import ActionType


class HypothesisGenerator:
    """
    Generates candidate hypotheses from cognitive context.

    Uses:
    - detected intent
    - activated schemas
    - available memories

    """

    def generate(
        self,
        context: CognitiveContext,
    ) -> list[Hypothesis]:

        intent = (
            context.metadata.get("intent")
            or context.understanding.context.get("intent")
            or "unknown"
        )

        mapping = {
            "open_application": [
                (ActionType.OPEN_APPLICATION, 0.95),
            ],
            "store_memory": [
                (ActionType.LEARN, 0.95),
            ],
            "query_time": [
                (ActionType.RESPOND, 0.95),
            ],
            "query_weather": [
                (ActionType.SEARCH_WEB, 0.95),
            ],
            "search": [
                (ActionType.SEARCH_WEB, 0.90),
            ],
            "unknown": [
                (ActionType.ASK_CLARIFICATION, 1.00),
            ],
        }

        candidates = mapping.get(
            intent,
            [
                (
                    ActionType.ASK_CLARIFICATION,
                    1.0,
                )
            ],
        )

        schema_support = len(
            context.schemas
        )

        memory_support = bool(
            context.memories
        )

        hypotheses = []

        for action, confidence in candidates:

            bonus = 0.0

            if schema_support:
                bonus += min(
                    0.03 * schema_support,
                    0.10,
                )

            if memory_support:
                bonus += 0.02

            final_confidence = min(
                confidence + bonus,
                1.0,
            )

            hypotheses.append(
                Hypothesis(
                    action=action,
                    reasoning=(
                        f"Generated from intent '{intent}'. "
                        f"Schema support: {schema_support}. "
                        f"Memory support: {memory_support}."
                    ),
                    confidence=final_confidence,
                    priority=final_confidence,
                    cost=0.1,
                    metadata={
                        "intent": intent,
                        "schema_count": schema_support,
                        "memory_used": memory_support,
                    },
                )
            )

        return hypotheses