
import pandas as pd
from pathlib import Path

# Load master dataset
df = pd.read_csv(
    "data/processed/plasmid_master.csv",
    low_memory=False
)

# Keep records with replicon annotations
replicons = df[
    ["NUCCORE_ACC", "replicon_types", "amr_gene_count"]
].dropna(subset=["replicon_types"]).copy()

# Split multiple replicon types into separate records
replicons["replicon_types"] = (
    replicons["replicon_types"].str.split("; ")
)

replicons = replicons.explode("replicon_types")

# Select Inc-type classifications
inc_replicons = replicons[
    replicons["replicon_types"].str.startswith(
        "Inc", na=False
    )
].copy()

# Group by replicon classification
results = inc_replicons.groupby("replicon_types").agg(
    plasmid_count=("NUCCORE_ACC", "nunique"),
    amr_annotated_count=(
        "amr_gene_count",
        lambda x: (x > 0).sum()
    )
).reset_index()

# Calculate annotation percentage
results["amr_annotation_percentage"] = (
    results["amr_annotated_count"] /
    results["plasmid_count"] * 100
).round(2)

# Sort by number of plasmids
results = results.sort_values(
    "plasmid_count", ascending=False
)

# Save complete results
output = Path("data/processed")
results.to_csv(
    output / "inc_replicon_amr_analysis.csv",
    index=False
)

# Display top 15
print("\nINC REPLICON AND AMR ASSOCIATION")
print("=" * 55)

print(results.head(15).to_string(index=False))

print("\nTotal Inc classifications:", len(results))

print("\nResults saved to:")
print(output / "inc_replicon_amr_analysis.csv")
