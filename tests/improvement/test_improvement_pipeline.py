from ultron.improvement.analyzer.code_analyzer import (
    CodeAnalyzer,
)

from ultron.improvement.planner.improvement_planner import (
    ImprovementPlanner,
)

from ultron.improvement.generator.patch_generator import (
    PatchGenerator,
)

from ultron.improvement.validator.quality_checker import (
    QualityChecker,
)

from ultron.improvement.validator.safety_validator import (
    SafetyValidator,
)


def test_improvement_pipeline():

    analyzer = CodeAnalyzer()

    planner = ImprovementPlanner()

    generator = PatchGenerator()

    quality = QualityChecker()

    safety = SafetyValidator()


    proposal = analyzer.analyze_failure(
        "FileSkill",
        "Cannot create nested directories",
    )


    plan = planner.create_plan(
        proposal
    )


    patch = generator.generate(
        plan
    )


    quality_result = quality.check(
        patch
    )


    safety_result = safety.validate(
        patch
    )


    assert quality_result["passed"]

    assert safety_result["safe"]
