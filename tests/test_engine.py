
from unittest.mock import Mock

import pytest

from jarvis.ai.engine import AIEngine
from jarvis.core.exceptions import AIEngineError, InvalidPromptError


def test_generate_response():
    engine = AIEngine()
    engine.client = Mock()
    engine.client.chat.return_value.message.content = "Hello!"

    assert engine.generate("Hello") == "Hello!"


@pytest.mark.parametrize("prompt", ["", "   "])
def test_empty_prompt(prompt):
    engine = AIEngine()
    engine.client = Mock()

    with pytest.raises(InvalidPromptError):
        engine.generate(prompt)

    engine.client.chat.assert_not_called()


def test_connection_error():
    engine = AIEngine()
    engine.client = Mock()
    engine.client.chat.side_effect = ConnectionError()

    with pytest.raises(AIEngineError):
        engine.generate("Hello")


def test_empty_response():
    engine = AIEngine()
    engine.client = Mock()
    engine.client.chat.return_value.message.content = ""

    with pytest.raises(AIEngineError):
        engine.generate("Hello")
