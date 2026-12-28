# Week-9: Visualise real attention weights in BERT and GPT-2

## Run (PowerShell, inside week-9)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python bert_attention.py      # close the plot window to finish
python gpt2_attention.py      # close the plot window to finish
python attentionheads.py      # asks: model (1/2), sentence, layer (1-12), head (1-12)
```
Sample input for attentionheads.py: `2`, `This is Gen AI course`, `5`, `3`.
Models are downloaded on the first run (internet needed).
