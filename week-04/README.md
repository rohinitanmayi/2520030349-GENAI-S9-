# Week 4 - Tokenizer Comparison

Compares BPE (GPT-2), WordPiece (multilingual BERT) and SentencePiece (XLM-R) on English, Telugu and Hindi text: tokens, token IDs and token counts.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## Run
```
python tokenizer_comparison.py
```
The first run downloads the three tokenizers from Hugging Face, so an internet connection is needed once.
