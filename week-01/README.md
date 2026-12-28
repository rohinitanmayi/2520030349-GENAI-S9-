# Week 1 - Groq API Connection

Loads a Groq API key from `.env` and sends one prompt to `llama-3.3-70b-versatile`.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## API key
Copy `.env.example` to `.env` and paste your key after `GROQ_API_KEY=`.

## Run
```
python Week1.py
```
Expected: "Groq API key loaded successfully!", then the model's answer, then "Program completed!".
