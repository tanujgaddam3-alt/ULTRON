import platform
import socket

from ultron.world.models import SystemInfo


class SystemObserver:

    def observe(self):

        return SystemInfo(
            os=platform.system(),
            hostname=socket.gethostname(),
            python_version=platform.python_version(),
        )
