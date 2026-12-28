# Week-13: Retrieval comparison - TF-IDF vs BM25 vs Sentence Transformers

## Run (PowerShell, inside week-13)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```
First run downloads the `all-MiniLM-L6-v2` model (internet needed).
It prints top-3 results per method for 5 queries and a final comparison table of top-1 results.
