from fastapi.testclient import TestClient
from app.main import app


def test_health_and_dashboard():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"

        dash = client.get("/api/dashboard")
        assert dash.status_code == 200
        assert "clients" in dash.json()["counts"]


def test_crud_clients():
    with TestClient(app) as client:
        payload = {'client_code': 'CL-901', 'entity_name': 'Finest Coating Pvt Ltd', 'gstin': '27AABCF4129K1Z4', 'partner': 'CA Shyam Pandey', 'status': 'Active'}
        created = client.post("/api/clients", json=payload)
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/api/clients")
        assert listed.status_code == 200
        assert any(r["id"] == item_id for r in listed.json())

        deleted = client.delete(f"/api/clients/{item_id}")
        assert deleted.status_code == 204
