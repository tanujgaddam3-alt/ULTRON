from ultron.cognition.inference.engine import InferenceEngine
from ultron.cognition.reasoning.state import ReasoningState

from .base import ReasoningStage


class HypothesisStage(ReasoningStage):
    """
    Delegates hypothesis generation to the InferenceEngine.
    """

    def __init__(self):
        self.engine = InferenceEngine()

    def run(
        self,
        state: ReasoningState,
    ) -> ReasoningState:

        state.hypotheses = self.engine.infer(
        state.context
    )

        state.trace.append(
            f"{len(state.hypotheses)} hypotheses inferred."
        )

        return state