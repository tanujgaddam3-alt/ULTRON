from ultron.cognition.reasoning.confidence import ConfidenceCalculator
from ultron.cognition.reasoning.hypothesis import Hypothesis


class ReasoningEvaluator:
    """
    Evaluates candidate hypotheses by assigning confidence scores.
    """

    def __init__(self):
        self.confidence = ConfidenceCalculator()

    def evaluate(
        self,
        hypotheses: list[Hypothesis],
    ) -> list[Hypothesis]:

        if not hypotheses:
            return []

        for hypothesis in hypotheses:

            hypothesis.confidence = self.confidence.calculate(
                [hypothesis.confidence]
            )

        return hypotheses