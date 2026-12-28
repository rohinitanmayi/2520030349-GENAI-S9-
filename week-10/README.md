# Week-10: Encoder (BERT) vs Decoder (GPT-2) vs Encoder-Decoder (Flan-T5)

## Run (PowerShell, inside week-10)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python transformer_comparison.py
```
Downloads bert-base-uncased, gpt2 and google/flan-t5-base on first run (internet needed, ~2 GB).
Output file: `transformer_comparison_results.csv`.
