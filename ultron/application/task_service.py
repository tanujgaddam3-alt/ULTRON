class TaskService:
    """
    Coordinates task operations.
    """

    def __init__(self, task_manager):
        self.task_manager = task_manager

    def next_task(self):
        return self.task_manager.next_task()

    def complete(self, task):
        self.task_manager.remove_task(task.id)