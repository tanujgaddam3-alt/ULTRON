from ultron.security.permission.models import (
    PermissionLevel,
)


class PermissionRules:
    """
    Defines allowed, confirmation,
    and denied actions.
    """


    SAFE_ACTIONS = {

        "read_file",
        "analyze",
        "search",
        "summarize",
        "create_task",
        "organize",

    }


    CONFIRM_ACTIONS = {

        "install_software",
        "modify_configuration",
        "send_message",
        "execute_external_action",
        "access_sensitive_data",

    }


    DENIED_ACTIONS = {

        "disable_security",
        "delete_audit_logs",
        "modify_guardian_core",
        "remove_identity_protection",

    }


    def check(
        self,
        action: str,
    ) -> PermissionLevel:


        if action in self.DENIED_ACTIONS:

            return PermissionLevel.DENY


        if action in self.CONFIRM_ACTIONS:

            return PermissionLevel.CONFIRM


        if action in self.SAFE_ACTIONS:

            return PermissionLevel.ALLOW


        return PermissionLevel.CONFIRM
