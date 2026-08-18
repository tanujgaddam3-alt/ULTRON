from ultron.cognition.context.models import CognitiveContext
from ultron.cognition.reasoning.pipeline import ReasoningPipeline
from ultron.cognition.reasoning.result import ReasoningResult
from ultron.cognition.reasoning.state import ReasoningState
from ultron.cognition.reasoning.stages import (
    IntentStage,
    HypothesisStage,
    EvaluationStage,
    RankingStage,
)

class ReasoningEngine:
    """
    Executes ULTRON's reasoning pipeline.
    """

    def __init__(self):
        self.pipeline = ReasoningPipeline()

        self.pipeline.add_stage(
    IntentStage()
)

        self.pipeline.add_stage(
       HypothesisStage()
)

        self.pipeline.add_stage(
    EvaluationStage()
)

        self.pipeline.add_stage(
    RankingStage()
)
        

    def reason(
        self,
        context: CognitiveContext,
    ) -> ReasoningResult:

        state = ReasoningState(
            context=context,
        )

        state = self.pipeline.run(state)

        return ReasoningResult(
            hypotheses=state.hypotheses,
            confidence=state.confidence,
            trace=state.trace,
            metadata=state.metadata,
        )