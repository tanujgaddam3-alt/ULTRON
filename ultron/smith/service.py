from ultron.smith.collectors.cognitive import (
    CognitiveMetricsCollector,
)

from ultron.smith.storage.repository import (
    MetricsRepository,
)


class SmithService:
    """
    Central performance intelligence service.
    """

    def __init__(
        self,
        repository=None,
    ):

        self.collector = (
            CognitiveMetricsCollector()
        )

        self.repository = (
            repository
            if repository
            else MetricsRepository()
        )


    def analyze_cycle(
        self,
        cycle,
    ):

        metrics = self.collector.collect(
            cycle
        )

        self.repository.save(
            metrics
        )

        return metrics


    def history(self):

        return self.repository.all()
