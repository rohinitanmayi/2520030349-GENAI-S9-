# Week 5 - Token Economics and Budget Planner

Reads usage assumptions, prices, rate limits and budgets from `.env`, then reports daily/monthly
cost, peak RPM/TPM (with safety margin) and PASS/REVIEW checks.

## Setup (VS Code terminal, Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then in VS Code: Ctrl+Shift+P -> "Python: Select Interpreter" -> choose `.venv`.

## Run
```
python budget.py
```

## Unit tests
```
python -m unittest -v
```
4 tests: cost estimate, capacity pass, RPM limit fail, monthly budget fail.

## Note on the output
With the assumptions in `.env` (4,000 requests/day, 1,200 in / 2,000 out tokens) the estimate is
$11.04/day and $331.20/month, so all four checks show REVIEW and the recommendation is to revise
assumptions, limits or design. This is the correct result for those inputs. Edit `.env` to model other scenarios.
