from ultron.learning.experience_recorder import ExperienceRecorder


class LearningService:
    """
    Coordinates learning from completed cognitive cycles.

    Current capability:
    - create experiences
    - store episodic memories

    Future extensions:
    - semantic extraction
    - schema learning
    """

    def __init__(self, episodic_memory):
        self.episodic_memory = episodic_memory
        self.recorder = ExperienceRecorder()

    def learn(self, execution, reflection):

        experience = self.recorder.record(
            execution,
            reflection,
        )

        self.episodic_memory.add(
            experience
        )

        return experience