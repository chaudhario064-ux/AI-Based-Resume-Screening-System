
import pandas as pd


def clean_candidate_data(data):

    df = pd.DataFrame(data)

    # Convert common missing-value text into actual missing values
    missing_values = [
        "",
        "not found",
        "none",
        "nan",
        "null",
        "n/a",
        "not available"
    ]

    for column in ["Name", "Email", "Phone"]:
        df[column] = df[column].replace(
            missing_values,
            pd.NA,
            regex=False
        )

    # Normalize email addresses
    df["Email"] = df["Email"].apply(
        lambda value: value.strip().lower()
        if isinstance(value, str) else value
    )

    # Remove duplicate records only when a valid email exists
    valid_email = (
        df["Email"].notna()
        & (df["Email"] != "")
    )

    duplicate_mask = (
        valid_email
        & df["Email"].duplicated(keep="first")
    )

    df = df[~duplicate_mask].copy()

    # Handle missing values
    df["Name"] = df["Name"].fillna("Unknown")
    df["Email"] = df["Email"].fillna("Not Available")
    df["Phone"] = df["Phone"].fillna("Not Available")

    # Remove extra spaces
    for column in ["Name", "Email", "Phone"]:
        df[column] = df[column].astype(str).str.strip()

    return df.reset_index(drop=True)


def get_data_summary(df):

    summary = {
        "Total Candidates": int(len(df)),
        "Missing Names": int((df["Name"] == "Unknown").sum()),
        "Missing Emails": int((df["Email"] == "Not Available").sum()),
        "Missing Phones": int((df["Phone"] == "Not Available").sum()),
        "Duplicate Emails": int(
            df.loc[
                df["Email"] != "Not Available",
                "Email"
            ].duplicated().sum()
        )
    }

    return summary
