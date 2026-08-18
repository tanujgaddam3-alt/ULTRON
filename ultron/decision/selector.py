from ultron.cognition.reasoning.hypothesis import Hypothesis
from ultron.domain.decision import Decision


class DecisionSelector:
    """
    Chooses the highest scoring hypothesis.
    """


    def select(
        self,
        hypotheses,
    ):

        if not hypotheses:
            return None


        def score(item):

            if isinstance(item, dict):

                return item["score"]

            return item.metadata["score"]


        best = max(
            hypotheses,
            key=score,
        )


        if isinstance(best, dict):

            return Decision(
                action=best["action"],

                # Keep original reasoning confidence.
                # Score is only for ranking.
                confidence=best.get(
                    "confidence",
                    best["score"],
                ),

                reason=(
                    "Highest overall score."
                ),

                alternatives=[
                    h["action"]
                    for h in hypotheses
                    if h is not best
                ],
            )


        return Decision(
            action=best.action,

            # Preserve hypothesis confidence.
            # Do not expose internal ranking score.
            confidence=best.confidence,

            reason=(
                "Highest overall score."
            ),

            alternatives=[
                h.action
                for h in hypotheses
                if h is not best
            ],
        )