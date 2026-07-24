from ultron.domain.decision import Decision


class DecisionSelector:
    """
    Chooses the highest scoring hypothesis.
    """

    def select(self, hypotheses):

        if not hypotheses:
            return None

        best = max(
            hypotheses,
            key=lambda h: h["score"],
        )

        return Decision(
            action=best["action"],
            confidence=best["score"],
            reason="Highest overall score.",
            alternatives=[
                h["action"]
                for h in hypotheses
                if h is not best
            ],
        )