class ConfidenceCalculator:
    """
    Computes overall confidence.
    """

    def calculate(
        self,
        values: list[float],
    ) -> float:

        if not values:
            return 0.0

        return sum(values) / len(values)