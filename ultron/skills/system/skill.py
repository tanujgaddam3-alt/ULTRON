import shutil
import subprocess

from ultron.skills.base import Skill
from ultron.skills.system.monitor import SystemMonitor

class SystemSkill(Skill):
    """
    Executes operating system actions.
    """

    name = "system"
    description = (
    "Controls operating system applications "
    "and system-level actions."
)

    version = "1.0"
    actions = [
    "open_application",
     "get_system_info",
     "get_disk_usage",
    "close_application",
    ]

    def execute(
        self,
        action: str,
        **kwargs,
    ):

        if action == "open_application":
            return self._open_application(
                kwargs.get("application")
            )
        if action == "get_system_info":

         return {
        "success": True,
        "data": self.monitor.get_info(),
    }


        if action == "get_disk_usage":

         return {
        "success": True,
        "data": self.monitor.get_disk_usage(),
    }
        if action == "close_application":
         return self._close_application(
            kwargs.get("application")
        )

        raise ValueError(
            f"Unsupported action: {action}"
        )

    def _open_application(
        self,
        application: str | None,
    ) -> dict:

        if not application:
            raise ValueError(
                "Application name is required."
            )

        executable = shutil.which(
            application
        )

        if executable is None:
            return {
                "success": False,
                "message": (
                    f"{application} not found."
                ),
            }

        try:

            process = subprocess.Popen(
    [executable],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

            return {
                "success": True,
                "message": (
                    f"{application} launched."
                ),
                "pid": process.pid,
            }

        except OSError as error:

            return {
                "success": False,
                "message": str(error),
            }

    def validate(
    self,
    action: str,
    **kwargs,
) -> bool:

     if action == "open_application":
        return bool(
            kwargs.get("application")
        )

     return False