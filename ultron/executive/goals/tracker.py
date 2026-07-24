from ultron.domain.goal import Goal


class GoalTracker:
    """
    Tracks goal progress.
    """

    def update_progress(
        self,
        goal: Goal,
        progress: float,
    ) -> Goal:

        goal.progress = progress

        return goal