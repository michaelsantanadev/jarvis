
from unittest.mock import patch

from fastapi.testclient import TestClient

from jarvis.core.exceptions import AIEngineError
from jarvis.server.app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat():
    with patch("jarvis.server.app.engine.generate") as mock:
        mock.return_value = "Hello, I am JARVIS."

        response = client.post(
            "/chat",
            json={"prompt": "Hello"},
        )

    assert response.status_code == 200
    assert response.json()["response"] == "Hello, I am JARVIS."


def test_empty_prompt():
    response = client.post(
        "/chat",
        json={"prompt": ""},
    )

    assert response.status_code == 422


def test_whitespace_prompt():
    response = client.post(
        "/chat",
        json={"prompt": "   "},
    )

    assert response.status_code == 400


def test_ai_unavailable():
    with patch("jarvis.server.app.engine.generate") as mock:
        mock.side_effect = AIEngineError("Service unavailable")

        response = client.post(
            "/chat",
            json={"prompt": "Hello"},
        )

    assert response.status_code == 503
