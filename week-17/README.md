# Week-17: RAG API with citations

## Run (PowerShell, inside week-17)
```powershell
pip install -r requirements.txt
python main.py
```
Open http://127.0.0.1:8000/docs, choose POST /ask, click "Try it out" and send
{"question": "What is retrieval augmented generation?", "k": 3}
Stop the server with Ctrl+C. Ollama is optional; without it the retrieved course text is returned.
