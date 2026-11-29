
from unittest.mock import patch

import httpx
import pytest

from jarvis.client.cli import send_message


def test_send_message():
    with patch("jarvis.client.cli.httpx.Client") as mock:
        client = mock.return_value.__enter__.return_value
        client.post.return_value.json.return_value = {
            "response": "Hello!"
        }

        assert send_message("Hello") == "Hello!"

        client.post.assert_called_once_with(
            "http://127.0.0.1:8000/chat",
            json={"prompt": "Hello"},
        )


def test_server_unavailable():
    with patch("jarvis.client.cli.httpx.Client") as mock:
        client = mock.return_value.__enter__.return_value
        client.post.side_effect = httpx.ConnectError(
            "Server unavailable"
        )

        with pytest.raises(httpx.ConnectError):
            send_message("Hello")


def test_server_error():
    with patch("jarvis.client.cli.httpx.Client") as mock:
        client = mock.return_value.__enter__.return_value
        client.post.return_value = httpx.Response(
            503,
            request=httpx.Request(
                "POST", "http://127.0.0.1:8000/chat"
            ),
        )

        with pytest.raises(httpx.HTTPStatusError):
            send_message("Hello")
