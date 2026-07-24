from ultron.world.engine import WorldEngine


def test_world_engine():

    world = WorldEngine()

    snapshot = world.refresh()

    assert snapshot.system.os != ""
    assert snapshot.system.hostname != ""
    assert snapshot.system.python_version != ""

    assert snapshot.project.directory != ""