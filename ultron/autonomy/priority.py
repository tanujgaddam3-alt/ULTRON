class GoalPriorityEngine:
    """
    Calculates goal importance.
    """

    def calculate(
        self,
        goal,
    ) -> float:

        score = 0.0


        # User-defined importance
        score += goal.priority


        # Urgent goals
        if "urgent" in goal.description.lower():

            score += 5


        # Security-related goals
        if "security" in goal.description.lower():

            score += 4


        return score


    def rank(
        self,
        goals: list,
    ) -> list:

        return sorted(
            goals,
            key=self.calculate,
            reverse=True,
        )
