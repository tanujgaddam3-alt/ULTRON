from ultron.agents.base import BaseAgent
from ultron.agents.models import (
    AgentTask,
    AgentResult,
)


class CodingAgent(BaseAgent):
    """
    Agent specialized in software engineering tasks.
    """

    name = "coding"

    capabilities = [
        "code_generation",
        "code_review",
        "debugging",
        "refactoring",
        "architecture_design",
        "algorithm_design",
        "database_design",
        "api_development",
        "test_generation",
        "performance_analysis",
        "dependency_analysis",
        "documentation",
        "deployment_support",
        "optimization",
    ]


    def execute(
        self,
        task: AgentTask,
    ) -> AgentResult:

        return AgentResult(
            success=True,
            agent=self.name,
            output=(
                f"Coding task processed: {task.goal}"
            ),
            capabilities_used=[
                "code_generation"
            ],
        )
