# Week 8 - Scaled Dot-Product and Multi-Head Attention (PyTorch)

Implements scaled dot-product attention (with optional causal mask) and a multi-head attention module, then prints shapes, attention weights and outputs.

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
Inputs are random, so numbers differ each run. Each row of the attention weights sums to 1. The `Output Shape` lines should read `[1, 3, 4]` and `[1, 3, 8]`.
