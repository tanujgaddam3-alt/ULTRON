from datetime import datetime, UTC

from ultron.projects.model import ProjectArtifact


class ArtifactService:
    """
    Manages ULTRON file artifacts.

    Responsible for:
    - artifact registration
    - metadata
    - persistence
    """


    def __init__(
        self,
        repository,
    ):

        self.repository = repository



    def register(
        self,
        name: str,
        path: str,
        artifact_type: str = "file",
        project: str | None = None,
    ) -> ProjectArtifact:
        """
        Create and persist artifact metadata.
        """

        artifact = ProjectArtifact(
            name=name,
            artifact_type=artifact_type,
            path=path,
            metadata={
                "project": project,
                "managed_by": "ULTRON",
                "created_at":
                    datetime.now(UTC).isoformat(),
            },
        )


        self.repository.save(
            artifact
        )


        return artifact



    def get(
        self,
        name: str,
    ):

        return self.repository.get(
            name
        )



    def list(
        self,
    ):

        return self.repository.list_all()



    def delete(
        self,
        name: str,
    ):

        return self.repository.delete(
            name
        )
