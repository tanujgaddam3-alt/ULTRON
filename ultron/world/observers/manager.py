from ultron.world.models import WorldSnapshot

from ultron.world.observers.system import (
    SystemObserver,
)

from ultron.world.observers.project import (
    ProjectObserver,
)

from ultron.world.observers.process import (
    ProcessObserver,
)

from ultron.world.observers.application import (
    ApplicationObserver,
)

from ultron.world.observers.filesystem import (
    FileSystemObserver,
)

from ultron.core.logging.logger import (
    get_logger,
)
from ultron.world.observers.health import (
    ObserverHealth,
)


class ObserverManager:
    """
    Coordinates all world observers.

    Each observer works independently.
    Failure of one observer should not
    break the complete world update cycle.
    """


    def __init__(self):

        self.system = SystemObserver()

        self.project = ProjectObserver()

        self.process = ProcessObserver()

        self.application = ApplicationObserver()

        self.filesystem = FileSystemObserver()


        self.logger = get_logger(
            "ObserverManager"
        )

        self.health = ObserverHealth()



    def safe_observe(
        self,
        observer,
        default,
    ):
        """
        Execute observer safely.

        If an observer fails:
        - log error
        - return fallback value
        - continue world update
        """

        try:

            return observer.observe()


        except Exception as error:

         name = observer.__class__.__name__

         self.health.observers[name] = "failed"

         self.health.errors.append(
             str(error)
            )

         self.health.healthy = False

 
        self.logger.exception(
            f"{name} failed"
         )

        return default



    def observe(self):

        snapshot = WorldSnapshot()


        # System observation

        snapshot.system = self.safe_observe(
            self.system,
            snapshot.system,
        )


        # Project observation

        snapshot.project = self.safe_observe(
            self.project,
            snapshot.project,
        )


        # Process observation

        processes = self.safe_observe(
            self.process,
            [],
        )


        snapshot.entities.extend(
            processes
        )


        # Application observation

        applications = self.safe_observe(
            lambda: self.application.observe(
                processes
            ),
            [],
        )


        snapshot.entities.extend(
            applications
        )


        # File system observation

        files = self.safe_observe(
            self.filesystem,
            [],
        )


        snapshot.entities.extend(
            files
        )


        return snapshot