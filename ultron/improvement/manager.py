class ImprovementManager:
    """
    Coordinates the self-improvement pipeline.
    """


    def __init__(
        self,
        analyzer,
        planner,
        generator,
        test_runner,
        quality_checker,
        safety_validator,
        repository=None,
    ):

        self.analyzer = analyzer

        self.planner = planner

        self.generator = generator

        self.test_runner = test_runner

        self.quality_checker = quality_checker

        self.safety_validator = safety_validator

        self.repository = repository



    def improve(
        self,
        component: str,
        error: str,
    ):

        # 1. Analyze problem

        proposal = (
            self.analyzer.analyze_failure(
                component,
                error,
            )
        )


        # 2. Create improvement plan

        plan = (
            self.planner.create_plan(
                proposal
            )
        )


        # 3. Generate patch proposal

        patch = (
            self.generator.generate(
                plan
            )
        )


        # 4. Quality validation

        quality = (
            self.quality_checker.check(
                patch
            )
        )


        if not quality["passed"]:

            return {
                "accepted": False,
                "reason": "Quality check failed",
                "details": quality,
            }


        # 5. Safety validation

        safety = (
            self.safety_validator.validate(
                patch
            )
        )


        if not safety["safe"]:

            return {
                "accepted": False,
                "reason": "Safety validation failed",
                "details": safety,
            }


        # 6. Test validation

        tests = (
            self.test_runner.run()
        )


        result = {
            "accepted": tests["success"],

            "proposal": proposal,

            "patch": patch,

            "tests": tests,
        }


        if self.repository:

            self.repository.save(
                proposal
            )


        return result
