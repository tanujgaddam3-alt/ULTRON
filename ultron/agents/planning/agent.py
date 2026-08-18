from ultron.agents.base import BaseAgent
from ultron.agents.models import (
    AgentTask,
    AgentResult,
)


class PlanningAgent(BaseAgent):
    """
    Agent specialized in strategic planning.
    """

    name = "planning"

    capabilities = [
        "task_decomposition",
        "strategy_generation",
        "project_planning",
        "workflow_design",
        "resource_allocation",
        "risk_prediction",
        "timeline_estimation",
        "optimization",
        "goal_analysis",
        "decision_support",
    ]


    def execute(
        self,
        task: AgentTask,
    ) -> AgentResult:

        return AgentResult(
            success=True,
            agent=self.name,
            output=(
                f"Planning completed: {task.goal}"
            ),
            capabilities_used=[
                "task_decomposition"
            ],
        )
