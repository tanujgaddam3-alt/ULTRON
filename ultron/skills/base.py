from abc import ABC, abstractmethod


class Skill(ABC):
    """
    Base class for every ULTRON skill.
    """

    name: str = "base"

    actions: list[str] = []

    def supports(self, action: str) -> bool:
        return action in self.actions

    @abstractmethod
    def execute(self, action: str, **kwargs):
        """
        Execute an action.
        """
        raise NotImplementedError