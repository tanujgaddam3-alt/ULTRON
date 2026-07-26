from ultron.cognition.blackboard import Blackboard
from ultron.core.event_bus import EventBus
from ultron.memory.manager import MemoryManager
from ultron.perception.engine import PerceptionEngine
from ultron.cognition.understanding import UnderstandingEngine
from ultron.cognition.attention.engine import AttentionEngine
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
from ultron.application.learning_service import LearningService
from ultron.application.cognitive_service import CognitiveService
from ultron.application.reflection_service import ReflectionService
from ultron.reflection.engine import ReflectionEngine
from ultron.cognition.context.engine import ContextEngine
from ultron.cognition.inference.engine import InferenceEngine
from ultron.cognition.schema.repository import SchemaRepository
from ultron.cognition.schema.keyword_matcher import KeywordSchemaMatcher
from ultron.cognition.schema.engine import SchemaEngine
from ultron.goals.repository import GoalRepository
from ultron.goals.manager import GoalManager
class Container:
    """
    Dependency Injection Container.
    """

    def __init__(self):

        self.event_bus = EventBus()

        self.blackboard = Blackboard()

        self.memory = MemoryManager()
        # -----------------------------
# Goal System
# -----------------------------
        self.goal_repository = GoalRepository()

        self.goal_manager = GoalManager(
             repository=self.goal_repository,
          )
        self.world = WorldEngine()
        self.perception = PerceptionEngine()

        self.understanding = UnderstandingEngine()
        # Attention System
        self.attention = AttentionEngine()

# Knowledge activation
        # -----------------------------
# Schema System
# -----------------------------
        self.schema_repository = SchemaRepository()

        self.schema_matcher = KeywordSchemaMatcher(
             repository=self.schema_repository,
          )

        self.schema = SchemaEngine(
             matcher=self.schema_matcher,
          )

# Unified cognitive context
        self.context = ContextEngine(
             memory_manager=self.memory,
             goal_manager=self.goal_manager,
             schema_engine=self.schema,
              attention_engine=self.attention,
          )

# Reasoning
        self.reasoning = ReasoningEngine()

# Hypothesis generation pipeline
        self.inference = InferenceEngine()
        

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

        self.learning_service = LearningService(
             episodic_memory=self.memory.episodic,
          )

        
     
        self.decision = DecisionEngine()
        self.planning = PlanningEngine()
        self.execution = ExecutionEngine()
        self.reflection = ReflectionEngine()

        self.planning_service = PlanningService(
             planning_engine=self.planning,
          )

        self.execution_service = ExecutionService(
             execution_engine=self.execution,
          )

        self.reflection_service = ReflectionService(
             reflection_engine=self.reflection,
          )

        self.cognitive_service = CognitiveService(
             reasoning=self.reasoning_service,
             decision=self.decision,
             planning=self.planning_service,
             execution=self.execution_service,
             reflection=self.reflection_service,
             learning=self.learning_service,
          )
        
        

container = Container()