class RecoveryManager:
    """
    Handles execution failures.
    """


    def __init__(
        self,
        max_retries: int = 1,
    ):

        self.max_retries = max_retries


    def should_retry(
        self,
        attempts: int,
    ) -> bool:

        return attempts < self.max_retries


    def recover(
        self,
        action: str,
        error: Exception,
    ) -> dict:

        return {
            "action": action,
            "recovered": False,
            "reason": str(error),
            "retry": True,
        }
