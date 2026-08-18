from ultron.domain.execution import ExecutionRecord

from ultron.execution.executor import Executor
from ultron.execution.monitor import ExecutionMonitor
from ultron.execution.result import ExecutionResult
from ultron.planning.result import PlanningResult


class ExecutionEngine:
    """
    Executes validated plans.
    """

    def __init__(self):

        self.executor = Executor()
        self.monitor = ExecutionMonitor()


    def execute(
        self,
        plan,
    ) -> ExecutionResult:

        if isinstance(
            plan,
            PlanningResult,
        ):
            plan = plan.plan


        self.monitor.started()


        completed = self.executor.execute(
            plan
        )


        success = (
            completed == len(plan.steps)
        )


        if success:
            self.monitor.completed()

            message = (
                "Execution completed successfully."
            )

        else:
            message = (
                "Execution failed."
            )


        return ExecutionResult(
            record=ExecutionRecord(
                success=success,

                completed_steps=completed,

                message=message,
            )
        )