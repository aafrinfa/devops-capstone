import os
from app import app


def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello from Python v2!" in response.data
    assert b"Visits: 1" in response.data
    assert os.path.exists(tmp_path / "visits.txt")
