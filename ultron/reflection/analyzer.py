from ultron.execution.result import ExecutionResult
from ultron.reflection.result import ReflectionResult


class ReflectionAnalyzer:
    """
    Analyzes execution outcomes and extracts lessons.
    """

    def analyze(
        self,
        execution: ExecutionResult,
    ) -> ReflectionResult:

        record = execution.record

        if record.success:

            lesson = (
                "Execution succeeded. "
                f"Completed steps: {record.completed_steps}."
            )

            confidence = 1.0

            return ReflectionResult(
                success=True,
                lesson=lesson,
                confidence=confidence,
            )

        lesson = (
            "Execution failed. "
            f"Reason: {record.message}"
        )

        return ReflectionResult(
            success=False,
            lesson=lesson,
            confidence=0.5,
        )