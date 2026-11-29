
import httpx
from ollama import Client, ResponseError

from jarvis.ai.prompts import SYSTEM_PROMPT
from jarvis.core.exceptions import AIEngineError, InvalidPromptError


class AIEngine:
    def __init__(self, model: str = "qwen3:8b"):
        self.model = model
        self.client = Client(
            host="http://127.0.0.1:11434",
            timeout=60.0,
        )

    def generate(self, prompt: str) -> str:
        if not prompt.strip():
            raise InvalidPromptError("The prompt cannot be empty.")

        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT,
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                think=False,
            )

        except (ConnectionError, httpx.RequestError) as error:
            raise AIEngineError(
                "Unable to communicate with Ollama."
            ) from error

        except ResponseError as error:
            raise AIEngineError(
                "Ollama could not generate a response."
            ) from error

        content = response.message.content

        if not content or not content.strip():
            raise AIEngineError("The AI returned an empty response.")

        return content
