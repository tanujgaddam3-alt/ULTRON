from ultron.improvement.domain.models import (
    ImprovementProposal,
)


class ImprovementPlanner:
    """
    Creates improvement strategies
    from detected problems.
    """


    def create_plan(
        self,
        proposal: ImprovementProposal,
    ) -> dict:

        return {
            "target": proposal.target,

            "problem": proposal.reason,

            "strategy": (
                f"Analyze and improve "
                f"{proposal.target}"
            ),

            "risk": self._estimate_risk(
                proposal.target
            ),

            "steps": [
                "Inspect current implementation",
                "Generate possible solution",
                "Run validation tests",
                "Accept or reject change",
            ],
        }



    def _estimate_risk(
        self,
        target: str,
    ):

        critical = [
            "container",
            "memory",
            "reasoning",
            "execution",
        ]


        if target.lower() in critical:

            return "HIGH"


        return "LOW"
