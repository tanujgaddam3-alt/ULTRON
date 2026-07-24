from ultron.skills.base import Skill


class SkillRegistry:
    """
    Stores every available skill.
    """

    def __init__(self):
        self._skills: list[Skill] = []

    def register(self, skill: Skill):
        self._skills.append(skill)

    def get(self, action: str):

        for skill in self._skills:

            if skill.supports(action):
                return skill

        return None

    @property
    def skills(self):
        return tuple(self._skills)