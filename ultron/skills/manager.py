from ultron.skills.registry import SkillRegistry
from ultron.skills.system.skill import SystemSkill

class SkillManager:

    def __init__(self):

        self.registry = SkillRegistry()

        self.register(SystemSkill())

    def register(self, skill):

        self.registry.register(skill)

    def execute(self, action, **kwargs):

        skill = self.registry.get(action)

        if skill is None:
            raise ValueError(f"No skill registered for '{action}'")

        return skill.execute(action, **kwargs)
    