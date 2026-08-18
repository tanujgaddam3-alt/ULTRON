from ultron.projects.model import Project
from ultron.projects.workspace.manager import WorkspaceManager
from ultron.projects.events.events import (
    ProjectEvent,
    ProjectEventType,
) 
from ultron.projects.repository.base import ProjectRepository

class ProjectManager:
    """
    Manages ULTRON projects.
    """

    def __init__(
       self,
      repository: ProjectRepository,
      event_bus=None,
    ):

     self.repository = repository

     self.workspace = WorkspaceManager()

     self.event_bus = event_bus


    def create(
        self,
        project: Project,
    ) -> Project:

        existing = self.repository.get(
                   project.name
        )

        if existing:

         raise ValueError(
        "Project already exists."
        )


        self.repository.save(
               project
        )

        self.workspace.create_workspace(
        project
        )
        if self.event_bus:

         self.event_bus.publish(
        ProjectEvent(
            type=ProjectEventType.CREATED,
            project_name=project.name,
            data={
                "description":
                    project.description,
            },
        )
    )



        return project


    def get(
    self,
    name: str,
) -> Project | None:

     return self.repository.get(
        name
    )


    def list_projects(
    self,
):

     return self.repository.list_all()
