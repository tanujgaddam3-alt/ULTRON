from .pipeline import ReasoningPipeline


class ReasoningEngine:

    def __init__(self):

        self.pipeline = ReasoningPipeline()

    def reason(self, context):

        return self.pipeline.run(context)