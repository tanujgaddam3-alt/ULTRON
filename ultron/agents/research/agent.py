from ultron.agents.base import BaseAgent
from ultron.agents.models import (
    AgentTask,
    AgentResult,
)


class ResearchAgent(BaseAgent):
    """
    Agent specialized in research tasks.
    """

    name = "research"

    capabilities = [
        "web_research",
        "information_analysis",
        "summarization",
        "fact_checking",
        "knowledge_extraction",
        "comparison_analysis",
        "report_generation",
        "trend_analysis",
    ]


    def execute(
        self,
        task: AgentTask,
    ) -> AgentResult:

        return AgentResult(
            success=True,
            agent=self.name,
            output=(
                f"Research completed for: {task.goal}"
            ),
            capabilities_used=[
                "information_analysis"
            ],
        )
