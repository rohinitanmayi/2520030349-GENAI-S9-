# Week-11: GPT-2 sampling sweep (temperature, top-k, top-p)

## Run (PowerShell, inside week-11)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python week-11.py
```
5 prompts x 5 temperatures x 3 top-k x 3 top-p = **225 generations** (80 new tokens each).
On CPU this takes roughly 10-25 minutes - leave the terminal untouched until it prints
`Sampling sweep completed.`

Output: `sampling_sweep_results.csv`. Fill the columns Failure_Type, Severity,
Quality_Score_1_to_5 and Reviewer_Comments after reviewing the responses.
