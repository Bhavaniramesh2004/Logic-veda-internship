import pandas as pd


def protect_farmer_data(df, code_mapping):
    """Replace farmer identifiers with approved codes."""

    df = df.copy()

    # Standardize existing identifiers
    party_codes = df["PARTY_CODE"].astype("string").str.strip()

    # Assign consistent farmer codes
    df["farmer_code"] = party_codes.map(code_mapping)

    # Flag missing or unrecognized identifiers
    df["privacy_valid"] = (
        df["farmer_code"]
        .astype("string")
        .str.fullmatch(r"F[0-9]{3,}", na=False)
    )

    # Remove invalid codes
    df.loc[~df["privacy_valid"], "farmer_code"] = pd.NA

    # Return only approved output columns
    return df[[
        "farmer_code",
        "quantity_kg",
        "privacy_valid"
    ]]


if __name__ == "__main__":

    # Fictional test data only
    sample_data = pd.DataFrame({
        "PARTY_CODE": ["A101", "A102", "A103", "A101"],
        "PARTY_NAME": ["Sample A", "Sample B",
                       "Sample C", "Sample A"],
        "MOBILE": ["TEST1", "TEST2", "TEST3", "TEST1"],
        "quantity_kg": [200, 500, 250, 300]
    })

    # Fictional mapping for testing only
    code_mapping = {
        "A101": "F001",
        "A102": "F002",
        "A103": "F003"
    }

    result = protect_farmer_data(
        sample_data, code_mapping
    )

    print(result)