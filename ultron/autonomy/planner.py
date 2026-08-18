from ultron.agents.prime.agent import PrimeAgent


class AutonomousPlanner:
    """
    Converts autonomous goals into executable plans.
    """


    def __init__(
        self,
        prime_agent: PrimeAgent,
    ):

        self.prime = prime_agent


    def plan(
        self,
        goal,
    ):

        command = (
            f"Achieve objective: "
            f"{goal.description}"
        )


        result = self.prime.process(
            command
        )


        return {
            "goal": goal,
            "intent": result["intent"],
            "workflow": result["workflow"],
        }
