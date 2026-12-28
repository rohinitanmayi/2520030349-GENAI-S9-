# Week 2 - Provider-Agnostic LLM Client

`LLMProvider` (abstract) -> `GeminiProvider` (cloud) / `OllamaProvider` (local) -> `LLMClient`.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## API key
Copy `.env.example` to `.env` and paste your key after `GEMINI_API_KEY=`.
(Only needed for the `gemini` option; `ollama` needs Ollama running locally with `llama3.2` pulled.)

## Run
```
python main.py
```
Choose `gemini` or `ollama`, then type a question.

## Unit test (no API key or network needed)
```
python -m unittest -v
```
Uses a fake provider, so it passes offline.

## Troubleshooting
If Gemini returns a 404 / model-not-found error, change the model name in `GeminiProvider.generate` in `llm_client.py`.
