
import pandas as pd
from itertools import combinations
from collections import defaultdict

# Load master dataset
df = pd.read_csv(
    "data/processed/plasmid_master.csv",
    low_memory=False
)

# Store counts for every replicon pair
pair_data = defaultdict(lambda: {
    "total_plasmids": 0,
    "amr_annotated": 0
})

# Examine every plasmid
for _, row in df.iterrows():

    if pd.isna(row["replicon_types"]):
        continue

    replicons = sorted(set(
        item.strip()
        for item in row["replicon_types"].split(";")
        if item.strip().startswith("Inc")
    ))

    # Generate pairs
    for pair in combinations(replicons, 2):

        pair_data[pair]["total_plasmids"] += 1

        if row["amr_gene_count"] > 0:
            pair_data[pair]["amr_annotated"] += 1


# Convert results into a DataFrame
records = []

for pair, values in pair_data.items():

    total = values["total_plasmids"]
    amr = values["amr_annotated"]

    records.append({
        "replicon_1": pair[0],
        "replicon_2": pair[1],
        "total_plasmids": total,
        "amr_annotated": amr,
        "amr_percentage": round(amr / total * 100, 2)
    })

results = pd.DataFrame(records)

# Sort by number of plasmids
results = results.sort_values(
    "total_plasmids",
    ascending=False
)

# Save results
results.to_csv(
    "data/processed/replicon_pair_amr.csv",
    index=False
)

print("\nREPLICON PAIR AND AMR ANALYSIS")
print("=" * 60)

print(results.head(15).to_string(index=False))

print("\nTotal replicon pairs:", len(results))

print("\nSaved to data/processed/replicon_pair_amr.csv")
