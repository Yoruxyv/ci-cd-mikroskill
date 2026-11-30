from app import app

def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"

def test_index():
    from app import app
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert b'Versi 2' in response.data
