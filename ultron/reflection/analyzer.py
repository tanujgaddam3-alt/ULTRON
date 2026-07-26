from ultron.execution.result import ExecutionResult
from ultron.reflection.result import ReflectionResult


class ReflectionAnalyzer:
    """
    Analyzes execution outcomes.
    """

    def analyze(
        self,
        execution: ExecutionResult,
    ) -> ReflectionResult:

        record = execution.record

        if record.success:

            return ReflectionResult(
                success=True,
                lesson="Execution completed successfully.",
                confidence=1.0,
            )

        return ReflectionResult(
            success=False,
            lesson=record.message,
            confidence=0.5,
        )