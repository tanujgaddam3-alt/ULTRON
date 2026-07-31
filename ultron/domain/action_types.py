from enum import Enum


class ActionType(str, Enum):
    """
    Canonical actions understood by ULTRON.

    Every cognitive component must use these values instead
    of arbitrary strings.
    """

    RESPOND = "respond"

    ASK_CLARIFICATION = "ask_clarification"

    OPEN_APPLICATION = "open_application"

    READ_FILE = "read_file"

    WRITE_FILE = "write_file"

    SEARCH_WEB = "search_web"

    EXECUTE_SHELL = "execute_shell"

    EXECUTE_PYTHON = "execute_python"

    LEARN = "learn"

    REFLECT = "reflect"

    IDLE = "idle"