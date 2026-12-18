# HarvestIQ – Week 2 Row Accounting Starter

This starter project creates a DuckDB raw table from the twelve monthly client CSV files and verifies that every source row initially has a blank status.

## 1. Folder setup

Copy the twelve original monthly CSV files into `data/raw/`.

Do not edit or resave the original CSV files. Do not commit client CSVs, farmer names, phone numbers, or other personal data to GitHub.

Expected input: the twelve monthly `SCGP_kapas_*.csv` files.

## 2. Install dependencies

Use Python 3.11 or newer:

```bash
python -m venv .venv
```

Windows CMD:
```cmd
.venv\Scripts\activate
pip install -r requirements.txt
```

## 3. Load the raw files

From the project root, run:

```bash
python src/load_raw.py
```

The script:
- Reads each CSV as text to preserve original values.
- Adds `source_file` and `source_row_number` for traceability.
- Creates `raw_purchases` in `data/harvestiq.duckdb`.
- Adds blank `row_status` and `set_aside_reason` fields.
- Prints row counts per file and the initial status counts.

## 4. Expected initial result

The supplied project brief states that the twelve files contain 4,235 rows in total. The script independently counts the actual files. If the count differs, stop and investigate; do not force the expected number.

Initially:
- `blank_rows` should equal `total_rows`.
- `loaded_rows`, `corrected_rows`, and `set_aside_rows` should all be zero.

## 5. Run the count query

Open the DuckDB database and run the SQL in `src/row_status_counts.sql`, or use the script's printed result.

## Important

This task is only the initial row-accounting setup. Do not assign final row labels until the team has agreed the row classification and correction rules. Every future `set_aside` row must have a written reason. Every corrected row must have its correction documented.

The raw table is an auditable working copy. Keep the original source files unchanged and stored securely.
