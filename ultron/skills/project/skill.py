from ultron.skills.base import Skill


class ProjectSkill(Skill):
    """
    Handles project management operations.
    """

    name = "project"

    actions = [
        "create_project",
        "get_project",
        "list_projects",
    ]


    def __init__(
        self,
        project_manager,
    ):

        self.project_manager = project_manager


    def execute(
        self,
        action: str,
        **kwargs,
    ):

        if action == "create_project":

            return self.create_project(
                kwargs
            )


        if action == "get_project":

            return self.get_project(
                kwargs
            )


        if action == "list_projects":

            return self.list_projects()


        raise ValueError(
            f"Unsupported action: {action}"
        )


    def create_project(
        self,
        data,
    ):

        from ultron.projects.model import Project


        project = Project(
            name=data["name"],
            description=data.get(
                "description",
                "",
            ),
            project_type=data.get(
                "project_type"
            ),
        )


        created = self.project_manager.create(
            project
        )


        return {
            "success": True,
            "project": created.name,
        }


    def get_project(
        self,
        data,
    ):

        project = self.project_manager.get(
            data["name"]
        )


        return {
            "success": project is not None,
            "project": project,
        }


    def list_projects(
        self,
    ):

        projects = (
            self.project_manager
            .list_projects()
        )


        return {
            "success": True,
            "projects": projects,
        }
