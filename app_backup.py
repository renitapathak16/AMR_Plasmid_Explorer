
import streamlit as st
import pandas as pd
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AMR Plasmid Explorer",
    page_icon="🧬",
    layout="wide"
)

# =====================================================
# COLOUR THEME
# =====================================================

NAVY = "#0D1B2A"
MIDNIGHT = "#1B263B"
SLATE = "#415A77"
SAGE = "#778D7A"
BEIGE = "#D4C4A8"
IVORY = "#F4F1DE"

st.markdown(f"""
<style>
.stApp {{
    background-color: {NAVY};
    color: {IVORY};
}}

[data-testid="stSidebar"] {{
    background-color: {MIDNIGHT};
}}

[data-testid="stSidebar"] * {{
    color: {IVORY} !important;
}}

h1, h2, h3, h4 {{
    color: {IVORY} !important;
}}

p, li, label, .stMarkdown {{
    color: {IVORY};
}}

[data-testid="stMetric"] {{
    background-color: {MIDNIGHT};
    border: 1px solid {SLATE};
    padding: 18px;
    border-radius: 12px;
}}

[data-testid="stMetricLabel"] {{
    color: {BEIGE} !important;
}}

[data-testid="stMetricValue"] {{
    color: {IVORY} !important;
}}

div[data-testid="stDataFrame"] {{
    border: 1px solid {SLATE};
    border-radius: 10px;
}}

.stButton > button {{
    background-color: {SAGE};
    color: {NAVY};
    border-radius: 8px;
    border: none;
    font-weight: 600;
}}

.stDownloadButton > button {{
    background-color: {SLATE};
    color: {IVORY};
    border-radius: 8px;
}}

hr {{
    border-color: {SLATE};
}}

section[data-testid="stSidebar"] {{
    border-right: 1px solid {SLATE};
}}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATA
# =====================================================

DATA_PATH = Path("data/processed")


@st.cache_data
def load_data():

    master = pd.read_csv(
        DATA_PATH / "plasmid_master.csv",
        low_memory=False
    )

    pairs = pd.read_csv(
        DATA_PATH / "replicon_pair_amr.csv"
    )

    return master, pairs


try:
    df, replicon_pairs = load_data()

except Exception as error:
    st.error(f"Could not load project data: {error}")
    st.stop()


# =====================================================
# HELPER FUNCTION FOR EXPLANATIONS
# =====================================================

def explanation(what, why, relevance):

    st.markdown(f"""
    <div style="
        background-color:{MIDNIGHT};
        border-left:5px solid {SAGE};
        padding:16px 20px;
        border-radius:8px;
        margin:12px 0 22px 0;
        line-height:1.6;
    ">
    <p><b style="color:{BEIGE}">What is it?</b><br>
    {what}</p>

    <p><b style="color:{BEIGE}">Why does it matter?</b><br>
    {why}</p>

    <p><b style="color:{BEIGE}">How does it help our research?</b><br>
    {relevance}</p>
    </div>
    """, unsafe_allow_html=True)


def section_title(number, heading):
    st.markdown(f"## {number}. {heading}")


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown("# 🧬 AMR Explorer")
st.sidebar.caption("Computational plasmid research")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Project Overview",
        "AMR Analysis",
        "Replicon Analysis",
        "Plasmid Mobility",
        "Co-occurrence Explorer",
        "Plasmid Search",
        "Methodology & Limitations"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### DATA SOURCE")
st.sidebar.markdown("PLSDB 2025")
st.sidebar.caption("Publicly available plasmid annotations")

st.sidebar.markdown("### PROJECT TYPE")
st.sidebar.caption("Independent computational bioinformatics project")


# =====================================================
# PROJECT OVERVIEW
# =====================================================

if page == "Project Overview":

    st.title("AMR Plasmid Compatibility Explorer")

    st.markdown(
        "### Exploring plasmid-mediated antimicrobial resistance "
        "through computational analysis"
    )

    st.markdown(
        "A public-data bioinformatics project investigating "
        "antimicrobial resistance genes, plasmid replication "
        "classifications, mobility and co-detected replicon markers."
    )

    st.divider()

    total = len(df)
    amr = (df["amr_gene_count"] > 0).sum()
    replicon = (df["replicon_hit_count"] > 0).sum()

    both = (
        (df["amr_gene_count"] > 0) &
        (df["replicon_hit_count"] > 0)
    ).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total plasmids", f"{total:,}")
    c2.metric("AMR annotated", f"{amr:,}")
    c3.metric("Replicon annotated", f"{replicon:,}")
    c4.metric("Both annotations", f"{both:,}")

    st.divider()

    section_title("01", "Understanding the project")

    explanation(
        "Plasmids are DNA molecules separate from the bacterial "
        "chromosome. They can carry genes, including genes associated "
        "with antimicrobial resistance.",
        "Some plasmids can contribute to the spread of resistance "
        "determinants between bacteria.",
        "This project examines public plasmid annotations to explore "
        "the relationship between AMR genes, replication classifications "
        "and mobility features."
    )

    st.subheader("Research question")

    st.markdown("""
    **Can publicly available plasmid annotations help identify
    relationships between antimicrobial resistance determinants,
    plasmid replication classifications and mobility features that
    warrant further investigation into plasmid incompatibility?**
    """)

    st.divider()

    section_title("02", "Dataset coverage")

    coverage = pd.DataFrame({
        "Annotation": [
            "AMR annotations",
            "Replicon annotations",
            "Both annotations"
        ],
        "Plasmids": [
            amr,
            replicon,
            both
        ]
    })

    st.bar_chart(
        coverage.set_index("Annotation"),
        color=SAGE
    )

    st.caption(
        "Counts are based on annotations present in the downloaded "
        "PLSDB records, not experimentally confirmed biological absence."
    )

    st.divider()

    section_title("03", "What will you explore?")

    st.markdown("""
    - **AMR analysis:** Which resistance genes are most frequently annotated?
    - **Replicon analysis:** Which replication classifications occur most often?
    - **Mobility:** What proportion of plasmids are predicted to be conjugative,
      mobilizable or non-mobilizable?
    - **Co-occurrence:** Which Inc-type markers are detected together?
    - **Plasmid search:** What annotations are available for an individual
      plasmid accession?
    """)


# =====================================================
# AMR ANALYSIS
# =====================================================

elif page == "AMR Analysis":

      st.title("Antimicrobial Resistance Analysis")

      explanation(
        "Antimicrobial resistance (AMR) occurs when microorganisms "
        "can survive or grow despite exposure to antimicrobial agents. "
        "Plasmids may carry genes associated with these traits.",
        "Identifying resistance-associated genes helps us understand "
        "the genetic determinants represented in the dataset.",
        "We count annotated genes and drug-class labels to identify "
        "frequently represented resistance determinants and compare "
        "their distribution across plasmids."
    )

      st.divider()

      st.subheader("Most frequently annotated AMR genes")

genes = (
        df["amr_genes"]
        .dropna()
        .str.split("; ")
        .explode()
    )

    
    gene_counts = genes.value_counts()

    gene_limit = st.slider(
        "Number of genes to display",
        5, 30, 15
    )

    selected_genes = gene_counts.head(gene_limit)

    st.bar_chart(
        selected_genes,
        color=SAGE
    )

    st.dataframe(
        selected_genes.rename("Plasmid annotation count"),
        use_container_width=True
    )

    st.divider()

    st.subheader("Frequently annotated drug classes")

    class_data = df[
        ["NUCCORE_ACC", "drug_classes"]
    ].dropna().copy()

    class_data["drug_classes"] = (
        class_data["drug_classes"]
        .astype(str)
        .str.split("; ")
    )

    class_data = class_data.explode("drug_classes")

    class_data["drug_classes"] = (
        class_data["drug_classes"].str.strip()
    )

    class_data = class_data.drop_duplicates(
        ["NUCCORE_ACC", "drug_classes"]
    )

    class_counts = (
        class_data.groupby("drug_classes")["NUCCORE_ACC"]
        .nunique()
        .sort_values(ascending=False)
        .head(15)
    )

    st.bar_chart(
        class_counts,
        color=SLATE
    )

    st.dataframe(
        class_counts.rename("Unique plasmids"),
        use_container_width=True
    )

    st.caption(
        "Drug-class labels are shown as reported in PLSDB. "
        "Different labels may overlap biologically and should not "
        "automatically be treated as distinct drug categories."
    )

    st.divider()

    st.subheader("Why this analysis is useful")

    st.markdown("""
    1. Identifies frequently annotated resistance-associated genes.
    2. Helps explore which resistance categories occur in plasmids.
    3. Provides a basis for comparing AMR annotations with replicon
       classifications.
    4. Helps identify candidate relationships for further research.
    """)


# =====================================================
# CO-OCCURRENCE EXPLORER
# =====================================================

elif page == "Co-occurrence Explorer":

    st.title("Replicon Co-occurrence Explorer")

    explanation(
        "Co-occurrence means that two or more replicon markers "
        "are detected in the same plasmid record.",
        "Multiple replicon markers may reflect complex plasmid "
        "replication architecture. Their presence alone does not "
        "demonstrate incompatibility or the presence of separate plasmids.",
        "This analysis helps identify commonly observed combinations "
        "and compare their AMR annotation coverage for further "
        "investigation."
    )

    st.divider()

    minimum = st.slider(
        "Minimum plasmid count for a pair",
        min_value=1,
        max_value=500,
        value=100
    )

    filtered = replicon_pairs[
        replicon_pairs["total_plasmids"] >= minimum
    ].copy()

    sort_by = st.selectbox(
        "Sort pairs by",
        [
            "total_plasmids",
            "amr_percentage",
            "amr_annotated"
        ]
    )

    filtered = filtered.sort_values(
        sort_by,
        ascending=False
    )

    st.metric(
        "Replicon pairs matching filter",
        len(filtered)
    )

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download filtered pair results",
        filtered.to_csv(index=False),
        file_name="filtered_replicon_pairs.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("How should these results be interpreted?")

    st.markdown("""
    - High co-occurrence counts indicate frequently detected
      combinations in this dataset.
    - High AMR annotation percentages indicate a high proportion
      of records with at least one AMR annotation.
    - Neither result proves plasmid incompatibility.
    - Experimental or additional genomic evidence is required to
      establish biological incompatibility and plasmid displacement.
    """)


# =====================================================
# INDIVIDUAL PLASMID SEARCH
# =====================================================

elif page == "Plasmid Search":

    st.title("Individual Plasmid Explorer")

    explanation(
        "Each plasmid record has an accession identifier that links "
        "its available annotations across the PLSDB tables.",
        "Examining an individual record allows us to understand how "
        "AMR genes, replicon markers and mobility features are "
        "represented together.",
        "This feature makes the project useful for exploring "
        "individual records rather than only studying population-level "
        "frequency patterns."
    )

    accession = st.text_input(
        "Enter plasmid accession",
        placeholder="Example: NZ_CP157204.1"
    )

    if accession:

        result = df[
            df["NUCCORE_ACC"].astype(str).str.upper()
            == accession.strip().upper()
        ]

        if not result.empty:

            st.success("Plasmid record found!")

            st.dataframe(
                result.T.rename(columns={result.index[0]: "Value"}),
                use_container_width=True
            )

            st.download_button(
                "Download this plasmid record",
                result.to_csv(index=False),
                file_name=f"{accession}_record.csv",
                mime="text/csv"
            )

        else:
            st.warning("No matching accession was found.")

    else:
        st.info(
            "Enter a plasmid accession number to inspect its annotations."
        )


# =====================================================
# METHODOLOGY AND LIMITATIONS
# =====================================================

elif page == "Methodology & Limitations":

    st.title("Methodology and Scientific Limitations")

    st.markdown("## 1. Data source")

    st.markdown("""
    The project uses publicly available plasmid metadata and
    annotations from PLSDB 2025.

    Four tables were used:

    - Summary
    - Antimicrobial Resistances
    - PlasmidFinder Typing
    - Plasmid MOB Typing
    """)

    st.markdown("## 2. Computational workflow")

    st.markdown("""
    **Step 1 — Data inspection**

    Examined the structure, columns, missing values and record counts
    of each downloaded dataset.

    **Step 2 — Data integration**

    Used the common accession identifier `NUCCORE_ACC` to connect
    plasmid metadata and annotation tables.

    **Step 3 — Annotation aggregation**

    Grouped multiple AMR gene and replicon annotations by accession
    to preserve multiple annotations without multiplying master
    plasmid records.

    **Step 4 — Descriptive analysis**

    Calculated AMR gene frequencies, replicon frequencies, mobility
    distributions and annotation coverage.

    **Step 5 — Co-occurrence analysis**

    Identified pairs of Inc-type markers detected in the same
    plasmid records and compared their AMR annotation coverage.
    """)

    st.markdown("## 3. Important limitations")

    st.warning("""
    1. Database annotations are not equivalent to experimental
       confirmation of gene function or phenotype.

    2. Missing annotations do not prove biological absence.

    3. Co-occurring replicon markers do not prove plasmid
       incompatibility or the presence of separate plasmids.

    4. AMR annotation coverage does not establish antibiotic
       susceptibility or resistance phenotype.

    5. Database sampling and annotation methods can influence
       observed frequencies.

    6. This project does not experimentally demonstrate plasmid
       curing, displacement or restored antibiotic susceptibility.
    """)

    st.markdown("## 4. Future directions")

    st.markdown("""
    - Validate selected observations using additional genomic evidence.
    - Examine the relationship between replicon markers and
      plasmid maintenance systems.
    - Compare findings across independent datasets.
    - Incorporate experimental validation in a suitably supervised
      research setting.
    """)

    st.markdown("## 5. Reproducibility")

    st.markdown("""
    Raw source files are preserved separately from processed datasets.
    Python scripts document the inspection, integration and analysis
    workflow. The dashboard reads the generated processed files.
    """)


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "AMR Plasmid Compatibility Explorer | Independent "
    "Computational Bioinformatics Project | 2026"
)

st.caption(
    "Descriptive analysis of public plasmid annotations. "
    "Results should not be interpreted as experimental validation."
)
