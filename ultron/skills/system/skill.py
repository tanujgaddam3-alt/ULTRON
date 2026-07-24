import shutil
import subprocess

from ultron.skills.base import Skill


class SystemSkill(Skill):
    """
    Executes operating system actions.
    """

    name = "system"

    actions = [
        "open_application",
    ]

    def execute(self, action: str, **kwargs):

        if action != "open_application":
            raise ValueError(f"Unsupported action: {action}")

        application = kwargs.get("application")

        if not application:
            raise ValueError("Application name is required.")

        executable = shutil.which(application)

        if executable is None:
            return {
                "success": False,
                "message": f"{application} not found.",
            }

        subprocess.Popen([executable])

        return {
            "success": True,
            "message": f"{application} launched.",
        }