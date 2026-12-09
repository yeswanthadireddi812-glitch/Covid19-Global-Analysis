
import mysql.connector
import pandas as pd

print("=" * 50)
print("COVID-19 SQL DATA EXPORT")
print("=" * 50)

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=input("Enter MySQL root password: "),
    database="covid19_analysis"
)

query = """
SELECT
    country,
    code,
    continent,
    date,
    total_cases,
    total_deaths,
    death_rate,
    population,
    people_fully_vaccinated
FROM (
    SELECT
        country,
        code,
        continent,
        date,
        total_cases,
        total_deaths,
        death_rate,
        population,
        people_fully_vaccinated,
        ROW_NUMBER() OVER (
            PARTITION BY code
            ORDER BY date DESC
        ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
) AS latest
WHERE rn = 1
ORDER BY total_cases DESC
"""

df = pd.read_sql(query, connection)

output_file = "reports/latest_country_statistics.csv"
df.to_csv(output_file, index=False)

connection.close()

print("\nEXPORT COMPLETED SUCCESSFULLY")
print("Total countries:", len(df))
print("Total columns:", len(df.columns))
print("File created:", output_file)
print("\nFirst 5 records:")
print(df.head().to_string(index=False))
