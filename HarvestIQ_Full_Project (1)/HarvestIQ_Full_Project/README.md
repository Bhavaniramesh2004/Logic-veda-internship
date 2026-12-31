# HarvestIQ – Kapas Procurement Analytics (Release 1.0)

A reproducible starter implementation for the Saurashtra Cotton project.

## Important
- This ZIP contains source code, configuration, tests, documentation and empty data folders.
- It does **not** contain the client's confidential monthly purchase files or downloaded Agmarknet records.
- Never put farmer names, mobile numbers, raw client files, credentials or private data in Git.
- The client/Hetal must approve unresolved business rules before production findings are issued.
- This project does not invent missing APMC prices. Missing dates are reported.

## Requirements
- Python 3.11+
- Windows PowerShell or a terminal
- Internet access only for manually downloading official Agmarknet data

## Setup (Windows)
```powershell
cd HarvestIQ_Full_Project
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Put files in place
1. Put the 12 original monthly purchase CSVs in `data/raw/purchases/`.
2. Put the original Agmarknet daily price/arrival CSV download(s) in `data/raw/market/`.
3. Do not edit raw files. Keep a separate note of source URL, download date, filters and period in `data/market_source_log.csv`.
4. Check column names against `config/columns.yml`. Rename only through documented code mappings, not by editing originals.

## Run the pipeline
```powershell
python -m src.pipeline
```

## Run the dashboard
```powershell
streamlit run app.py
```

## Run tests
```powershell
pytest -q
```

## Output files
Generated under `data/processed/`:
- `purchase_row_audit.csv` – one audit status per source row
- `purchase_clean.csv` – accepted purchase rows, with personal columns removed
- `market_clean.csv` – normalized market prices
- `daily_market_comparison.csv` – day/grade/market comparisons where a match exists
- `data_quality_summary.json` – validation and missing market-day summary

## Business rules encoded
- 1 Man = 20 kg; 1 Quintal = 100 kg.
- A rate below ₹3,000 is treated as ₹/Man; otherwise ₹/Quintal (BRD rule; flagged for review).
- Standard moisture basis is 8%. For each **full** percentage point above 8%, 1% of gross weight is deducted.
- `High` moisture is represented as 12% and flagged.
- Broker commission is kept separate from purchase price; the source amount basis must be confirmed before removing commission.
- Market price is ₹/Quintal. ₹/20kg = ₹/Quintal ÷ 5.
- Fine -> market maximum; Medium -> modal; Kala -> minimum. Other grades remain unmapped pending approved mapping.
- Factory gate -> Rajkot APMC; Gondal yard -> Gondal APMC. Other market labels remain unresolved.

## Important calculation caution
`DEDUCTION_KG` can contain kg or a percentage. This starter code parses it but does not silently combine it with moisture deduction. The client must confirm whether it is an additional operational deduction or already includes moisture deduction. The comparison pipeline uses moisture-adjusted net quantity only until that question is resolved.

## Security
`data/raw/`, `data/processed/`, `.env` and local exports are git-ignored. Use only farmer codes in outputs.
