import pandas as pd

UNIT_CONVERSIONS = {
    "man": 20,
    "qtl": 100,
    "kg": 1
}


def standardize_units(df):
    """Convert cotton quantities into kilograms."""

    df = df.copy()

    units = df["UNIT"].astype("string").str.strip().str.lower()

    quantities = pd.to_numeric(
        df["QTY"], errors="coerce"
    )

    factors = units.map(UNIT_CONVERSIONS)

    valid = (
        quantities.notna()
        & (quantities > 0)
        & (quantities < float("inf"))
        & factors.notna()
    )

    df["quantity_kg"] = (quantities * factors).where(valid)
    df["unit_valid"] = valid

    return df


if __name__ == "__main__":

    sample_data = pd.DataFrame({
        "QTY": [10, 5, 250, 15],
        "UNIT": ["Man", "Qtl", "Kg", "Man"]
    })

    result = standardize_units(sample_data)

    print(result)