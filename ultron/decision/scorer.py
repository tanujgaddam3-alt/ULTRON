class DecisionScorer:
    """
    Assigns a score to each hypothesis.
    """

    def score(self, hypotheses):

        scored = []

        for hypothesis in hypotheses:

            scored.append(
                {
                    **hypothesis,
                    "score": hypothesis["confidence"],
                }
            )

        return scored