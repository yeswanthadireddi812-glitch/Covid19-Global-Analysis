
import pandas as pd

print("=" * 50)
print("PREPARING COVID DATA FOR MYSQL")
print("=" * 50)

# Load cleaned dataset
df = pd.read_csv("data/processed/covid_cleaned.csv")

# Select columns matching MySQL table
columns = [
    "country",
    "code",
    "continent",
    "date",
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
    "population",
    "year",
    "month",
    "death_rate"
]

mysql_df = df[columns].copy()

# Replace missing values with empty fields
mysql_df = mysql_df.astype(object).where(
    pd.notna(mysql_df), ""
)

# Export CSV
output_file = "data/processed/covid_mysql.csv"

mysql_df.to_csv(output_file, index=False)

print("\nMYSQL CSV CREATED SUCCESSFULLY")
print("Total records:", len(mysql_df))
print("Total columns:", len(mysql_df.columns))
print("Output file:", output_file)

print("\nFIRST 5 RECORDS:")
print(mysql_df.head().to_string(index=False))
