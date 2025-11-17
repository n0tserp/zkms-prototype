import pytest
from zkms.api import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    return app.test_client()

def test_submit_rejected(client):
    resp = client.post("/submit", json={})
    assert resp.status_code == 400