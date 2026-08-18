from ultron.improvement.models import (
    ImprovementProposal,
)


class CodeAnalyzer:
    """
    Analyzes failures and creates
    improvement proposals.
    """


    def analyze_failure(
        self,
        component: str,
        failure: str,
    ) -> ImprovementProposal:

        return ImprovementProposal(
            target=component,

            reason=failure,

            suggestion=(
                "Generate a safer implementation "
                "to resolve the failure."
            ),

            confidence=0.8,

            evidence={
                "failure": failure,
                "component": component,
            },
        )