import os
import platform
import socket

from ultron.world.models import (
    ProjectInfo,
    RuntimeInfo,
    SystemInfo,
    WorldSnapshot,
)


class WorldObserver:
    """
    Observes the current environment.
    """

    def observe(self):

        snapshot = WorldSnapshot()

        snapshot.system = SystemInfo(
            os=platform.system(),
            hostname=socket.gethostname(),
            python_version=platform.python_version(),
        )

        snapshot.project = ProjectInfo(
            name=os.path.basename(os.getcwd()),
            directory=os.getcwd(),
        )

        snapshot.runtime = RuntimeInfo()

        return snapshot