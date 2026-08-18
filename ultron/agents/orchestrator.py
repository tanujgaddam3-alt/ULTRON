from ultron.agents.models import (
    AgentTask,
    AgentResult,
)

from ultron.agents.registry import (
    AgentRegistry,
)

from ultron.agents.intelligence.capability_scorer import (
    AgentCapabilityScorer,
)



class AgentOrchestrator:
    """
    Coordinates intelligent task assignment.
    """


    def __init__(
        self,
        registry: AgentRegistry | None = None,
    ):

        self.registry = (
            registry
            if registry is not None
            else AgentRegistry()
        )

        self.scorer = (
            AgentCapabilityScorer()
        )



    def register(
        self,
        agent,
    ):

        self.registry.register(
            agent
        )



    def dispatch(
        self,
        task: AgentTask,
    ) -> AgentResult:


        agents = self.registry.find(
            task
        )


        if not agents:

            return AgentResult(
                success=False,
                agent="orchestrator",
                output=(
                    "No suitable agent found."
                ),
            )


        ranked = self.scorer.rank(
            agents,
            task,
        )


        selected = self.registry.get(
            ranked[0]["agent"]
        )


        return selected.execute(
            task
        )
