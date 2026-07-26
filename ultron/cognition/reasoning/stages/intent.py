from ultron.cognition.reasoning.state import ReasoningState

from .base import ReasoningStage


class IntentStage(ReasoningStage):
    """
    Derives the user's intent from the cognitive context.
    """

    def run(
        self,
        state: ReasoningState,
    ) -> ReasoningState:

        text = state.context.understanding.summary.lower()

        if any(word in text for word in ("open", "launch", "start")):
            intent = "open_application"

        elif any(word in text for word in ("remember", "save", "store")):
            intent = "store_memory"

        elif any(word in text for word in ("time", "clock")):
            intent = "query_time"

        elif any(word in text for word in ("weather", "temperature")):
            intent = "query_weather"

        elif any(word in text for word in ("search", "find", "look up")):
            intent = "search"

        else:
            intent = "unknown"

        state.metadata["intent"] = intent

        state.trace.append(
            f"Intent detected: {intent}"
        )

        return state