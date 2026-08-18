from ultron.skills.registry import SkillRegistry
from ultron.skills.system.skill import SystemSkill
from ultron.skills.file.skill import FileSkill
from ultron.skills.terminal.skill import TerminalSkill
class SkillManager:
    """
    Manages ULTRON skills.

    Responsibilities:
    - register skills
    - discover capabilities
    - validate actions
    - execute skills
    """

    def __init__(
        self,
        registry: SkillRegistry | None = None,
    ):

        self.registry = (
            registry
            if registry is not None
            else SkillRegistry()
        )

        if registry is None:
             self.register(
        SystemSkill()
         )
             self.register(
                 TerminalSkill()
            )


    def register(
        self,
        skill,
    ) -> None:

        if skill is None:
            raise ValueError(
                "Cannot register empty skill."
            )

        self.registry.register(
            skill
        )


    def get_skill(
        self,
        action: str,
    ):

        return self.registry.get(
            action
        )


    def available_skills(
        self,
    ) -> list[dict]:

        return [
            skill.info()
            for skill in self.registry.skills
        ]


    def execute(
        self,
        action: str,
        **kwargs,
    ):

        if not action:
            raise ValueError(
                "Action cannot be empty."
            )


        skill = self.get_skill(
            action
        )


        if skill is None:
            raise ValueError(
                f"No skill registered for '{action}'"
            )


        if not skill.validate(
            action,
            **kwargs,
        ):
            raise ValueError(
                f"Skill validation failed for '{action}'"
            )


        return skill.execute(
            action,
            **kwargs,
        )