import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    ROOT / "data/processed/nhs_waiting_times.csv",
    parse_dates=["reporting_month"]
)

sns.set_theme(style="whitegrid")

# ==========================================
# 1. Inspect cleaned data
# ==========================================

print("Dataset shape:", df.shape)

print("\nSummary statistics:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

# Analyse the latest reporting month
latest_month = df["reporting_month"].max()

latest = df[
    df["reporting_month"] == latest_month
].copy()

month_label = latest_month.strftime("%B %Y")

# ==========================================
# 2. Provider performance analysis
# ==========================================

providers = latest.groupby(
    ["provider_code", "provider_name"],
    as_index=False
).agg(
    total_waiting=("total_waiting", "sum"),
    within_18_weeks=("within_18_weeks", "sum"),
    over_52_weeks=("over_52_weeks", "sum")
)

providers["performance_pct"] = (
    providers["within_18_weeks"]
    / providers["total_waiting"].replace(0, np.nan)
    * 100
)

providers["target_gap_pp"] = (
    92 - providers["performance_pct"]
).clip(lower=0)

print("\nTop 10 providers by waiting list:")

print(
    providers.nlargest(10, "total_waiting")
    [["provider_name", "total_waiting", "performance_pct"]]
)

# Save provider results
providers.to_csv(
    REPORT_DIR / "provider_performance.csv",
    index=False
)

# ==========================================
# 3. Specialty-level analysis
# ==========================================

specialties = latest.groupby(
    "specialty_name",
    as_index=False
).agg(
    total_waiting=("total_waiting", "sum"),
    within_18_weeks=("within_18_weeks", "sum"),
    over_52_weeks=("over_52_weeks", "sum")
)

specialties["performance_pct"] = (
    specialties["within_18_weeks"]
    / specialties["total_waiting"].replace(0, np.nan)
    * 100
)

specialties.to_csv(
    REPORT_DIR / "specialty_performance.csv",
    index=False
)

# ==========================================
# 4. Monthly trend analysis
# ==========================================

monthly = df.groupby(
    "reporting_month",
    as_index=False
).agg(
    total_waiting=("total_waiting", "sum"),
    within_18_weeks=("within_18_weeks", "sum"),
    over_52_weeks=("over_52_weeks", "sum")
)

monthly["performance_pct"] = (
    monthly["within_18_weeks"]
    / monthly["total_waiting"].replace(0, np.nan)
    * 100
)

monthly = monthly.sort_values("reporting_month")

monthly["mom_change_pct"] = (
    monthly["total_waiting"].pct_change() * 100
)

monthly.to_csv(
    REPORT_DIR / "monthly_performance.csv",
    index=False
)

# ==========================================
# 5. Chart: Top 10 provider backlogs
# ==========================================

top10 = providers.nlargest(10, "total_waiting")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top10,
    x="total_waiting",
    y="provider_name",
    color="#0072CE"
)

plt.title(f"Top 10 NHS Provider Waiting Lists — {month_label}")
plt.xlabel("Incomplete pathways")
plt.ylabel("Healthcare provider")

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "top10_provider_backlogs.png",
    dpi=300
)

plt.close()

# ==========================================
# 6. Chart: Treatment specialty backlogs
# ==========================================

plt.figure(figsize=(12, 7))

sns.barplot(
    data=specialties.nlargest(10, "total_waiting"),
    x="total_waiting",
    y="specialty_name",
    color="#005EB8"
)

plt.title(f"Top 10 Specialty Backlogs — {month_label}")
plt.xlabel("Incomplete pathways")
plt.ylabel("Treatment specialty")

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "specialty_backlogs.png",
    dpi=300
)

plt.close()

# ==========================================
# 7. Chart: Waiting-list trends
# ==========================================

if len(monthly) > 1:

    plt.figure(figsize=(12, 6))

    sns.lineplot(
        data=monthly,
        x="reporting_month",
        y="total_waiting",
        marker="o",
        color="#0072CE"
    )

    plt.title("Monthly NHS Waiting List Trends")
    plt.xlabel("Reporting month")
    plt.ylabel("Incomplete pathways")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "monthly_waiting_trends.png",
        dpi=300
    )

    plt.close()

# ==========================================
# 8. Chart: 18-week performance
# ==========================================

lowest = providers.dropna(
    subset=["performance_pct"]
).nsmallest(10, "performance_pct")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=lowest,
    x="performance_pct",
    y="provider_name",
    color="#E57373"
)

plt.axvline(
    92,
    color="green",
    linestyle="--",
    label="92% standard"
)

plt.title(f"Lowest 18-Week Performance — {month_label}")
plt.xlabel("Percentage within 18 weeks")
plt.ylabel("Provider")
plt.xlim(0, 100)
plt.legend()

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "provider_performance.png",
    dpi=300
)

plt.close()

print("\nEDA completed successfully.")
print("Reports and charts saved to:", REPORT_DIR)