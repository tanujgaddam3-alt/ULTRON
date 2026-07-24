from ultron.domain.task import Task


class TaskTracker:

    def update_progress(
        self,
        task: Task,
        progress: float,
    ) -> Task:

        task.progress = progress

        return task