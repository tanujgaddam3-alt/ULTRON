from dataclasses import dataclass, field
from enum import Enum


class ImprovementStatus(Enum):
    PROPOSED = "proposed"
    TESTING = "testing"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


@dataclass
class ImprovementProposal:
    """
    Represents a possible system improvement.
    """

    target: str

    description: str

    reason: str

    status: ImprovementStatus = (
        ImprovementStatus.PROPOSED
    )

    metadata: dict = field(
        default_factory=dict
    )
@dataclass
class Patch:
    """
    Represents a generated improvement patch.
    """

    target_file: str

    description: str

    changes: str = ""
    

    risk: str = "LOW"

    metadata: dict = field(
        default_factory=dict
    )
