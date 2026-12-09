
import pandas as pd
import os

print("=" * 50)
print("COVID-19 DATA CLEANING")
print("=" * 50)

# Load original dataset
file_path = "data/raw/covid_data.csv"
df = pd.read_csv(file_path, low_memory=False)

print("\nOriginal dataset:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove duplicate records
df = df.drop_duplicates()

# Remove records without country or date
df = df.dropna(subset=["country", "date"])

# Sort records
df = df.sort_values(["country", "date"])

# Create year and month columns
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

# Calculate death rate as a percentage
df["death_rate"] = (
    df["total_deaths"] / df["total_cases"] * 100
).where(df["total_cases"] > 0)

# Save cleaned dataset
output_path = "data/processed/covid_cleaned.csv"

os.makedirs("data/processed", exist_ok=True)
df.to_csv(output_path, index=False)

print("\nCLEANING COMPLETED")
print("------------------------------")
print("Final rows:", df.shape[0])
print("Final columns:", df.shape[1])
print("Missing dates:", df["date"].isna().sum())
print("Duplicate records:", df.duplicated().sum())
print("Output file:", output_path)
print("\nCOVID DATA CLEANED SUCCESSFULLY")
