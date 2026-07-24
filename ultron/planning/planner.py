from ultron.domain.decision import Decision
from ultron.domain.plan import Plan, PlanStep


class Planner:
    """
    Converts a decision into a basic execution plan.
    """

    def create_plan(self, decision: Decision) -> Plan:

        return Plan(
            goal=decision.action,
            steps=[
              PlanStep(
                       order=1,
                       action="open_application",
                       parameters={
                       "application": "code",
                       },
               )  
            ],
        )