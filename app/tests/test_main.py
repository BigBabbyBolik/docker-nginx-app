from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

import main


def test_health_ok():
    mock_conn = MagicMock()
    mock_redis = MagicMock()

    with (
        patch("main.get_db_connection", return_value=mock_conn),
        patch("main.get_redis_client", return_value=mock_redis),
    ):
        client = TestClient(main.app)
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_visits_increment():
    mock_redis = MagicMock()
    mock_redis.incr.return_value = 5

    with patch("main.get_redis_client", return_value=mock_redis):
        client = TestClient(main.app)
        response = client.get("/visits")

    assert response.status_code == 200
    assert response.json() == {"visits": 5}