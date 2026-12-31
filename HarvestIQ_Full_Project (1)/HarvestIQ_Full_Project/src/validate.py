import pandas as pd

REQUIRED = ["TXN_NO","TXN_DATE","TYPE","PARTY_CODE","VARIETY","GRADE","QTY","UNIT","RATE","MOISTURE"]

def validate_raw(df, filename):
    errors = []
    cols = {str(c).strip().upper() for c in df.columns}
    missing = sorted(set(REQUIRED) - cols)
    if missing:
        errors.append(f"{filename}: missing required columns: {missing}")
    if "TXN_NO" in cols and df["TXN_NO"].isna().any():
        errors.append(f"{filename}: TXN_NO has blank values")
    if "QTY" in cols:
        q = pd.to_numeric(df["QTY"], errors="coerce")
        if (q.dropna() <= 0).any():
            errors.append(f"{filename}: QTY has zero or negative values")
    if "RATE" in cols:
        rate = pd.to_numeric(df["RATE"], errors="coerce")
        if (rate.dropna() <= 0).any():
            errors.append(f"{filename}: RATE has zero or negative values")
    return errors

def row_audit(df):
    out = df[["source_file","source_row_number","source_row_id"]].copy()
    out["row_status"] = "LOADED_WITH_CORRECTION"
    out["reason"] = "Parsed and normalized by documented pipeline rules"
    invalid_date = df.get("TXN_DATE_CLEAN", pd.Series(pd.NaT, index=df.index)).isna()
    invalid_qty = df.get("GROSS_KG", pd.Series(pd.NA, index=df.index)).isna()
    non_purchase = ~df.get("IS_KAPAS_PURCHASE", pd.Series(False, index=df.index))
    out.loc[non_purchase, ["row_status","reason"]] = ["SET_ASIDE","Not a kapas purchase transaction"]
    out.loc[invalid_date & ~non_purchase, ["row_status","reason"]] = ["SET_ASIDE","Invalid or missing transaction date"]
    out.loc[invalid_qty & ~non_purchase, ["row_status","reason"]] = ["SET_ASIDE","Invalid quantity or unsupported unit"]
    return out
