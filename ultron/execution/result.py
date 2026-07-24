from pydantic import BaseModel

from ultron.domain.execution import ExecutionRecord


class ExecutionResult(BaseModel):

    record: ExecutionRecord