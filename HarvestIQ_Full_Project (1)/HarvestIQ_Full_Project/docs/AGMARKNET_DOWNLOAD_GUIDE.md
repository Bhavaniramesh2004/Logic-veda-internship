# Agmarknet download guide

1. Open https://agmarknet.gov.in/ or https://data.gov.in/.
2. Find the Government of India "Variety-wise Daily Market Prices" dataset.
3. Filter commodity to Cotton/Kapas as specified by the BRD.
4. Select Rajkot and Gondal APMCs.
5. Set start date to 01-Dec-2025 and end date to the latest date available, with the matching 12-month transaction period ending 30-Nov-2026 for this dataset.
6. Download daily prices and arrivals, retaining the original downloaded file unchanged.
7. Record the exact source page/dataset, download timestamp, commodity, variety, markets, date range and applied filters in `data/market_source_log.csv`.
8. Check min, max, modal price and arrivals columns. The pipeline requires date, market and modal price; extend aliases in `src/market.py` if the downloaded column labels differ.
9. Report missing dates for each market. Never manually fill them.
