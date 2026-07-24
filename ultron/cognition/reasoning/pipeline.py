class ReasoningPipeline:

    def __init__(self):
        self.stages = []

    def add_stage(self, stage):
        self.stages.append(stage)

    def run(self, context):

        state = context

        for stage in self.stages:
            state = stage.run(state)

        return state