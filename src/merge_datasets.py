
import pandas as pd
from pathlib import Path

# Define data locations
raw_folder = Path("data/raw")
processed_folder = Path("data/processed")

# Create processed folder if it does not exist
processed_folder.mkdir(parents=True, exist_ok=True)

# Load the four datasets
summary = pd.read_csv(raw_folder / "plsdb_summary_raw.csv", low_memory=False)
amr = pd.read_csv(raw_folder / "plsdb_amr_raw.csv", low_memory=False)
plasmidfinder = pd.read_csv(raw_folder / "plsdb_plasmidfinder_raw.csv", low_memory=False)
mob = pd.read_csv(raw_folder / "plsdb_mobtyping_raw.csv", low_memory=False)


# Function to combine unique annotations
def combine_unique(values):
    unique_values = values.dropna().astype(str).unique()
    return "; ".join(sorted(unique_values))


# 1. Summarise AMR information by plasmid
amr_summary = amr.groupby("NUCCORE_ACC").agg(
    amr_gene_count=("gene_symbol", "nunique"),
    amr_genes=("gene_symbol", combine_unique),
    drug_classes=("drug_class", combine_unique),
    antimicrobial_agents=("antimicrobial_agent", combine_unique)
).reset_index()


# 2. Summarise PlasmidFinder information by plasmid
replicon_summary = plasmidfinder.groupby("NUCCORE_ACC").agg(
    replicon_hit_count=("typing", "size"),
    replicon_types=("typing", combine_unique)
).reset_index()


# 3. Select useful MOB information
mob_columns = [
    "NUCCORE_ACC",
    "num_contigs",
    "rep_type",
    "relaxase_type",
    "mpf_type",
    "orit_type",
    "predicted_mobility",
    "primary_cluster_id",
    "observed_host_range_ncbi_name"
]

mob_selected = mob[mob_columns].copy()


# 4. Combine everything with Summary
master = summary.merge(
    amr_summary,
    on="NUCCORE_ACC",
    how="left",
    validate="one_to_one"
)

master = master.merge(
    replicon_summary,
    on="NUCCORE_ACC",
    how="left",
    validate="one_to_one"
)

master = master.merge(
    mob_selected,
    on="NUCCORE_ACC",
    how="left",
    validate="one_to_one"
)


# 5. Replace missing annotation counts with zero
master["amr_gene_count"] = master["amr_gene_count"].fillna(0).astype(int)
master["replicon_hit_count"] = master["replicon_hit_count"].fillna(0).astype(int)


# 6. Save the combined dataset
output_file = processed_folder / "plasmid_master.csv"
master.to_csv(output_file, index=False)


# 7. Display results
print("\nMASTER DATASET CREATED")
print("=" * 45)

print("Total plasmids:", len(master))
print("Total columns:", len(master.columns))
print("Plasmids with AMR annotations:", (master["amr_gene_count"] > 0).sum())
print("Plasmids with replicon annotations:", (master["replicon_hit_count"] > 0).sum())

print("\nFirst five records:")
print(master[[
    "NUCCORE_ACC",
    "Length",
    "amr_gene_count",
    "amr_genes",
    "replicon_types",
    "predicted_mobility"
]].head())

print("\nSaved to:", output_file)
