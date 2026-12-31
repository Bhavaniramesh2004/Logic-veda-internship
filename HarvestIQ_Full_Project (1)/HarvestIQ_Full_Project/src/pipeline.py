import json
import pandas as pd
from .config import RAW_PURCHASES, RAW_MARKET, PROCESSED
from .normalize import normalize_purchase
from .validate import validate_raw, row_audit
from .market import normalize_market
from .compare import compare_daily

def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    purchase_files = sorted(RAW_PURCHASES.glob("*.csv"))
    if not purchase_files:
        raise SystemExit(f"No purchase CSVs found in {RAW_PURCHASES}")
    normalized, audits, errors = [], [], []
    for path in purchase_files:
        raw = pd.read_csv(path, dtype=str, keep_default_na=False)
        errors.extend(validate_raw(raw, path.name))
        n = normalize_purchase(raw, path.name)
        normalized.append(n)
        audits.append(row_audit(n))
    if errors:
        raise SystemExit("\\n".join(errors))
    purchases = pd.concat(normalized, ignore_index=True)
    audit = pd.concat(audits, ignore_index=True)
    # Exact duplicates are listed for review, not silently removed.
    duplicate_mask = purchases.duplicated(subset=[c for c in purchases.columns if c not in {"source_file","source_row_number","source_row_id"}], keep=False)
    audit.loc[duplicate_mask.values, ["row_status","reason"]] = ["SET_ASIDE","Exact duplicate candidate; review before exclusion"]
    audit.to_csv(PROCESSED / "purchase_row_audit.csv", index=False)
    safe = purchases.drop(columns=[c for c in ["PARTY_NAME","MOBILE"] if c in purchases.columns], errors="ignore")
    safe.to_csv(PROCESSED / "purchase_clean.csv", index=False)

    market_files = sorted(RAW_MARKET.glob("*.csv"))
    if not market_files:
        raise SystemExit(f"No Agmarknet CSVs found in {RAW_MARKET}")
    market = pd.concat([normalize_market(pd.read_csv(f)) for f in market_files], ignore_index=True)
    market.to_csv(PROCESSED / "market_clean.csv", index=False)
    comparison = compare_daily(purchases, market)
    comparison.to_csv(PROCESSED / "daily_market_comparison.csv", index=False)
    summary = {
        "purchase_source_files": len(purchase_files),
        "purchase_rows": int(len(purchases)),
        "audit_rows": int(len(audit)),
        "audit_status_counts": audit["row_status"].value_counts(dropna=False).to_dict(),
        "market_rows": int(len(market)),
        "comparison_rows": int(len(comparison)),
        "missing_market_match_rows": int(comparison["market_reference_per_quintal"].isna().sum())
    }
    (PROCESSED / "data_quality_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
