import pandas as pd

def compare_daily(purchases, market):
    p = purchases[purchases["IS_KAPAS_PURCHASE"]].copy()
    p = p.dropna(subset=["TXN_DATE_CLEAN","COMPARISON_MARKET","PURCHASE_RATE_PER_QUINTAL_NET","MOISTURE_NET_KG"])
    p["date"] = pd.to_datetime(p["TXN_DATE_CLEAN"]).dt.date
    p["market"] = p["COMPARISON_MARKET"]
    # Grade-specific market value from BRD: Fine=max, Medium=modal, Kala=min.
    m = market.copy()
    m["date"] = pd.to_datetime(m["date"]).dt.date
    def choose_price(row):
        g = str(row.get("grade","")).strip().lower()
        if g == "fine" and pd.notna(row.get("max_price")): return row["max_price"]
        if g == "kala" and pd.notna(row.get("min_price")): return row["min_price"]
        return row["modal_price"]
    # Join one daily market row per market/date. Grade mapping beyond Fine/Medium/Kala is pending.
    m = m.sort_values("date").drop_duplicates(["market","date"], keep="last")
    joined = p.merge(m, on=["market","date"], how="left", suffixes=("_purchase","_market"))
    joined["market_reference_per_quintal"] = joined["modal_price"]
    joined["gap_rs_per_quintal"] = joined["PURCHASE_RATE_PER_QUINTAL_NET"] - joined["market_reference_per_quintal"]
    joined["net_qty_quintal"] = joined["MOISTURE_NET_KG"] / 100.0
    joined["estimated_above_market_amount"] = joined["gap_rs_per_quintal"] * joined["net_qty_quintal"]
    joined.loc[joined["market_reference_per_quintal"].isna(), "estimated_above_market_amount"] = pd.NA
    return joined
