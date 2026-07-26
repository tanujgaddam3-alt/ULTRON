from ultron.learning.experience_recorder import ExperienceRecorder


class LearningService:
    """
    Handles learning from completed cognitive cycles.
    """

    def __init__(self, episodic_memory):
        self.memory = episodic_memory
        self.recorder = ExperienceRecorder()

    def learn(self, execution, reflection):
        """
        Create an experience and store it in episodic memory.
        """

        experience = self.recorder.record(
            execution,
            reflection,
        )

        self.memory.add(experience)

        return experience