class SafetyValidator:
    """
    Validates improvement safety constraints.
    """


    PROTECTED_COMPONENTS = [
        "container",
        "memory",
        "reasoning",
        "execution",
        "tests",
    ]


    def validate(
        self,
        patch,
    ) -> dict:

        warnings = []

        target = (
            patch.target_file
            .lower()
        )


        for component in self.PROTECTED_COMPONENTS:

            if component in target:

                warnings.append(
                    f"{component} requires approval"
                )


        if "delete" in (
            patch.changes.lower()
        ):

            warnings.append(
                "Deletion is blocked"
            )


        return {
            "safe": len(warnings) == 0,

            "warnings": warnings,
        }
