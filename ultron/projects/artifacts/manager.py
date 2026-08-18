from datetime import datetime, UTC

from ultron.projects.model import (
    Project,
    ProjectArtifact,
)


class ArtifactManager:
    """
    Manages project artifacts.
    """


    def create(
        self,
        project: Project,
        artifact: ProjectArtifact,
    ) -> ProjectArtifact:
        """
        Add an artifact to a project.
        """

        project.artifacts.append(
            artifact
        )

        project.updated_at = datetime.now(UTC)

        return artifact



    def get(
        self,
        project: Project,
        name: str,
    ) -> ProjectArtifact | None:
        """
        Find artifact by name.
        """

        for artifact in project.artifacts:

            if artifact.name == name:
                return artifact

        return None



    def list(
        self,
        project: Project,
    ) -> list[ProjectArtifact]:
        """
        Return all artifacts.
        """

        return project.artifacts.copy()



    def remove(
        self,
        project: Project,
        name: str,
    ) -> bool:
        """
        Remove artifact.
        """

        artifact = self.get(
            project,
            name,
        )

        if artifact is None:
            return False


        project.artifacts.remove(
            artifact
        )

        project.updated_at = datetime.now(UTC)

        return True
