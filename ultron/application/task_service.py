from ultron.infrastructure.container import container


class TaskService:

    def __init__(self):

        self.manager = container.task_manager

    def next_task(self):

        return self.manager.next_task()

    def complete(self, task):

        self.manager.remove_task(task.id)