from ultron.domain.plan import Plan
from ultron.execution.dispatcher import Dispatcher
from ultron.execution.router import ActionRouter
from ultron.execution.permission import ExecutionPermission
from ultron.execution.audit import ExecutionAuditor
from ultron.execution.recovery import RecoveryManager

class Executor:
    """
    Executes plan steps using registered skills.
    """

    def __init__(self):

        self.router = ActionRouter()

        self.dispatcher = Dispatcher(
            self.router.skills
        )

        self.permission = ExecutionPermission()

        self.auditor = ExecutionAuditor()

        self.recovery = RecoveryManager()


    def execute(
        self,
        plan: Plan,
    ):

        completed = 0

        for step in plan.steps:

            try:

                self.permission.check(
                    step.action,
                    **step.parameters,
                )


                self.router.resolve(
                    step.action
                )


                self.dispatcher.dispatch(
                    step.action,
                    **step.parameters,
                )


            
                self.auditor.record(
                    action=step.action,
                    parameters=step.parameters,
                    success=True,
                    message="Executed successfully",
                )


                step.completed = True

                completed += 1


            except Exception as error:

              self.auditor.record(
        action=step.action,
        parameters=step.parameters,
        success=False,
        message=str(error),
    )


              recovery = self.recovery.recover(
        step.action,
        error,
    )


              step.completed = False

              break


        return completed