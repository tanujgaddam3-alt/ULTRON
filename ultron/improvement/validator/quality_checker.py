class QualityChecker:
    """
    Performs quality analysis on improvements.
    """


    def check(
        self,
        patch,
    ) -> dict:

        issues = []


        if not patch.target_file:

            issues.append(
                "Missing target file"
            )


        if not patch.description:

            issues.append(
                "Missing description"
            )


        if (
            "delete" in patch.changes.lower()
        ):

            issues.append(
                "Deletion requires approval"
            )


        return {
            "passed": len(issues) == 0,

            "issues": issues,
        }
