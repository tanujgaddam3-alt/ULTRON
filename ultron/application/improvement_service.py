class ImprovementService:
    """
    Application interface for self-improvement.
    """


    def __init__(
        self,
        manager,
    ):

        self.manager = manager



    def analyze_failure(
        self,
        component: str,
        error: str,
    ):

        return self.manager.improve(
            component,
            error,
        )
