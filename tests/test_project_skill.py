from ultron.skills.project.skill import ProjectSkill
from ultron.projects.manager import ProjectManager
from ultron.projects.repository.sqlite import SQLiteProjectRepository


def test_project_creation_skill():

    repository = SQLiteProjectRepository(
        database=":memory:"
    )

    manager = ProjectManager(
        repository=repository,
    )


    skill = ProjectSkill(
        manager
    )


    result = skill.execute(
        "create_project",
        name="Mark15",
        description="Prototype project",
    )


    assert result["success"] is True


    project = manager.get(
        "Mark15"
    )


    assert project is not None
    assert project.name == "Mark15"
