from collections import deque

from ultron.domain.task import Task


class TaskQueue:

    def __init__(self):

        self._queue = deque()

    def add(self, task: Task):

        self._queue.append(task)

    def next(self):

        if self._queue:
            return self._queue.popleft()

        return None

    def empty(self):

        return len(self._queue) == 0