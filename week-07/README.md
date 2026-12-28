# Week 7 - Next-Token Probabilities with GPT-2

Loads GPT-2, converts next-token logits to probabilities with softmax and prints the top 5 candidates for four prompts. Saves `week7_probability_results.csv`.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## Run
```
python main.py
```
First run downloads GPT-2 (internet needed once). Re-running regenerates the CSV (a sample from your run is included).
