from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

BASE = Path(__file__).parent / "data" / "processed"
st.set_page_config(page_title="HarvestIQ | Kapas Procurement Analytics", layout="wide")
st.title("HarvestIQ – Kapas Procurement Analytics")
st.caption("Historical purchase vs APMC market comparison. Results are provisional until open business rules are approved.")

path = BASE / "daily_market_comparison.csv"
if not path.exists():
    st.warning("No processed comparison found. Add raw purchase and Agmarknet CSVs, then run: python -m src.pipeline")
    st.stop()

df = pd.read_csv(path)
if df.empty:
    st.info("The comparison output is empty.")
    st.stop()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
c1,c2,c3 = st.columns(3)
c1.metric("Matched purchase rows", f"{df['market_reference_per_quintal'].notna().sum():,}")
c2.metric("Rows without market match", f"{df['market_reference_per_quintal'].isna().sum():,}")
gap = df["gap_rs_per_quintal"].dropna()
c3.metric("Average gap (₹/quintal)", f"{gap.mean():,.2f}" if len(gap) else "N/A")

st.subheader("Daily purchase rate vs APMC modal price")
daily = df.dropna(subset=["date","market_reference_per_quintal"]).groupby(["date","market"],as_index=False).agg(
    purchase_rate=("PURCHASE_RATE_PER_QUINTAL_NET","mean"),
    apmc_modal=("market_reference_per_quintal","mean"))
long = daily.melt(id_vars=["date","market"],var_name="series",value_name="rate")
st.plotly_chart(px.line(long,x="date",y="rate",color="series",facet_col="market",facet_col_wrap=1,
                        title="Daily rates (₹/quintal)"),use_container_width=True)

st.subheader("Estimated above/below market amount")
st.caption("This estimate is only meaningful after confirming grade mapping, rate basis, deductions and market match.")
st.metric("Estimated net gap (₹)", f"{df['estimated_above_market_amount'].sum(skipna=True):,.2f}")
st.dataframe(df, use_container_width=True)
