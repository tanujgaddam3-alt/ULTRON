from ultron.domain.plan import Plan
from ultron.skills.manager import SkillManager


class Executor:
    """
    Executes plan steps using registered skills.
    """

    def __init__(self):
        self.skills = SkillManager()

    def execute(self, plan: Plan):

        completed = 0

        for step in plan.steps:

            self.skills.execute(
                step.action,
                **step.parameters,
            )

            step.completed = True

            completed += 1

        return completed