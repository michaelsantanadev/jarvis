
from fastapi import FastAPI, HTTPException

from jarvis.ai.engine import AIEngine
from jarvis.core.exceptions import AIEngineError, InvalidPromptError
from jarvis.server.schemas import ChatRequest, ChatResponse

app = FastAPI(
    title="JARVIS API",
    description="Local AI assistant API",
    version="0.1.0",
)

engine = AIEngine()


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "jarvis",
        "version": "0.1.0",
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        response = engine.generate(request.prompt)

    except InvalidPromptError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except AIEngineError as error:
        raise HTTPException(
            status_code=503,
            detail="AI service unavailable.",
        ) from error

    return ChatResponse(
        response=response,
        model=engine.model,
    )
