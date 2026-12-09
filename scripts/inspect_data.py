
import pandas as pd
import os

print("=" * 60)
print("COVID-19 DATASET INSPECTION")
print("=" * 60)

file_path = "data/raw/covid_data.csv"

print("\nLoading COVID-19 dataset...")

df = pd.read_csv(file_path, low_memory=False)

print("\nDATASET INFORMATION")
print("-" * 40)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nCOLUMN NAMES")
print("-" * 40)

for column in df.columns:
    print(column)

print("\nFIRST 5 RECORDS")
print("-" * 40)
print(df.head().to_string())

print("\nMISSING VALUES")
print("-" * 40)
print(df.isnull().sum().sort_values(ascending=False).head(20))

print("\nDUPLICATE RECORDS")
print("-" * 40)
print("Duplicates:", df.duplicated().sum())

print("\nDATA TYPES")
print("-" * 40)
print(df.dtypes)

print("\nDATASET INSPECTION COMPLETED")
