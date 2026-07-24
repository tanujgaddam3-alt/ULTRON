from ultron.domain.goal import Goal


class GoalManager:
    """
    Maintains active goals.
    """

    def __init__(self):
        self._stack: list[Goal] = []

    def push(self, goal: Goal):
        self._stack.append(goal)

    def pop(self):
        if self._stack:
            return self._stack.pop()

        return None

    def current(self):
        if self._stack:
            return self._stack[-1]

        return None

    def all(self):
        return self._stack.copy()