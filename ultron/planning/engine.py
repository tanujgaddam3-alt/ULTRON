from ultron.domain.decision import Decision

from ultron.planning.optimizer import PlanOptimizer
from ultron.planning.planner import Planner
from ultron.planning.result import PlanningResult
from ultron.planning.validator import PlanValidator
from ultron.decision.result import DecisionResult

class PlanningEngine:
    """
    Converts decisions into validated execution plans.
    """

    def __init__(self):
        self.planner = Planner()
        self.validator = PlanValidator()
        self.optimizer = PlanOptimizer()

    def plan(self, decision) -> PlanningResult:

        if isinstance(decision, DecisionResult):
           decision = decision.decision

        plan = self.planner.create_plan(decision)

        plan = self.optimizer.optimize(plan)

        valid = self.validator.validate(plan)

        return PlanningResult(
               plan=plan,
               valid=valid,
        )