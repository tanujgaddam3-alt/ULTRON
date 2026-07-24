from ultron.domain.plan import Plan, PlanStep
from ultron.execution.engine import ExecutionEngine


def test_execution_engine():

    engine = ExecutionEngine()

    plan = Plan(
        goal="Open VSCode",
        steps=[
            PlanStep(
                order=1,
                action="open_application",
                parameters={
                    "application": "code",
                },
            )
        ],
    )

    result = engine.execute(plan)

    assert result.record.success
    assert result.record.completed_steps == 1
    assert result.record.message == "Execution completed successfully."