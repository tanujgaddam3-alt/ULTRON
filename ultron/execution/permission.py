from ultron.skills.security.policy import (
    CommandPolicy,
    CommandPermission,
)


class ExecutionPermission:
    """
    Global execution safety gate.
    """


    def __init__(self):

        self.command_policy = (
            CommandPolicy()
        )


    def check(
        self,
        action: str,
        **kwargs,
    ) -> bool:
        """
        Decide whether execution can proceed.
        """


        if action == "execute_shell":

            command = kwargs.get(
                "command",
                "",
            )


            permission = (
                self.command_policy.permission(
                    command
                )
            )


            if permission == (
                CommandPermission.DENY
            ):
                return False


            if permission == (
                CommandPermission.CONFIRM
            ):
                return False


        return True
