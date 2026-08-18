from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Dict



@dataclass
class CognitiveDashboardState:
    """
    Data model for cognitive dashboard.
    """


    health_score: float

    subsystem_scores: Dict[str, float]

    recommendations: list

    created_at: datetime = datetime.now(UTC)



    def summary(
        self,
    ):

        return {

            "health":
                self.health_score,

            "systems":
                self.subsystem_scores,

            "recommendations":
                self.recommendations,

            "timestamp":
                self.created_at,

        }
