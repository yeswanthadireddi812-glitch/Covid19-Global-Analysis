

import pandas as pd
import os

print("=" * 60)
print("COVID-19 COUNTRY-WISE DATA ANALYSIS")
print("=" * 60)

# Load cleaned dataset
df = pd.read_csv("data/processed/covid_cleaned.csv")

os.makedirs("reports", exist_ok=True)

# Keep individual country records
df = df[
    df["code"].notna() &
    (~df["code"].str.startswith("OWID_"))
].copy()

# Get latest record for each country
latest = (
    df.sort_values("date")
      .groupby(["code", "country"], as_index=False)
      .tail(1)
)

# Top 10 countries by confirmed cases
top_cases = (
    latest[["country", "total_cases"]]
    .dropna()
    .sort_values("total_cases", ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY CONFIRMED CASES")
print("-" * 50)
print(top_cases.to_string(index=False))

# Top 10 countries by deaths
top_deaths = (
    latest[["country", "total_deaths"]]
    .dropna()
    .sort_values("total_deaths", ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY TOTAL DEATHS")
print("-" * 50)
print(top_deaths.to_string(index=False))

# Save reports
top_cases.to_csv(
    "reports/top_10_countries_cases.csv", index=False
)

top_deaths.to_csv(
    "reports/top_10_countries_deaths.csv", index=False
)

print("\nCountries analysed:", latest["country"].nunique())
print("EDA ANALYSIS COMPLETED SUCCESSFULLY")
