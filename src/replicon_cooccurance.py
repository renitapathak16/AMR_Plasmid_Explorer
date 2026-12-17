
import pandas as pd
from itertools import combinations
from collections import Counter
from pathlib import Path

# Load master dataset
df = pd.read_csv(
    "data/processed/plasmid_master.csv",
    low_memory=False
)

pair_counts = Counter()
plasmids_with_multiple_replicons = 0
plasmids_with_amr = 0

# Examine each plasmid
for _, row in df.iterrows():

    if pd.isna(row["replicon_types"]):
        continue

    replicons = sorted(set(
        r.strip()
        for r in row["replicon_types"].split(";")
        if r.strip().startswith("Inc")
    ))

    # Keep plasmids with multiple Inc classifications
    if len(replicons) >= 2:

        plasmids_with_multiple_replicons += 1

        if row["amr_gene_count"] > 0:
            plasmids_with_amr += 1

        # Count pairs of co-occurring classifications
        for pair in combinations(replicons, 2):
            pair_counts[pair] += 1


# Convert results into a table
results = pd.DataFrame(
    [
        {
            "replicon_1": pair[0],
            "replicon_2": pair[1],
            "cooccurrence_count": count
        }
        for pair, count in pair_counts.items()
    ]
)

results = results.sort_values(
    "cooccurrence_count",
    ascending=False
)

# Save results
output = Path("data/processed")
results.to_csv(
    output / "replicon_cooccurrence.csv",
    index=False
)

print("\nREPLICON CO-OCCURRENCE ANALYSIS")
print("=" * 50)

print(
    "Plasmids with multiple Inc classifications:",
    plasmids_with_multiple_replicons
)

print(
    "Among these, plasmids with AMR annotations:",
    plasmids_with_amr
)

print("\nTOP 15 REPLICON PAIRS")

print(results.head(15).to_string(index=False))

print("\nSaved to data/processed/replicon_cooccurrence.csv")
