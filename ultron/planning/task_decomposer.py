from ultron.domain.goal import Goal
from ultron.domain.task import Task


class TaskDecomposer:

    def decompose(
        self,
        goal: Goal,
    ) -> list[Task]:

        return [
            Task(
                goal_id=goal.id,
                title=goal.title,
                description=goal.description,
            )
        ]