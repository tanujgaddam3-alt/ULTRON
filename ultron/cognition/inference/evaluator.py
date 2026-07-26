from ultron.cognition.reasoning.hypothesis import Hypothesis


class HypothesisEvaluator:
    """
    Scores generated hypotheses.
    """

    def evaluate(
        self,
        hypotheses: list[Hypothesis],
    ) -> None:

        for hypothesis in hypotheses:
            hypothesis.priority = (
                hypothesis.confidence
                - hypothesis.cost
            )