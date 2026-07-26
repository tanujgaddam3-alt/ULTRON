from ultron.cognition.reasoning.state import ReasoningState

from .base import ReasoningStage


class EvaluationStage(ReasoningStage):
    """
    Evaluates generated hypotheses.
    """

    def run(
        self,
        state: ReasoningState,
    ) -> ReasoningState:

        for hypothesis in state.hypotheses:

            hypothesis.priority = (
                hypothesis.confidence - hypothesis.cost
            )

        state.trace.append(
            "Hypotheses evaluated."
        )

        return state