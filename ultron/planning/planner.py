from ultron.domain.decision import Decision
from ultron.domain.plan import Plan, PlanStep
from ultron.domain.action_types import ActionType
from ultron.planning.strategy import PlanningStrategy


class Planner:
    """
    Converts decisions into execution plans.

    Planning strategies:
    - sequential
    - hierarchical
    - reactive
    """


    def create_plan(
        self,
        decision: Decision,
        strategy: PlanningStrategy = PlanningStrategy.SEQUENTIAL,
    ) -> Plan:

        if strategy == PlanningStrategy.HIERARCHICAL:

            return self._hierarchical_plan(
                decision
            )


        if strategy == PlanningStrategy.REACTIVE:

            return self._reactive_plan(
                decision
            )


        return self._sequential_plan(
            decision
        )



    def _sequential_plan(
        self,
        decision: Decision,
    ) -> Plan:

        step = self._create_step(
            decision.action
        )

        return Plan(
            goal=decision.action,
            steps=[step],
        )



    def _hierarchical_plan(
        self,
        decision: Decision,
    ) -> Plan:

        steps = []

        steps.append(
            PlanStep(
                order=1,
                action="analyze_goal",
                parameters={},
            )
        )


        steps.append(
            self._create_step(
                decision.action,
                order=2,
            )
        )


        return Plan(
            goal=decision.action,
            steps=steps,
        )



    def _reactive_plan(
        self,
        decision: Decision,
    ) -> Plan:

        steps = [
            PlanStep(
                order=1,
                action="check_environment",
                parameters={},
            ),

            self._create_step(
                decision.action,
                order=2,
            ),
        ]


        return Plan(
            goal=decision.action,
            steps=steps,
        )



    def _create_step(
        self,
        action,
        order: int = 1,
    ) -> PlanStep:

        parameters = {}

        if action == ActionType.OPEN_APPLICATION:

            parameters = {
                "application": "code",
            }


        return PlanStep(
            order=order,

            action=(
                action.value
                if hasattr(action, "value")
                else str(action)
            ),

            parameters=parameters,
        )