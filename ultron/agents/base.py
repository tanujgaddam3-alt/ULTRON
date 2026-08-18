from abc import ABC, abstractmethod

from ultron.agents.models import (
    AgentTask,
    AgentResult,
)


class BaseAgent(ABC):
    """
    Base contract for ULTRON agents.
    """

    name = "base"

    capabilities: list[str] = []


    def info(self):

        return {
            "name": self.name,
            "capabilities": self.capabilities,
        }


    def supports(
        self,
        task: AgentTask,
    ) -> bool:

        if not task.required_capabilities:
            return True


        return any(
            capability in self.capabilities
            for capability in task.required_capabilities
        )


    @abstractmethod
    def execute(
        self,
        task: AgentTask,
    ) -> AgentResult:

        raise NotImplementedError