# Transaction Analyzer

A small, beginner-friendly Python tool to load a CSV of transactions, auto-categorize spending by keywords, print totals by category, and show a simple chart.


## Requirements
- Python 3.8+ (your system Python or a virtual environment)
- pandas
- matplotlib

## Quick start (macOS / zsh)
### 1. Create a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install pandas matplotlib
```

### 3. Create a `transactions.csv` in the project folder (or use the example below).

#### Example `transactions.csv`

```
Date,Description,Amount
2025-11-01,McDonald's,-250
2025-11-02,Uber,-120
2025-11-02,Electricity Bill,-1800
2025-11-03,Amazon Purchase,-999
2025-11-04,Salary,50000
```

### 4. Run the app:

```bash
python main.py
```



