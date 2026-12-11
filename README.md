# Local LLM UI

A small local chat interface built with Streamlit. It sends messages to a
Qwen model through the Ollama chat API.

## Prerequisites

- Docker with Ollama running on `localhost:11434`
- Python 3.10 or newer

Pull the configured model once:

```bash
docker exec ollama ollama pull qwen2.5:1.5b
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
