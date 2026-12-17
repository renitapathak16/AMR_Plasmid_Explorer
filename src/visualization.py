
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load master dataset
df = pd.read_csv(
    "data/processed/plasmid_master.csv",
    low_memory=False
)

# Create output folder
output_folder = Path("data/processed/figures")
output_folder.mkdir(parents=True, exist_ok=True)


# GRAPH 1: Most frequent AMR genes
genes = (
    df["amr_genes"]
    .dropna()
    .str.split("; ")
    .explode()
)

gene_counts = genes.value_counts().head(10)

plt.figure(figsize=(10, 6))
gene_counts.sort_values().plot(kind="barh")
plt.title("Top 10 AMR Genes Across Plasmid Records")
plt.xlabel("Number of plasmids")
plt.ylabel("AMR Gene")
plt.tight_layout()
plt.savefig(output_folder / "top_amr_genes.png", dpi=300)
plt.show()


# GRAPH 2: Most frequent replicon types
replicons = (
    df["replicon_types"]
    .dropna()
    .str.split("; ")
    .explode()
)

replicon_counts = replicons.value_counts().head(10)

plt.figure(figsize=(10, 6))
replicon_counts.sort_values().plot(kind="barh")
plt.title("Top 10 Plasmid Replicon Types")
plt.xlabel("Number of plasmids")
plt.ylabel("Replicon Type")
plt.tight_layout()
plt.savefig(output_folder / "top_replicon_types.png", dpi=300)
plt.show()


# GRAPH 3: Predicted mobility distribution
mobility_counts = df["predicted_mobility"].value_counts()

plt.figure(figsize=(8, 6))
mobility_counts.plot(kind="bar")
plt.title("Distribution of Predicted Plasmid Mobility")
plt.xlabel("Mobility Classification")
plt.ylabel("Number of Plasmids")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output_folder / "mobility_distribution.png", dpi=300)
plt.show()


# GRAPH 4: Annotation coverage
coverage = pd.Series({
    "AMR annotated": (df["amr_gene_count"] > 0).sum(),
    "Replicon annotated": (df["replicon_hit_count"] > 0).sum(),
    "Both annotated": (
        (df["amr_gene_count"] > 0) &
        (df["replicon_hit_count"] > 0)
    ).sum()
})

plt.figure(figsize=(8, 6))
coverage.plot(kind="bar")
plt.title("AMR and Replicon Annotation Coverage")
plt.ylabel("Number of plasmids")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(output_folder / "annotation_coverage.png", dpi=300)
plt.show()

print("\nAll four graphs have been created!")
print("Saved in:", output_folder)
