from pydantic import BaseModel


class ReflectionResult(BaseModel):
    """
    Result of reflecting on an execution.
    """

    success: bool

    lesson: str

    confidence: float