from pathlib import Path
from datetime import datetime, UTC
from typing import Any

from ultron.projects.model import (
    Project,
    ProjectArtifact,
)


class FileManager:
    """
    Production file management service.

    Responsibilities:
    - create files
    - validate paths
    - register artifacts
    - return operation results

    Does not:
    - decide what to create
    - reason about user intent
    """


    def __init__(
        self,
        root: str = "Projects",
    ):

        self.root = Path(root)


    def create_file(
        self,
        project: Project,
        filename: str,
        content: str = "",
        artifact_type: str = "document",
    ) -> dict[str, Any]:
        """
        Create a project file and register it.
        """

        if not filename.strip():

            raise ValueError(
                "Filename cannot be empty."
            )


        project_path = (
            self.root /
            project.name
        )


        file_path = (
            project_path /
            filename
        ).resolve()


        if not str(file_path).startswith(
            str(project_path.resolve())
        ):
            raise ValueError(
                "Unsafe file path."
            )


        file_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )


        file_path.write_text(
            content,
            encoding="utf-8",
        )


        artifact = ProjectArtifact(
            name=filename,
            artifact_type=artifact_type,
            path=str(file_path),
            metadata={
                "created_at":
                    datetime.now(UTC).isoformat(),
                "managed_by":
                    "ULTRON",
            },
        )


        project.artifacts.append(
            artifact
        )


        project.updated_at = datetime.now(
            UTC
        )


        return {
            "success": True,
            "file": str(file_path),
            "artifact": artifact,
        }



    def read_file(
        self,
        path: str,
    ) -> str:

        file = Path(path)


        if not file.exists():

            raise FileNotFoundError(
                path
            )


        return file.read_text(
            encoding="utf-8"
        )



    def exists(
        self,
        path: str,
    ) -> bool:

        return Path(path).exists()
