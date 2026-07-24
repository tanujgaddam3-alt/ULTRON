from ultron.infrastructure.container import container


class ReasoningService:

    def __init__(self):

        self.reasoning = container.reasoning

    def think(self, context):

        return self.reasoning.reason(context)