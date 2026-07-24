from ultron.domain.enums import TaskStatus
from ultron.domain.task import Task


class TaskEvaluator:

    def evaluate(
        self,
        task: Task,
    ) -> Task:

        if task.progress >= 100:
            task.status = TaskStatus.COMPLETED

        elif task.progress > 0:
            task.status = TaskStatus.ACTIVE

        return task