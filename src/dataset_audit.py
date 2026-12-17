
import pandas as pd
from pathlib import Path

# Locate the raw data folder
folder = Path("data/raw")

# Load all four datasets
summary = pd.read_csv(folder / "plsdb_summary_raw.csv", low_memory=False)
amr = pd.read_csv(folder / "plsdb_amr_raw.csv", low_memory=False)
plasmidfinder = pd.read_csv(folder / "plsdb_plasmidfinder_raw.csv", low_memory=False)
mob = pd.read_csv(folder / "plsdb_mobtyping_raw.csv", low_memory=False)

datasets = {
    "Summary": summary,
    "AMR": amr,
    "PlasmidFinder": plasmidfinder,
    "MOB Typing": mob
}

# Check unique plasmid identifiers
print("\nUNIQUE PLASMID ACCESSIONS")
print("=" * 45)

for name, df in datasets.items():
    print(name, ":", df["NUCCORE_ACC"].nunique())

# Check duplicate accession records
print("\nDUPLICATE ACCESSION RECORDS")
print("=" * 45)

for name, df in datasets.items():
    duplicates = df["NUCCORE_ACC"].duplicated().sum()
    print(name, ":", duplicates)

# Check how many records overlap with Summary
summary_ids = set(summary["NUCCORE_ACC"].dropna())

print("\nACCESSION OVERLAP WITH SUMMARY")
print("=" * 45)

for name, df in datasets.items():
    dataset_ids = set(df["NUCCORE_ACC"].dropna())
    common_ids = summary_ids.intersection(dataset_ids)

    print(name, ":", len(common_ids), "matching accessions")
