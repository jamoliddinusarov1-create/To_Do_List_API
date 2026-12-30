import pytest


@pytest.fixture
def todo(client):
    response = client.post("/todos/", json={"title": "Купить хлеб"})
    assert response.status_code == 201
    return response.json()


def test_create_uses_defaults(todo):
    assert todo["title"] == "Купить хлеб"
    assert todo["description"] is None
    assert todo["is_completed"] is False


def test_list_and_get(client, todo):
    assert client.get("/todos/").json() == [todo]
    assert client.get(f"/todos/{todo['id']}").json() == todo


def test_partial_update_keeps_other_fields(client, todo):
    response = client.patch(f"/todos/{todo['id']}", json={"is_completed": True})
    assert response.status_code == 200
    assert response.json() == {**todo, "is_completed": True}


def test_delete(client, todo):
    assert client.delete(f"/todos/{todo['id']}").status_code == 204
    assert client.get(f"/todos/{todo['id']}").status_code == 404


@pytest.mark.parametrize("method", ["get", "patch", "delete"])
def test_unknown_id_returns_404(client, method):
    kwargs = {"json": {"title": "x"}} if method == "patch" else {}
    assert getattr(client, method)("/todos/999", **kwargs).status_code == 404
