from ultron.domain.plan import Plan
from ultron.domain.execution import ExecutionRecord

from ultron.execution.dispatcher import Dispatcher
from ultron.execution.executor import Executor
from ultron.execution.monitor import ExecutionMonitor
from ultron.execution.result import ExecutionResult
from ultron.planning.result import PlanningResult

class ExecutionEngine:
    """
    Executes validated plans.
    """

    def __init__(self):
        self.dispatcher = Dispatcher()
        self.executor = Executor()
        self.monitor = ExecutionMonitor()

    def execute(self, plan) -> ExecutionResult:

     if isinstance(plan, PlanningResult):
        plan = plan.plan

     self.monitor.started()

     completed = 0

     for step in plan.steps:
         print("ExecutionEngine.execute()")

         self.dispatcher.dispatch(
             step.action,
             **step.parameters,
          )

         step.completed = True
 
         completed += 1
 
         self.monitor.completed()

         return ExecutionResult(
            record=ExecutionRecord(
            success=True,
            completed_steps=completed,
            message="Execution completed successfully.",
        )
)