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


@pytest.mark.parametrize("title", ["", "   ", "a" * 101, None])
def test_invalid_title_is_rejected(client, todo, title):
    assert client.post("/todos/", json={"title": title}).status_code == 422
    response = client.patch(f"/todos/{todo['id']}", json={"title": title})
    assert response.status_code == 422


def test_null_status_is_rejected(client, todo):
    response = client.patch(f"/todos/{todo['id']}", json={"is_completed": None})
    assert response.status_code == 422


def test_description_can_be_cleared(client):
    todo = client.post("/todos/", json={"title": "a", "description": "b"}).json()
    response = client.patch(f"/todos/{todo['id']}", json={"description": None})
    assert response.status_code == 200
    assert response.json()["description"] is None


def test_pagination(client):
    ids = [client.post("/todos/", json={"title": str(i)}).json()["id"] for i in range(5)]
    page = client.get("/todos/", params={"skip": 2, "limit": 2}).json()
    assert [item["id"] for item in page] == ids[2:4]


@pytest.mark.parametrize("params", [{"skip": -1}, {"limit": 0}, {"limit": 101}])
def test_invalid_pagination_is_rejected(client, params):
    assert client.get("/todos/", params=params).status_code == 422
