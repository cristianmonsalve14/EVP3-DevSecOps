import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import app as application


def test_health_endpoint():
    application.init_db()
    client = application.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_sql_injection_payload_is_not_executed():
    application.init_db()
    client = application.app.test_client()
    payload = "' OR '1'='1"
    response = client.get("/user", query_string={"username": payload})
    assert response.status_code == 200
    assert response.get_json()["users"] == []
