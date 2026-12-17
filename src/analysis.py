
import pandas as pd
from pathlib import Path

# Load master dataset
file_path = Path("data/processed/plasmid_master.csv")
df = pd.read_csv(file_path, low_memory=False)

output_folder = Path("data/processed")

print("\nPLASMID DATA ANALYSIS")
print("=" * 45)

# 1. AMR annotation coverage
print("\n1. AMR ANNOTATION")
print("Plasmids with AMR annotations:",
      (df["amr_gene_count"] > 0).sum())


# Helper function: count unique plasmids per annotation

def count_unique_plasmids(column):

    data = df[["NUCCORE_ACC", column]].dropna().copy()

    data[column] = data[column].astype(str).str.split("; ")
    data = data.explode(column)

    data[column] = data[column].str.strip()

    # Remove repeated annotations within the same plasmid
    data = data.drop_duplicates(
        subset=["NUCCORE_ACC", column]
    )

    counts = (
        data.groupby(column)["NUCCORE_ACC"]
        .nunique()
        .sort_values(ascending=False)
    )

    return counts.head(15)


# 2. Most frequent AMR genes

gene_counts = count_unique_plasmids("amr_genes")

print("\n2. TOP 15 AMR GENES")
print(gene_counts)

gene_counts.to_csv(output_folder / "top_amr_genes.csv")


# 3. Most frequent drug classes

class_counts = count_unique_plasmids("drug_classes")

print("\n3. TOP 15 DRUG CLASSES")
print(class_counts)

class_counts.to_csv(output_folder / "top_drug_classes.csv")


# 4. Most frequent replicon types

replicon_counts = count_unique_plasmids("replicon_types")

print("\n4. TOP 15 REPLICON TYPES")
print(replicon_counts)

replicon_counts.to_csv(output_folder / "top_replicon_types.csv")

# 5. Mobility distribution
print("\n5. PLASMID MOBILITY")
print(df["predicted_mobility"].value_counts(dropna=False))

# 6. AMR and replicon annotation overlap
both = (
    (df["amr_gene_count"] > 0) &
    (df["replicon_hit_count"] > 0)
).sum()

print("\n6. AMR + REPLICON OVERLAP")
print("Plasmids with both annotations:", both)

print("\nAnalysis completed!")
