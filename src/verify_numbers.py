
import pandas as pd
from pathlib import Path
from itertools import combinations
from collections import Counter

# ==========================================
# FILE LOCATIONS
# ==========================================

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

summary = pd.read_csv(
    RAW / "plsdb_summary_raw.csv",
    low_memory=False
)

amr = pd.read_csv(
    RAW / "plsdb_amr_raw.csv",
    low_memory=False
)

plasmidfinder = pd.read_csv(
    RAW / "plsdb_plasmidfinder_raw.csv",
    low_memory=False
)

mob = pd.read_csv(
    RAW / "plsdb_mobtyping_raw.csv",
    low_memory=False
)

master = pd.read_csv(
    PROCESSED / "plasmid_master.csv",
    low_memory=False
)

# ==========================================
# 1. BASIC DATASET VALIDATION
# ==========================================

print("\n" + "=" * 60)
print("DATA VERIFICATION REPORT")
print("=" * 60)

print("\n1. DATASET RECORD COUNTS")

datasets = {
    "Summary": summary,
    "AMR": amr,
    "PlasmidFinder": plasmidfinder,
    "MOB Typing": mob,
    "Master": master
}

for name, data in datasets.items():

    print(
        f"{name:15} "
        f"Rows: {len(data):8,} | "
        f"Unique accessions: "
        f"{data['NUCCORE_ACC'].nunique():,}"
    )

# ==========================================
# 2. UNIQUE ACCESSION COUNTS
# ==========================================

summary_ids = set(summary["NUCCORE_ACC"].dropna())
amr_ids = set(amr["NUCCORE_ACC"].dropna())
replicon_ids = set(plasmidfinder["NUCCORE_ACC"].dropna())
mob_ids = set(mob["NUCCORE_ACC"].dropna())
master_ids = set(master["NUCCORE_ACC"].dropna())

both_ids = amr_ids.intersection(replicon_ids)

print("\n2. ANNOTATION COVERAGE")

print("Total plasmids:", f"{len(summary_ids):,}")
print("AMR annotated:", f"{len(amr_ids):,}")
print("Replicon annotated:", f"{len(replicon_ids):,}")
print("Both annotations:", f"{len(both_ids):,}")

print("\n3. MASTER DATASET VALIDATION")

print("Master records:", f"{len(master):,}")
print("Unique master accessions:", f"{len(master_ids):,}")
print("Duplicate master records:",
      master["NUCCORE_ACC"].duplicated().sum())

print("Summary accessions missing from master:",
      len(summary_ids - master_ids))

print("AMR accessions missing from master:",
      len(amr_ids - master_ids))

print("Replicon accessions missing from master:",
      len(replicon_ids - master_ids))

# ==========================================
# 4. TOP AMR GENES
# ==========================================

print("\n4. TOP 15 AMR GENES")

gene_counts = (
    amr.dropna(subset=["gene_symbol"])
    .groupby("gene_symbol")["NUCCORE_ACC"]
    .nunique()
    .sort_values(ascending=False)
)

print(gene_counts.head(15).to_string())

# ==========================================
# 5. TOP DRUG CLASSES
# ==========================================

print("\n5. TOP 15 DRUG CLASSES")

class_counts = (
    amr.dropna(subset=["drug_class"])
    .groupby("drug_class")["NUCCORE_ACC"]
    .nunique()
    .sort_values(ascending=False)
)

print(class_counts.head(15).to_string())

# ==========================================
# 6. TOP REPLICON TYPES
# ==========================================

print("\n6. TOP 15 REPLICON TYPES")

replicon_counts = (
    plasmidfinder.dropna(subset=["typing"])
    .groupby("typing")["NUCCORE_ACC"]
    .nunique()
    .sort_values(ascending=False)
)

print(replicon_counts.head(15).to_string())

# ==========================================
# 7. PLASMID MOBILITY
# ==========================================

print("\n7. PREDICTED PLASMID MOBILITY")

mobility_counts = (
    mob.dropna(subset=["predicted_mobility"])
    .groupby("predicted_mobility")["NUCCORE_ACC"]
    .nunique()
    .sort_values(ascending=False)
)

print(mobility_counts.to_string())

# ==========================================
# 8. REPLICON CO-OCCURRENCE
# ==========================================

print("\n8. REPLICON CO-OCCURRENCE")

pair_counts = Counter()
pair_amr_counts = Counter()

for _, row in master.iterrows():

    if pd.isna(row["replicon_types"]):
        continue

    replicons = sorted(set(
        item.strip()
        for item in str(row["replicon_types"]).split(";")
        if item.strip().startswith("Inc")
    ))

    for pair in combinations(replicons, 2):

        pair_counts[pair] += 1

        if row["NUCCORE_ACC"] in amr_ids:
            pair_amr_counts[pair] += 1

pair_results = []

for pair, count in pair_counts.items():

    amr_count = pair_amr_counts[pair]

    pair_results.append({
        "Replicon 1": pair[0],
        "Replicon 2": pair[1],
        "Total plasmids": count,
        "AMR annotated": amr_count,
        "AMR percentage": round(
            amr_count / count * 100, 2
        )
    })

pair_df = pd.DataFrame(pair_results)

pair_df = pair_df.sort_values(
    "Total plasmids",
    ascending=False
)

print("Total distinct replicon pairs:", len(pair_df))

print("\nTOP 15 PAIRS")

print(pair_df.head(15).to_string(index=False))

# ==========================================
# 9. AUTOMATIC CHECKS
# ==========================================

print("\n" + "=" * 60)
print("AUTOMATIC VERIFICATION")
print("=" * 60)

checks = {
    "Summary has 72,360 unique plasmids":
        len(summary_ids) == 72360,

    "AMR has 29,742 unique plasmids":
        len(amr_ids) == 29742,

    "PlasmidFinder has 40,204 unique plasmids":
        len(replicon_ids) == 40204,

    "MOB has 72,360 unique plasmids":
        len(mob_ids) == 72360,

    "Master has 72,360 records":
        len(master) == 72360,

    "Master has no duplicate accessions":
        master["NUCCORE_ACC"].is_unique,

    "Both annotations equal 24,635":
        len(both_ids) == 24635,

    "All summary accessions are in master":
        summary_ids.issubset(master_ids)
}

for description, passed in checks.items():

    status = "PASS" if passed else "CHECK"

    print(f"[{status}] {description}")

print("\nVerification completed.")
print("No source files were modified.")

# ==========================================
# 10. DRUG CLASS COUNT COMPARISON
# ==========================================

print("\n10. DRUG CLASS COUNT COMPARISON")

# Count directly from original AMR dataset
raw_data = amr.dropna(subset=["drug_class"]).copy()

# Split combined drug classes into individual classes
raw_data["drug_class"] = (
    raw_data["drug_class"]
    .astype(str)
    .str.split(";")
)

raw_data = raw_data.explode("drug_class")

# Remove extra spaces
raw_data["drug_class"] = raw_data["drug_class"].str.strip()

# Count each drug class once per plasmid
raw_data = raw_data.drop_duplicates(
    ["NUCCORE_ACC", "drug_class"]
)

raw_counts = (
    raw_data.groupby("drug_class")["NUCCORE_ACC"]
    .nunique()
)
# Count from processed master dataset
master_data = master[
    ["NUCCORE_ACC", "drug_classes"]
].dropna().copy()

master_data["drug_classes"] = (
    master_data["drug_classes"].astype(str).str.split("; ")
)

master_data = master_data.explode("drug_classes")

master_data = master_data.drop_duplicates(
    ["NUCCORE_ACC", "drug_classes"]
)

master_counts = (
    master_data.groupby("drug_classes")["NUCCORE_ACC"]
    .nunique()
)

# Compare both methods
comparison = pd.concat(
    [
        raw_counts.rename("Raw AMR"),
        master_counts.rename("Master dataset")
    ],
    axis=1
).fillna(0)

comparison["Difference"] = (
    comparison["Master dataset"] - comparison["Raw AMR"]
)

print(
    comparison.sort_values(
        "Difference",
        key=abs,
        ascending=False
    ).head(20).to_string()
)
print("\nTOTAL DRUG CLASSES:", len(comparison))
print(
    "NUMBER OF MISMATCHES:",
    (comparison["Difference"] != 0).sum()
)
print(
    "ALL COUNTS MATCH:",
    (comparison["Difference"] == 0).all()
)