from ultron.smith.models.metrics import (
    CognitiveMetrics,
)


class MetricsRepository:
    """
    Stores Smith performance history.
    """

    def __init__(self):

        self._records: list[
            CognitiveMetrics
        ] = []


    def save(
        self,
        metrics: CognitiveMetrics,
    ):

        self._records.append(
            metrics
        )

        return metrics


    def all(
        self,
    ) -> list[CognitiveMetrics]:

        return self._records.copy()


    def latest(
        self,
    ) -> CognitiveMetrics | None:

        if not self._records:
            return None

        return self._records[-1]
