from datetime import datetime, UTC
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExecutionAudit:
    """
    Records executed actions.
    """

    action: str

    parameters: dict[str, Any]

    success: bool

    message: str

    timestamp: datetime = field(
        default_factory=lambda:
            datetime.now(UTC)
    )


class ExecutionAuditor:
    """
    Maintains execution history.
    """


    def __init__(self):

        self.records = []


    def record(
        self,
        action: str,
        parameters: dict,
        success: bool,
        message: str,
    ):

        audit = ExecutionAudit(
            action=action,
            parameters=parameters,
            success=success,
            message=message,
        )


        self.records.append(
            audit
        )


        return audit


    def history(
        self,
    ):

        return self.records
