from ultron.domain.goal import Goal
from ultron.domain.enums import GoalStatus


class GoalEvaluator:
    """
    Updates goal status based on progress.
    """

    def evaluate(
        self,
        goal: Goal,
    ) -> Goal:

        if goal.progress >= 100:
            goal.status = GoalStatus.COMPLETED

        elif goal.progress > 0:
            goal.status = GoalStatus.ACTIVE

        return goal