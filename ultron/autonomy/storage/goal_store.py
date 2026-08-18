from ultron.autonomy.goals import (
    AutonomousGoal,
)


class GoalStore:
    """
    Stores ULTRON autonomous goals.
    """

    def __init__(self):

        self.goals = []


    def add(
        self,
        goal: AutonomousGoal,
    ):

        self.goals.append(
            goal
        )

        return goal


    def active(
        self,
    ):

        return [
            goal
            for goal in self.goals
            if goal.status == "active"
        ]


    def complete(
        self,
        goal_id: str,
    ):

        for goal in self.goals:

            if goal.id == goal_id:

                goal.status = "completed"

                return goal

        return None
