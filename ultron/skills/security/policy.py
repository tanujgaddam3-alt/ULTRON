from enum import Enum


class CommandPermission(str, Enum):
    """
    Permission level for terminal commands.
    """

    ALLOW = "allow"

    CONFIRM = "confirm"

    DENY = "deny"


class CommandPolicy:
    """
    Determines whether terminal commands
    can execute automatically.
    """

    SAFE_COMMANDS = {
        "ls",
        "pwd",
        "cat",
        "python",
        "python3",
        "pytest",
        "git",
        "pip",
        "pip3",
    }


    CONFIRM_COMMANDS = {
        "shutdown",
        "reboot",
        "poweroff",
        "systemctl",
        "apt",
        "apt-get",
    }


    DENY_COMMANDS = {
        "mkfs",
        "fdisk",
        "dd",
    }


    def permission(
        self,
        command: str,
    ) -> CommandPermission:

        if not command:
            return CommandPermission.DENY


        executable = (
            command.strip()
            .split()[0]
        )


        if executable in self.DENY_COMMANDS:
            return CommandPermission.DENY


        if executable in self.CONFIRM_COMMANDS:
            return CommandPermission.CONFIRM


        if executable in self.SAFE_COMMANDS:
            return CommandPermission.ALLOW


        return CommandPermission.CONFIRM