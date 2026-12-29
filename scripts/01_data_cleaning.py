import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. Project configuration
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

files = sorted(RAW_DIR.glob("Incomplete-Provider*.xlsx"))

if not files:
    raise FileNotFoundError(
        "No Incomplete Provider Excel files found in data/raw."
    )

# ==========================================
# 2. Column configuration
# ==========================================

COLUMN_MAP = {
    "Region Code": "region_code",
    "Provider Code": "provider_code",
    "Provider Name": "provider_name",
    "Treatment Function Code": "specialty_code",
    "Treatment Function": "specialty_name",
    "Total number of incomplete pathways": "total_waiting",
    "Total within 18 weeks": "within_18_weeks",
    "Total 52 plus weeks": "over_52_weeks",
    "Total 65 plus weeks": "over_65_weeks",
    "Total 78 plus weeks": "over_78_weeks"
}

COUNT_COLUMNS = [
    "Total number of incomplete pathways",
    "Total within 18 weeks",
    "Total 52 plus weeks",
    "Total 65 plus weeks",
    "Total 78 plus weeks"
]

# ==========================================
# 3. Data cleaning function
# ==========================================

def clean_nhs_data(file_path):

    print(f"\nProcessing: {file_path.name}")

    with pd.ExcelFile(file_path) as workbook:

        # Extract reporting month from Excel metadata
        metadata = pd.read_excel(
            workbook,
            sheet_name="Provider",
            header=None,
            nrows=5
        )

        reporting_month = pd.to_datetime(
            str(metadata.iloc[4, 2]).strip(),
            format="%B %Y"
        )

        # Load data, starting at Excel row 14
        df = pd.read_excel(
            workbook,
            sheet_name="Provider",
            header=13
        )

    print("Original shape:", df.shape)

    # Remove empty formatting columns
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

    # Select relevant columns
    df = df[list(COLUMN_MAP.keys())].copy()

    # Standardise text fields
    for column in list(COLUMN_MAP.keys())[:5]:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

        if df[column].isna().any():
            raise ValueError(f"Missing identifier: {column}")

        if df[column].eq("").any():
            raise ValueError(f"Empty identifier: {column}")

    # Validate numeric fields
    for column in COUNT_COLUMNS:

        df[column] = pd.to_numeric(
            df[column],
            errors="raise"
        )

        if df[column].isna().any():
            raise ValueError(f"Missing values in {column}")

        if (df[column] < 0).any():
            raise ValueError(f"Negative values in {column}")

        if (df[column] % 1 != 0).any():
            raise ValueError(f"Non-integer counts in {column}")

        df[column] = df[column].astype("int64")

    # Check duplicate provider-specialty records
    if df.duplicated(
        ["Provider Code", "Treatment Function Code"]
    ).any():
        raise ValueError("Duplicate provider-specialty records found.")

    # Separate aggregate provider totals
    official_totals = df[
        df["Treatment Function Code"] == "C_999"
    ].copy()

    df = df[
        df["Treatment Function Code"] != "C_999"
    ].copy()

    # Reconcile detailed records against published NHS totals
    calculated = (
        df.groupby("Provider Code")[COUNT_COLUMNS]
        .sum()
        .sort_index()
    )

    official = (
        official_totals
        .set_index("Provider Code")[COUNT_COLUMNS]
        .sort_index()
    )

    pd.testing.assert_frame_equal(calculated, official)

    # Rename columns for SQL compatibility
    df = df.rename(columns=COLUMN_MAP)

    # Add reporting date
    df["reporting_month"] = reporting_month

    # Calculate pathways exceeding 18 weeks
    df["over_18_weeks"] = (
        df["total_waiting"] - df["within_18_weeks"]
    )

    # Calculate performance percentage
    df["performance_pct"] = (
        df["within_18_weeks"]
        / df["total_waiting"].replace(0, np.nan)
        * 100
    ).round(2)

    # Validate the ordering of waiting-time thresholds
    valid = (
        (df["total_waiting"] >= df["within_18_weeks"])
        & (df["over_18_weeks"] >= df["over_52_weeks"])
        & (df["over_52_weeks"] >= df["over_65_weeks"])
        & (df["over_65_weeks"] >= df["over_78_weeks"])
    )

    if not valid.all():
        raise ValueError("Invalid waiting-time counts found.")

    print("Cleaned shape:", df.shape)
    print("Reporting month:", reporting_month.strftime("%B %Y"))
    print("Provider totals reconciled successfully.")

    return df


# ==========================================
# 4. Process all monthly files
# ==========================================

all_data = []

for file in files:
    cleaned_data = clean_nhs_data(file)
    all_data.append(cleaned_data)

final_df = pd.concat(all_data, ignore_index=True)

# Check duplicates across reporting months
key = [
    "reporting_month",
    "provider_code",
    "specialty_code"
]

if final_df.duplicated(key).any():

    raise ValueError(
        "Duplicate monthly records found. "
        "Keep only one file per reporting month."
    )

final_df = final_df.sort_values(key).reset_index(drop=True)

# ==========================================
# 5. Export cleaned dataset
# ==========================================

output_path = PROCESSED_DIR / "nhs_waiting_times.csv"

final_df.to_csv(output_path, index=False)

# ==========================================
# 6. Display latest month KPIs
# ==========================================

latest_month = final_df["reporting_month"].max()

latest = final_df[
    final_df["reporting_month"] == latest_month
]

total_waiting = latest["total_waiting"].sum()
within_18 = latest["within_18_weeks"].sum()

performance = (
    within_18 / total_waiting * 100
    if total_waiting > 0 else np.nan
)

print("\n========== DATA CLEANING SUMMARY ==========")

print("Total cleaned records:", len(final_df))

print(
    "Reporting months:",
    final_df["reporting_month"].nunique()
)

print(
    "Providers in latest month:",
    latest["provider_code"].nunique()
)

print(f"Latest waiting pathways: {total_waiting:,}")

print(f"Within 18 weeks: {within_18:,}")

print(
    f"Over 18 weeks: {latest['over_18_weeks'].sum():,}"
)

print(
    f"Over 52 weeks: {latest['over_52_weeks'].sum():,}"
)

print(f"RTT performance: {performance:.2f}%")

print(f"\nCleaned dataset saved to: {output_path}")