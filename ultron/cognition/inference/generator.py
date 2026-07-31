from ultron.cognition.reasoning.hypothesis import Hypothesis
from ultron.cognition.context.models import CognitiveContext
from ultron.domain.action_types import ActionType
class HypothesisGenerator:
    """
    Generates candidate hypotheses.
    """

    def generate(
        self,
        context: CognitiveContext,
    )-> list[Hypothesis]:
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
            [("clarify_request", 1.0)],
        )

      return [
            Hypothesis(
                action=action,
                reasoning=f"Generated from intent '{intent}'.",
                confidence=confidence,
                priority=confidence,
                cost=0.1,
            )
            for action, confidence in candidates
        ]