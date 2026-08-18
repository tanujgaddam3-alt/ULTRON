import subprocess

from ultron.skills.base import Skill
from ultron.skills.security.policy import (
    CommandPolicy,
    CommandPermission,
)

class TerminalSkill(Skill):
    """
    Executes terminal commands.
    """

    name = "terminal"

    description = (
        "Executes shell commands and returns results."
    )

    version = "1.0"

    actions = [
        "run_command",
    ]
    def __init__(self):

     self.policy = CommandPolicy()


    def validate(
        self,
        action: str,
        **kwargs,
    ) -> bool:

        if action != "run_command":
            return False

        return bool(
            kwargs.get("command")
        )


    def execute(
        self,
        action: str,
        **kwargs,
    ):

        if action != "run_command":
            raise ValueError(
                f"Unsupported action: {action}"
            )

        return self.run_command(
            kwargs.get("command"),
            kwargs.get("cwd"),
        )


    def run_command(
        self,
        command: str | None,
        cwd: str | None = None,
    ) -> dict:

        if not command:
            raise ValueError(
                "Command is required."
            )
        permission = self.policy.permission(
                    command
           )


        if permission == CommandPermission.DENY:

         return {
        "success": False,
        "message": (
            "Command denied by security policy."
        ),
    }


        if permission == CommandPermission.CONFIRM:

         return {
        "success": False,
        "requires_confirmation": True,
        "message": (
            "Command requires user confirmation."
        ),
    }