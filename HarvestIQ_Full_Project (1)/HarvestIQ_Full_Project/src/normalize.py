import math
import re
import pandas as pd

UNIT_TO_KG = {"MAN": 20.0, "MAU ND": 20.0, "MAUND": 20.0, "QTL": 100.0,
              "QUINTAL": 100.0, "KG": 1.0, "KGS": 1.0}
PURCHASE_TYPES = {"PUR", "PURCHASE", "KAPAS KHARIDI"}

def normalize_date(value):
    if pd.isna(value) or str(value).strip() == "":
        return pd.NaT
    return pd.to_datetime(value, errors="coerce", dayfirst=True)

def parse_moisture(value):
    if pd.isna(value) or str(value).strip() == "":
        return None, False, "MISSING"
    s = str(value).strip().lower().replace("%", "")
    if s == "high":
        return 12.0, True, "HIGH_ASSUMED_12"
    try:
        return float(s), False, "NUMERIC"
    except ValueError:
        return None, False, "INVALID"

def moisture_deduction_pct(moisture):
    """BRD: 1% gross-weight deduction for each full point above 8%."""
    if moisture is None or pd.isna(moisture):
        return None
    return max(0, math.floor(float(moisture) - 8.0))

def parse_deduction(value, gross_kg):
    if pd.isna(value) or str(value).strip() == "":
        return None, "MISSING"
    s = str(value).strip()
    if s.endswith("%"):
        try:
            pct = float(s[:-1])
            return gross_kg * pct / 100.0, "PERCENT_OF_GROSS_WEIGHT"
        except ValueError:
            return None, "INVALID"
    try:
        return float(s), "KG"
    except ValueError:
        return None, "INVALID"

def market_for_purchase(value):
    s = "" if pd.isna(value) else str(value).strip().lower()
    if "gondal" in s and "yard" in s:
        return "Gondal"
    if "factory" in s or "gate" in s:
        return "Rajkot"
    if s == "gondal":
        return "Gondal"
    if "rajkot" in s:
        return "Rajkot"
    return None

def market_price_type_for_grade(grade):
    g = "" if pd.isna(grade) else str(grade).strip().lower()
    return {"fine": "max", "medium": "modal", "kala": "min"}.get(g, "modal_pending_mapping")

def normalize_purchase(df, source_file):
    df = df.copy()
    df.columns = [str(c).strip().upper() for c in df.columns]
    df["source_file"] = source_file
    df["source_row_number"] = range(2, len(df) + 2)
    df["source_row_id"] = df["source_file"].astype(str) + ":" + df["source_row_number"].astype(str)

    for col in ["TXN_DATE", "PAY_DATE"]:
        if col in df.columns:
            df[col + "_CLEAN"] = df[col].map(normalize_date)
    df["TYPE_CLEAN"] = df["TYPE"].astype(str).str.strip().str.upper()
    df["IS_KAPAS_PURCHASE"] = df["TYPE_CLEAN"].isin(PURCHASE_TYPES)

    df["UNIT_CLEAN"] = df["UNIT"].astype(str).str.strip().str.upper()
    df["UNIT_KG_FACTOR"] = df["UNIT_CLEAN"].map(UNIT_TO_KG)
    df["QTY_NUM"] = pd.to_numeric(df["QTY"], errors="coerce")
    df["GROSS_KG"] = df["QTY_NUM"] * df["UNIT_KG_FACTOR"]
    df["RATE_NUM"] = pd.to_numeric(df["RATE"], errors="coerce")

    parsed = df["MOISTURE"].map(parse_moisture)
    df["MOISTURE_PCT"] = parsed.map(lambda x: x[0])
    df["MOISTURE_HIGH_ASSUMED"] = parsed.map(lambda x: x[1])
    df["MOISTURE_STATUS"] = parsed.map(lambda x: x[2])
    df["MOISTURE_DEDUCTION_PERCENT"] = df["MOISTURE_PCT"].map(moisture_deduction_pct)
    df["MOISTURE_DEDUCTION_KG"] = df["GROSS_KG"] * df["MOISTURE_DEDUCTION_PERCENT"] / 100.0
    df["MOISTURE_NET_KG"] = df["GROSS_KG"] - df["MOISTURE_DEDUCTION_KG"]

    if "AMOUNT" in df.columns:
        df["AMOUNT_NUM"] = pd.to_numeric(df["AMOUNT"], errors="coerce")
    else:
        df["AMOUNT_NUM"] = pd.NA

    # Rate conversion uses BRD threshold; retain a flag because source unit is not explicit.
    df["RATE_BASIS_INFERRED"] = df["RATE_NUM"].map(
        lambda x: "PER_MAN" if pd.notna(x) and x < 3000 else ("PER_QUINTAL" if pd.notna(x) else "MISSING")
    )
    df["RATE_PER_QUINTAL"] = df.apply(
        lambda r: r["RATE_NUM"] * 5 if r["RATE_BASIS_INFERRED"] == "PER_MAN"
        else r["RATE_NUM"] if r["RATE_BASIS_INFERRED"] == "PER_QUINTAL" else pd.NA, axis=1
    )
    # Comparable rate is amount divided by moisture-adjusted weight; use amount if available.
    df["PURCHASE_RATE_PER_QUINTAL_NET"] = df.apply(
        lambda r: (r["AMOUNT_NUM"] / (r["MOISTURE_NET_KG"] / 100.0))
        if pd.notna(r["AMOUNT_NUM"]) and pd.notna(r["MOISTURE_NET_KG"]) and r["MOISTURE_NET_KG"] > 0
        else r["RATE_PER_QUINTAL"], axis=1
    )
    df["COMPARISON_MARKET"] = df["MARKET"].map(market_for_purchase) if "MARKET" in df.columns else None
    df["MARKET_PRICE_TYPE"] = df["GRADE"].map(market_price_type_for_grade)
    df["DEDUCTION_KG_PARSED"] = df.apply(
        lambda r: parse_deduction(r.get("DEDUCTION_KG"), r["GROSS_KG"])[0], axis=1
    ) if "DEDUCTION_KG" in df.columns else pd.NA
    df["DEDUCTION_TYPE"] = df.apply(
        lambda r: parse_deduction(r.get("DEDUCTION_KG"), r["GROSS_KG"])[1], axis=1
    ) if "DEDUCTION_KG" in df.columns else "NOT_PROVIDED"

    return df
