
# JARVIS

A privacy-focused local AI desktop assistant built with Python.

## Project Status

Version: 0.1.0 — Foundation

JARVIS is currently under active development.

## Features

- Local AI inference using Ollama and Qwen3.
- REST API powered by FastAPI.
- Command-line interface.
- Input validation and error handling.
- Automated testing and continuous integration.

## Technology Stack

- Python 3.12
- Ollama
- Qwen3 8B
- FastAPI
- Uvicorn
- Pydantic
- HTTPX
- Pytest
- Ruff
- GitHub Actions

## Requirements

- Windows
- Python 3.12
- Git
- Ollama

## Installation

Clone the repository:

```powershell
git clone https://github.com/michaelsantanadev/jarvis.git
cd jarvis
```

Create the virtual environment:

```powershell
python -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

Download the AI model:

```powershell
ollama pull qwen3:8b
```

## Usage

Ensure Ollama is running.

Start the API server:

```powershell
.\.venv\Scripts\python.exe -m uvicorn jarvis.server.app:app --host 127.0.0.1 --port 8000
```

Open a second terminal and start the client:

```powershell
.\.venv\Scripts\python.exe -m jarvis.client.cli
```

## Testing

```powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m ruff check .
```

## Security

The API is intended for local use only.
Remote authentication is not yet implemented.
AI inference is performed locally.

## Roadmap

- [x] Project foundation
- [ ] Voice interaction
- [ ] Wake word detection
- [ ] Persistent memory
- [ ] Secure system automation
- [ ] Screen understanding
- [ ] Multi-device connectivity
- [ ] Graphical user interface

## License

MIT License.
