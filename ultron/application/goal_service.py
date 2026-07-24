from ultron.infrastructure.container import container
from ultron.domain.goal import Goal
from ultron.domain.understanding import Understanding


class GoalService:
    """
    Coordinates the goal subsystem.
    """

    def __init__(self):
        self.goal_manager = container.goal_manager
        self.goal_translator = container.goal_translator
        self.task_translator = container.task_translator
        self.task_manager = container.task_manager
        self.blackboard = container.blackboard
        self.event_bus = container.event_bus

    def process(self, understanding: Understanding) -> Goal:

        goal = self.goal_translator.translate(
            understanding
        )

        self.goal_manager.create_goal(goal)

        tasks = self.task_translator.translate(goal)

        self.task_manager.create_tasks(tasks)

        workspace = self.blackboard.workspace

        workspace = self.blackboard.workspace

        self.blackboard.update(
             goal_stack=[
             *workspace.goal_stack,
             goal,
        ],
        task_stack=[
             *workspace.task_stack,
             *tasks,
        ],
)

        return goal