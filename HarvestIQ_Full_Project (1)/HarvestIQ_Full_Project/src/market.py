import pandas as pd

def normalize_market(df):
    """Accept Agmarknet CSV after header inspection; common header aliases supported."""
    df = df.copy()
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    aliases = {
        "price_date": "date", "arrival_date": "date", "market_name": "market",
        "market_center": "market", "commodity_name": "commodity",
        "modal_price_(rs./quintal)": "modal_price", "modal_price_rs_quintal": "modal_price",
        "min_price_(rs./quintal)": "min_price", "max_price_(rs./quintal)": "max_price",
        "min_price_rs_quintal": "min_price", "max_price_rs_quintal": "max_price",
        "arrivals_(tonnes)": "arrivals", "arrivals_tonnes": "arrivals"
    }
    df = df.rename(columns={k:v for k,v in aliases.items() if k in df.columns})
    required = ["date","market","modal_price"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Market CSV missing required columns after header mapping: {missing}. Inspect and extend aliases.")
    df["date"] = pd.to_datetime(df["date"], errors="coerce", dayfirst=True)
    df["market"] = df["market"].astype(str).str.strip().str.title()
    for c in ["min_price","max_price","modal_price","arrivals"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c].astype(str).str.replace(",","",regex=False), errors="coerce")
    df = df[df["market"].isin(["Rajkot","Gondal"])]
    df = df.dropna(subset=["date","modal_price"])
    return df
