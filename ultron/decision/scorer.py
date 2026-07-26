from ultron.cognition.reasoning.hypothesis import Hypothesis


class DecisionScorer:
    """
    Assigns a score to each hypothesis.
    """

    def score(self, hypotheses):

        scored = []

        for hypothesis in hypotheses:

            if isinstance(hypothesis, dict):

                item = dict(hypothesis)
                item["score"] = item["confidence"]
                scored.append(item)

            elif isinstance(hypothesis, Hypothesis):

                hypothesis.metadata["score"] = hypothesis.confidence
                scored.append(hypothesis)

            else:
                raise TypeError(
                    f"Unsupported hypothesis type: {type(hypothesis)}"
                )

        return scored