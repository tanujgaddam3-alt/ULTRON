from ultron.cognition.reasoning.hypothesis import Hypothesis
from ultron.cognition.context.models import CognitiveContext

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
                ("open_vscode", 0.95),
                ("open_terminal", 0.80),
                ("open_files", 0.65),
            ],
            "store_memory": [
                ("save_memory", 0.95),
            ],
            "query_time": [
                ("get_time", 0.95),
            ],
            "query_weather": [
                ("get_weather", 0.95),
            ],
            "search": [
                ("web_search", 0.90),
                ("knowledge_search", 0.75),
            ],
            "unknown": [
                ("clarify_request", 1.00),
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