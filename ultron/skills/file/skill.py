from ultron.skills.base import Skill


class FileSkill(Skill):
    """
    Handles file system operations.

    Delegates actual file handling
    to FileManager.
    """

    name = "file"

    description = (
        "Creates, reads, writes and manages files."
    )

    version = "2.0"


    actions = [
        "create_file",
        "read_file",
        "write_file",
        "list_directory",
    ]


    def __init__(
    self,
    file_service,
):

     self.file_service = file_service



    def execute(
        self,
        action: str,
        **kwargs,
    ):

        if action == "create_file":

         return self.file_service.create_project_file(
        project_name=kwargs["project_name"],
        filename=kwargs["filename"],
        content=kwargs.get(
            "content",
            "",
        ),
    )


        if action == "read_file":

            return {
                "success": True,
                "content":
                    self.file_manager.read_file(
                        kwargs["path"]
                    ),
            }


        if action == "write_file":

            return self.write_file(
                kwargs.get("path"),
                kwargs.get("content"),
            )


        if action == "list_directory":

            return self.list_directory(
                kwargs.get("path")
            )


        raise ValueError(
            f"Unsupported action: {action}"
        )



    def write_file(
        self,
        path,
        content,
    ):

        with open(
            path,
            "w",
            encoding="utf-8",
        ) as file:

            file.write(
                content or ""
            )


        return {
            "success": True,
            "message":
                f"{path} updated.",
        }



    def list_directory(
        self,
        path=None,
    ):

        from pathlib import Path


        directory = Path(
            path or "."
        )


        return {
            "success": True,
            "files": [
                item.name
                for item in directory.iterdir()
            ],
        }