from pathlib import Path
import sys

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
DB_PATH = ROOT / "data" / "harvestiq.duckdb"

def main() -> None:
    csv_files = sorted(RAW_DIR.glob("SCGP_kapas_*.csv"))
    if not csv_files:
        raise SystemExit(
            f"No SCGP_kapas_*.csv files found in {RAW_DIR}\n"
            "Copy the twelve original monthly CSV files into data/raw/ first."
        )

    frames = []
    file_counts = []
    for csv_path in csv_files:
        # Read as strings and preserve blank cells; do not modify source files.
        df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)
        df.insert(0, "source_file", csv_path.name)
        df.insert(1, "source_row_number", range(1, len(df) + 1))
        file_counts.append((csv_path.name, len(df)))
        frames.append(df)

    combined = pd.concat(frames, ignore_index=True, sort=False)
    combined["row_status"] = ""
    combined["set_aside_reason"] = ""

    con = duckdb.connect(str(DB_PATH))
    try:
        con.register("incoming_rows", combined)
        con.execute("CREATE OR REPLACE TABLE raw_purchases AS SELECT * FROM incoming_rows")
        print("\nRows loaded per file:")
        for filename, count in file_counts:
            print(f"  {filename}: {count}")
        print(f"\nDatabase: {DB_PATH}")
        print("\nInitial row-status counts:")
        result = con.execute("""
            SELECT
                COUNT(*) AS total_rows,
                COUNT(*) FILTER (WHERE row_status IS NULL OR TRIM(row_status) = '') AS blank_rows,
                COUNT(*) FILTER (WHERE row_status = 'loaded') AS loaded_rows,
                COUNT(*) FILTER (WHERE row_status = 'loaded_with_correction') AS corrected_rows,
                COUNT(*) FILTER (WHERE row_status = 'set_aside') AS set_aside_rows
            FROM raw_purchases
        """).fetchdf()
        print(result.to_string(index=False))

        total, blank, loaded, corrected, set_aside = result.iloc[0].tolist()
        if total != blank or loaded + corrected + set_aside != 0:
            raise RuntimeError("Initial status check failed: expected every row to have a blank status.")
        print("\nPASS: every raw row currently has a blank status.")
        print("Next: review classification rules before assigning final statuses.")
    finally:
        con.close()

if __name__ == "__main__":
    main()
