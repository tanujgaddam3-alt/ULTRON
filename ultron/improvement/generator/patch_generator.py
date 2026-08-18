from ultron.improvement.domain.models import Patch


class PatchGenerator:
    """
    Generates patch objects from improvement plans.
    """


    def generate(
        self,
        plan: dict,
    ) -> Patch:

        return Patch(
            target_file=(
                plan.get(
                    "target",
                    "unknown",
                )
            ),

            description=(
                plan.get(
                    "strategy",
                    "",
                )
            ),

            changes=(
                    plan.get(
                   "problem",
                 "",
             )
              ),

            risk=(
                plan.get(
                    "risk",
                    "LOW",
                )
            ),
        )