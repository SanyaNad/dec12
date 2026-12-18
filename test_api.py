from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_robots():
    response = client.get("/robots")
    assert response.status_code == 200
    robots = response.json()
    assert len(robots) == 2

def test_get_robot_by_id_1():
    response = client.get("/robots/1")
    assert response.status_code == 200
    robot = response.json()
    assert robot["id"] == 1
    assert robot["name"] == "Orion"
    assert robot["battery"] == 80

def test_get_robot_by_id_2():
    response = client.get("/robots/2")
    assert response.status_code == 200
    robot = response.json()
    assert robot["id"] == 2
    assert robot["name"] == "Vega"
    assert robot["battery"] == 15

def test_get_robot_by_id():
    robots = client.get("/robots").json()
    for id in range(len(robots)):
        assert client.get(f"/robots/{id+1}").status_code == 200

def test_get_missing_robot():
    response = client.get("/robots/1000")
    assert response.status_code == 404
    assert response.json()["detail"] == "Not found"