from ultron.cognition.blackboard import Blackboard
from ultron.core.event_bus import EventBus
from ultron.memory.manager import MemoryManager
from ultron.perception.engine import PerceptionEngine
from ultron.cognition.understanding import UnderstandingEngine
from ultron.executive.goals.manager import GoalManager
from ultron.executive.goals.translator import GoalTranslator
from ultron.executive.goals.tracker import GoalTracker
from ultron.executive.goals.evaluator import GoalEvaluator
from ultron.executive.tasks.manager import TaskManager
from ultron.executive.tasks.translator import TaskTranslator
from ultron.executive.tasks.tracker import TaskTracker
from ultron.executive.tasks.evaluator import TaskEvaluator
from ultron.cognition.reasoning.engine import ReasoningEngine
from ultron.application.goal_service import GoalService
from ultron.application.task_service import TaskService
from ultron.application.reasoning_service import ReasoningService
from ultron.application.memory_service import MemoryService
from ultron.application.planning_service import PlanningService
from ultron.application.execution_service import ExecutionService
from ultron.world.engine import WorldEngine
from ultron.decision.engine import DecisionEngine
from ultron.planning.engine import PlanningEngine
from ultron.execution.engine import ExecutionEngine
class Container:
    """
    Dependency Injection Container.
    """

    def __init__(self):

        self.event_bus = EventBus()

        self.blackboard = Blackboard()

        self.memory = MemoryManager()
        self.world = WorldEngine()
        self.perception = PerceptionEngine()

        self.understanding = UnderstandingEngine()
        self.reasoning = ReasoningEngine()
        self.goal_manager = GoalManager()

        self.goal_translator = GoalTranslator()

        self.goal_tracker = GoalTracker()

        self.goal_evaluator = GoalEvaluator()
        self.task_manager = TaskManager()

        self.task_translator = TaskTranslator()

        self.task_tracker = TaskTracker()

        self.task_evaluator = TaskEvaluator()
        
        self.goal_service = GoalService(
                goal_manager=self.goal_manager,
                goal_translator=self.goal_translator,
                task_manager=self.task_manager,
                task_translator=self.task_translator,
                blackboard=self.blackboard,
                event_bus=self.event_bus,
        )

        self.task_service = TaskService(
             task_manager=self.task_manager,
        )

        self.reasoning_service = ReasoningService(
             reasoning_engine=self.reasoning,
        )

        self.memory_service = MemoryService(
             memory=self.memory,
        )
        self.decision = DecisionEngine()

        self.planning = PlanningEngine()

        self.execution = ExecutionEngine()
        

container = Container()