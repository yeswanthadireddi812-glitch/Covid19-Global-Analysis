
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("COVID-19 DATA VISUALIZATION")
print("=" * 50)

# Load data
df = pd.read_csv("data/processed/covid_cleaned.csv")

# Remove aggregate records
df = df[
    df["code"].notna() &
    (~df["code"].str.startswith("OWID_"))
].copy()

df["date"] = pd.to_datetime(df["date"])

# Create reports folder
os.makedirs("reports", exist_ok=True)

sns.set_theme(style="whitegrid")

# Latest record for each country
latest = (
    df.sort_values("date")
      .groupby(["code", "country"], as_index=False)
      .tail(1)
)

# Chart 1: Top 10 countries by cases
top_cases = latest.nlargest(10, "total_cases")

plt.figure(figsize=(12, 6))
sns.barplot(data=top_cases, x="total_cases",
            y="country")
plt.title("Top 10 Countries - COVID-19 Cases")
plt.xlabel("Total Cases")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("reports/top_10_cases.png")
plt.close()

# Chart 2: Top 10 countries by deaths
top_deaths = latest.nlargest(10, "total_deaths")

plt.figure(figsize=(12, 6))
sns.barplot(data=top_deaths, x="total_deaths",
            y="country")
plt.title("Top 10 Countries - COVID-19 Deaths")
plt.xlabel("Total Deaths")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("reports/top_10_deaths.png")
plt.close()

# Global monthly cases
monthly = (
    df.groupby(df["date"].dt.to_period("M"))["new_cases"]
      .sum(min_count=1)
      .reset_index()
)

monthly["date"] = monthly["date"].astype(str)

plt.figure(figsize=(14, 6))
sns.lineplot(data=monthly, x="date", y="new_cases")
plt.title("Global Monthly COVID-19 Cases")
plt.xlabel("Month")
plt.ylabel("New Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_cases.png")
plt.close()

# Global monthly deaths
monthly_deaths = (
    df.groupby(df["date"].dt.to_period("M"))["new_deaths"]
      .sum(min_count=1)
      .reset_index()
)

monthly_deaths["date"] = monthly_deaths["date"].astype(str)

plt.figure(figsize=(14, 6))
sns.lineplot(data=monthly_deaths, x="date", y="new_deaths")
plt.title("Global Monthly COVID-19 Deaths")
plt.xlabel("Month")
plt.ylabel("New Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_deaths.png")
plt.close()

# Chart 5: Top 10 countries by death rate
death_rate = latest.dropna(
    subset=["death_rate"]
).nlargest(10, "death_rate")

plt.figure(figsize=(12, 6))
sns.barplot(data=death_rate, x="death_rate",
            y="country")
plt.title("Top 10 Countries - COVID-19 Death Rate")
plt.xlabel("Death Rate (%)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("reports/top_10_death_rate.png")
plt.close()

print("\nVISUALIZATION COMPLETED")
print("Five charts saved in reports folder.")
