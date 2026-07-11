import pytest

import app as app_module


@pytest.fixture
def client():
    app_module.tasks.clear()
    app_module._next_id = 1
    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as client:
        yield client


def create(client, title, tags=None):
    payload = {"title": title}
    if tags is not None:
        payload["tags"] = tags
    return client.post("/tasks", json=payload)


def test_create_task_tags_are_isolated_per_task(client):
    create(client, "first", tags=["a"])
    resp = create(client, "second")

    assert resp.get_json()["tags"] == []


def test_filter_by_completed_true(client):
    r1 = create(client, "task one").get_json()
    create(client, "task two")
    client.put(f"/tasks/{r1['id']}", json={"completed": True})

    resp = client.get("/tasks?completed=true")
    result = resp.get_json()

    assert len(result) == 1
    assert result[0]["title"] == "task one"


def test_pagination_returns_correct_window(client):
    for i in range(20):
        create(client, f"task {i}")

    resp = client.get("/tasks?offset=5&limit=10")
    result = resp.get_json()

    assert len(result) == 10
    assert result[0]["title"] == "task 5"


def test_stats_with_no_tasks_does_not_error(client):
    resp = client.get("/tasks/stats")

    assert resp.status_code == 200
    assert resp.get_json()["completion_rate"] == 0
