
import streamlit as st
import pandas as pd
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AMR Plasmid Compatibility Explorer",
    page_icon="🧬",
    layout="wide"
)

# =====================================================
# COLOUR THEME
# =====================================================

BACKGROUND = "#F5F2EC"
BURGUNDY = "#6E2236"
APRICOT = "#CE8690"
SAGE = "#777F5D"
ALOE = "#CCD2AB"
MOCHA = "#A47864"
BLUE = "#8DACBA"
DARK_TEXT = "#34252A"
WHITE = "#FFFFFF"


st.markdown("""
<style>

/* =========================================
   AMR PLASMID EXPLORER - ORIGINAL THEME
   ========================================= */

/* 1. Main application background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #F5F2EC !important;
    color: #34252A !important;
}

/* Main content text */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] label {
    color: #34252A;
}

/* 2. Sidebar — sage green from the metric cards */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {
    background-color: #CCD2AB !important;
}

[data-testid="stSidebar"] * {
    color: #34252A !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #6E2236 !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #34252A !important;
}

/* 3. Headings */
h1, h2, h3, h4 {
    color: #6E2236 !important;
}

/* 4. Metric cards */
[data-testid="stMetric"] {
    background-color: #CCD2AB !important;
    border: 1px solid #A47864;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #34252A !important;
}

[data-testid="stMetricValue"] {
    color: #6E2236 !important;
}

/* 5. Explanation cards */
.explanation {
    background-color: #FFFFFF !important;
    color: #34252A !important;
    border-left: 5px solid #777F5D !important;
    border-radius: 12px;
    padding: 20px;
}

.explanation p,
.explanation li,
.explanation strong {
    color: #34252A !important;
}

/* 6. Buttons */
.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background-color: #6E2236 !important;
    color: #F5F2EC !important;
    border: 1px solid #6E2236 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.stButton > button p,
[data-testid="stFormSubmitButton"] button p {
    color: #F5F2EC !important;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background-color: #CE8690 !important;
    border-color: #CE8690 !important;
    color: #34252A !important;
}

.stButton > button:hover p,
[data-testid="stFormSubmitButton"] button:hover p {
    color: #34252A !important;
}

/* 7. Accession search input */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #34252A !important;
    border: 1px solid #A47864 !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder {
    color: #777777 !important;
    opacity: 1 !important;
}

/* 8. Code blocks */
[data-testid="stCode"],
[data-testid="stCodeBlock"] {
    background-color: #FFFFFF !important;
    color: #34252A !important;
    border: 1px solid #A47864 !important;
    border-radius: 9px !important;
}

[data-testid="stCode"] pre,
[data-testid="stCode"] code,
[data-testid="stCodeBlock"] pre {
    background-color: #FFFFFF !important;
    color: #34252A !important;
}

/* 9. Alerts */
[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    color: #34252A !important;
    border: 1px solid #A47864 !important;
}

[data-testid="stAlert"] p {
    color: #34252A !important;
}

/* 10. Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #A47864;
    border-radius: 8px;
}

/* 11. Dividers */
hr {
    border-color: #A47864 !important;
}

/* 12. Download buttons */
.stDownloadButton > button {
    background-color: #6E2236 !important;
    color: #F5F2EC !important;
    border: 1px solid #6E2236 !important;
}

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
# HELPER FUNCTIONS
# =====================================================

def explanation(what, why, relevance):

    st.markdown(f"""
    <div style="
        background-color:{WHITE};
        border-left:5px solid {SAGE};
        padding:18px 22px;
        border-radius:10px;
        margin:12px 0 22px 0;
        line-height:1.7;
        color:{DARK_TEXT};
    ">
    <p><b style="color:{BURGUNDY}">What is it?</b><br>
    {what}</p>

    <p><b style="color:{BURGUNDY}">Why does it matter?</b><br>
    {why}</p>

    <p><b style="color:{BURGUNDY}">How does it help our research?</b><br>
    {relevance}</p>
    </div>
    """, unsafe_allow_html=True)


def section_title(number, heading):

    st.markdown(
        f"## {number}. {heading}"
    )


def count_unique_plasmids(column):

    data = df[
        ["NUCCORE_ACC", column]
    ].dropna().copy()

    data[column] = (
        data[column]
        .astype(str)
        .str.split("; ")
    )

    data = data.explode(column)

    data[column] = data[column].str.strip()

    data = data.drop_duplicates(
        ["NUCCORE_ACC", column]
    )

    counts = (
        data.groupby(column)["NUCCORE_ACC"]
        .nunique()
        .sort_values(ascending=False)
    )

    return counts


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
st.sidebar.caption(
    "Independent computational bioinformatics project"
)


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

    amr = (
        df["amr_gene_count"] > 0
    ).sum()

    replicon = (
        df["replicon_hit_count"] > 0
    ).sum()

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

    gene_counts = count_unique_plasmids("amr_genes")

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
        selected_genes.rename("Unique plasmids"),
        use_container_width=True
    )

    st.divider()

    st.subheader("Frequently annotated drug classes")

    class_counts = (
        count_unique_plasmids("drug_classes")
        .head(15)
    )

    st.bar_chart(
        class_counts,
        color=APRICOT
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
# REPLICON ANALYSIS
# =====================================================

elif page == "Replicon Analysis":

    st.title("Plasmid Replicon Classification")

    explanation(
        "A replicon is a DNA replication unit associated with the "
        "control of plasmid replication. Replicon typing identifies "
        "recognisable replication-associated sequences.",
        "Plasmid incompatibility can occur when plasmids share "
        "replication or partitioning control systems that cannot be "
        "stably maintained together under particular conditions.",
        "Replicon classifications provide an initial screening feature "
        "for examining plasmid relationships. They do not independently "
        "prove incompatibility."
    )

    st.divider()

    st.subheader("Most frequently annotated replicon types")

    replicon_counts = count_unique_plasmids("replicon_types")

    replicon_limit = st.slider(
        "Number of replicon types",
        5, 30, 15
    )

    selected_replicons = replicon_counts.head(replicon_limit)

    st.bar_chart(
        selected_replicons,
        color=BLUE
    )

    st.dataframe(
        selected_replicons.rename("Unique plasmids"),
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Inc-type replicon and AMR annotation coverage"
    )

    inc_data = df[
        ["NUCCORE_ACC", "replicon_types", "amr_gene_count"]
    ].dropna(
        subset=["replicon_types"]
    ).copy()

    inc_data["replicon_types"] = (
        inc_data["replicon_types"]
        .astype(str)
        .str.split("; ")
    )

    inc_data = inc_data.explode("replicon_types")

    inc_data["replicon_types"] = (
        inc_data["replicon_types"].str.strip()
    )

    inc_data = inc_data[
        inc_data["replicon_types"].str.startswith(
            "Inc", na=False
        )
    ]

    inc_data = inc_data.drop_duplicates(
        ["NUCCORE_ACC", "replicon_types"]
    )

    inc_summary = inc_data.groupby(
        "replicon_types"
    ).agg(
        plasmids=("NUCCORE_ACC", "nunique"),
        amr_annotated=(
            "amr_gene_count",
            lambda x: (x > 0).sum()
        )
    ).reset_index()

    inc_summary["AMR annotation (%)"] = (
        inc_summary["amr_annotated"] /
        inc_summary["plasmids"] * 100
    ).round(2)

    st.dataframe(
        inc_summary.sort_values(
            "plasmids",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Percentages describe AMR annotation coverage within the "
        "observed plasmid records for each replicon label."
    )


# =====================================================
# PLASMID MOBILITY
# =====================================================

elif page == "Plasmid Mobility":

    st.title("Predicted Plasmid Mobility")

    explanation(
        "Plasmid mobility describes the predicted ability of a plasmid "
        "to move between bacterial cells.",
        "Conjugative plasmids generally encode their own transfer "
        "machinery. Mobilizable plasmids can use transfer machinery "
        "provided by another element. Non-mobilizable plasmids lack "
        "the features required for the predicted transfer categories.",
        "Mobility classification helps us examine the potential "
        "transfer-related properties of AMR-associated plasmids."
    )

    mobility_counts = (
        df["predicted_mobility"].value_counts()
    )

    st.subheader("Distribution of predicted mobility")

    st.bar_chart(
        mobility_counts,
        color=SAGE
    )

    st.dataframe(
        mobility_counts.rename("Number of plasmids"),
        use_container_width=True
    )

    st.divider()

    st.subheader("AMR annotation by mobility class")

    mobility_amr = df.groupby(
        "predicted_mobility"
    ).agg(
        total_plasmids=("NUCCORE_ACC", "nunique"),
        amr_annotated=(
            "amr_gene_count",
            lambda x: (x > 0).sum()
        )
    ).reset_index()

    mobility_amr["AMR annotation (%)"] = (
        mobility_amr["amr_annotated"] /
        mobility_amr["total_plasmids"] * 100
    ).round(2)

    st.dataframe(
        mobility_amr,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Predicted mobility is a database annotation, not an "
        "experimental measurement of transfer."
    )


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
        placeholder="Enter an accession from the dataset"
    )

    if accession:

        result = df[
            df["NUCCORE_ACC"].astype(str).str.upper()
            == accession.strip().upper()
        ]

        if not result.empty:

            st.success("Plasmid record found!")

            st.dataframe(
                result.T.rename(
                    columns={result.index[0]: "Value"}
                ),
                use_container_width=True
            )

            st.download_button(
                "Download this plasmid record",
                result.to_csv(index=False),
                file_name=f"{accession}_record.csv",
                mime="text/csv"
            )

        else:

            st.warning(
                "No matching accession was found."
            )

    
    else:

        st.markdown("""
        <div style="
            background-color: #FFFFFF;
            color: #34252A;
            border: 1px solid #A47864;
            border-left: 6px solid #8DACBA;
            border-radius: 10px;
            padding: 18px 22px;
            margin-top: 12px;
            font-size: 15px;
        ">
            Enter a plasmid accession number to inspect its annotations.
        </div>
        """, unsafe_allow_html=True)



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
    
    st.markdown("""
<div style="background-color:#FFFFFF;
            border:1px solid #A47864;
            border-left:6px solid #6E2236;
            border-radius:12px;
            padding:20px 28px;
            color:#34252A;
            line-height:1.8;
            margin-bottom:20px;">

<ol style="margin:0; padding-left:22px; color:#34252A;">
<li>Database annotations are not equivalent to experimental confirmation of gene function or phenotype.</li>
<li>Missing annotations do not prove biological absence.</li>
<li>Co-occurring replicon markers do not prove plasmid incompatibility or the presence of separate plasmids.</li>
<li>AMR annotation coverage does not establish antibiotic susceptibility or resistance phenotype.</li>
<li>Database sampling and annotation methods can influence observed frequencies.</li>
<li>This project does not experimentally demonstrate plasmid curing, displacement or restored antibiotic susceptibility.</li>
</ol>

</div>
""", unsafe_allow_html=True)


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
