from ultron.execution.result import ExecutionResult
from ultron.reflection.analyzer import ReflectionAnalyzer
from ultron.reflection.result import ReflectionResult


class ReflectionEngine:
    """
    Reflects on completed execution.
    """

    def __init__(self):

        self.analyzer = ReflectionAnalyzer()

    def reflect(
        self,
        execution: ExecutionResult,
    ) -> ReflectionResult:

        return self.analyzer.analyze(execution)