from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def post(path, payload):
    return client.post(path, json=payload)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_add_endpoint():
    r = post("/add", {"a": 2, "b": 3})
    assert r.status_code == 200
    assert r.json()["result"] == 5

def test_subtract_endpoint():
    r = post("/subtract", {"a": 5, "b": 2})
    assert r.status_code == 200
    assert r.json()["result"] == 3

def test_multiply_endpoint():
    r = post("/multiply", {"a": 3, "b": 4})
    assert r.status_code == 200
    assert r.json()["result"] == 12

def test_divide_endpoint_ok():
    r = post("/divide", {"a": 9, "b": 3})
    assert r.status_code == 200
    assert r.json()["result"] == 3

def test_divide_endpoint_by_zero():
    r = post("/divide", {"a": 9, "b": 0})
    assert r.status_code == 400
    assert "Cannot divide by zero" in r.json()["detail"]

def test_power_endpoint():
    r = post("/power", {"a": 2, "b": 4})
    assert r.status_code == 200
    assert r.json()["result"] == 16

def test_root_endpoint_ok():
    r = client.post("/root", json={"a": 16})
    assert r.status_code == 200
    assert r.json()["result"] == 4

def test_root_endpoint_negative():
    r = client.post("/root", json={"a": -1})
    assert r.status_code == 400
    assert "square root" in r.json()["detail"]