import csv
from pathlib import Path

file_path = Path("data/cities.csv")

# Load the CSV
with open(file_path, newline='') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# --- Basic stats ---
print(f"Total rows: {len(rows)}")
print(f"Columns: {list(rows[0].keys())}")

# --- First 5 rows ---
print("\nFirst 5 rows:")
for row in rows[:5]:
    print(row)

# --- Column profiling ---
print("\nColumn profile:")
for col in rows[0].keys():
    non_empty = sum(1 for row in rows if row[col].strip() != "")
    print(f"  {col}: {non_empty}/{len(rows)} non-empty")