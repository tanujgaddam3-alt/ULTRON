from ultron.domain.goal import Goal
from ultron.executive.tasks.manager import TaskManager
from ultron.executive.tasks.translator import TaskTranslator


def test_task_creation():

    manager = TaskManager()

    translator = TaskTranslator()

    goal = Goal(
        name="Build API",
    )

    tasks = translator.translate(goal)

    manager.create_tasks(tasks)

    assert manager.next_task() == tasks[0]