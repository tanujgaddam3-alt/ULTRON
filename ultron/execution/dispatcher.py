from ultron.skills.manager import SkillManager


class Dispatcher:
    """
    Dispatches actions to skills.
    """

    def __init__(self):
        self.skills = SkillManager()

    def dispatch(self, action, **kwargs):

        return self.skills.execute(
            action,
            **kwargs,
        )