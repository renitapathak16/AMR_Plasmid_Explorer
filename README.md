# AMR Plasmid Compatibility Explorer

### A computational exploration of plasmid-mediated antimicrobial resistance, replicon classifications and plasmid mobility using PLSDB annotations.

## Project Overview

Antimicrobial resistance (AMR) is a major global health challenge. Plasmids contribute to the spread of antimicrobial resistance genes between bacteria through horizontal gene transfer.

The **AMR Plasmid Compatibility Explorer** is a computational bioinformatics project that analyses publicly available plasmid metadata and annotations from PLSDB.

The project explores the distribution of antimicrobial resistance genes, plasmid replicon classifications, predicted mobility and the co-occurrence of replicon types within plasmid records.

An interactive Streamlit dashboard allows users to explore these patterns through visualisations, summary statistics and plasmid-level searches.

## Research Objectives

1. Characterise the distribution of antimicrobial resistance genes across plasmid records.
2. Identify commonly occurring plasmid replicon classifications.
3. Examine the relationship between replicon classifications and AMR annotation coverage.
4. Explore the distribution of predicted plasmid mobility categories.
5. Investigate the co-occurrence of multiple replicon classifications within individual plasmid records.
6. Develop an interactive dashboard for exploring plasmid-associated AMR patterns.

## Dataset

**Source:** PLSDB – Plasmid Database  
**Dataset version:** PLSDB 2025 annotations used in this project.

The analysis integrates four data components:

| Dataset | Purpose |
|---|---|
| Plasmid summary | Plasmid metadata and accession information |
| AMR annotations | Antimicrobial resistance gene information |
| PlasmidFinder annotations | Replicon typing information |
| MOB typing annotations | Predicted plasmid mobility information |

The datasets are integrated using the common accession identifier `NUCCORE_ACC`.

### Dataset dimensions

- Plasmid summary: 72,360 records
- AMR annotations: 250,691 annotation records
- PlasmidFinder: 60,615 annotation records
- MOB typing: 72,360 records
- Integrated master dataset: 72,360 plasmid records

## Methodology

The project follows a computational workflow:

1. **Data acquisition:** Obtain plasmid metadata and annotation datasets from PLSDB.
2. **Data preprocessing:** Inspect, clean and organise the datasets using Python and Pandas.
3. **Data integration:** Merge the datasets using plasmid accession identifiers.
4. **AMR analysis:** Examine AMR gene distributions and antimicrobial drug-class annotations.
5. **Replicon analysis:** Identify frequently occurring replicon classifications and calculate AMR annotation coverage.
6. **Mobility analysis:** Examine the distribution of predicted conjugative, mobilizable and non-mobilizable plasmids.
7. **Co-occurrence analysis:** Identify plasmid records containing multiple replicon classifications and calculate AMR annotation coverage for observed replicon pairs.
8. **Visualisation:** Generate plots and interactive dashboard components using Matplotlib, Seaborn and Streamlit.
9. **Validation:** Cross-check selected analysis outputs against the original datasets.

## Key Findings

The analysis produced the following descriptive results:

- **72,360** plasmid records were included in the integrated master dataset.
- **29,742** plasmid records contained AMR annotations.
- **40,204** plasmid records contained replicon annotations.
- **24,635** records contained both AMR and replicon annotations.
- **94** distinct replicon classifications were identified.
- **9,551** plasmid records contained multiple replicon classifications.
- **616** distinct replicon pairs were identified.

### Most frequently observed AMR genes

| AMR gene | Plasmid records |
|---|---:|
| sul1 | 5,897 |
| qacEdelta1 | 5,442 |
| blaTEM-1 | 5,248 |
| sul2 | 4,375 |
| tet(A) | 4,136 |

### Predicted plasmid mobility

| Mobility category | Records |
|---|---:|
| Non-mobilizable | 28,627 |
| Conjugative | 22,588 |
| Mobilizable | 21,145 |

These results describe the annotations and records present in the analysed database and should not be interpreted as universal biological frequencies.

## Interactive Dashboard

The Streamlit application provides the following sections:

- **Overview:** Dataset statistics and project summary.
- **AMR Analysis:** AMR gene and antimicrobial drug-class distributions.
- **Replicon Analysis:** Replicon classifications and AMR annotation coverage.
- **Plasmid Mobility:** Distribution of predicted plasmid mobility categories.
- **Co-occurrence Explorer:** Exploration of replicon pairs and their associated AMR annotations.
- **Plasmid Search:** Accession-based plasmid record exploration.
- **Methodology & Limitations:** Explanation of the analytical workflow and scientific limitations.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- OpenPyXL
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
AMR_Plasmid_Explorer/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├