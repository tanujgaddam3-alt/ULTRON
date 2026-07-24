from ultron.domain.task import Task

from .queue import TaskQueue


class TaskManager:

    def __init__(self):

        self.queue = TaskQueue()

    def create_tasks(
        self,
        tasks: list[Task],
    ):

        for task in tasks:
            self.queue.add(task)

    def next_task(self):

        return self.queue.next()

    def remove_task(
        self,
        task_id: str,
    ):

        self.queue.remove(task_id)

    def all_tasks(self):

        return self.queue.all()