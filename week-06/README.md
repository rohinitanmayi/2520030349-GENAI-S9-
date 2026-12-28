# Week 6 - Golden Question Set Baseline (Release v0.1)

Sends 30 golden questions to a local Ollama model (`llama3.2`, temperature 0), scores each answer by
keyword coverage (PASS at 60% or above) and writes `baseline_results.csv`.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## Prerequisite
Ollama installed and running, with the model pulled:
```
ollama pull llama3.2
```

## Run
```
python main.py
```
Re-running overwrites `baseline_results.csv`.

## Included result (v0.1 baseline)
30 questions: 12 PASS, 18 REVIEW, average keyword coverage 49.17%.
