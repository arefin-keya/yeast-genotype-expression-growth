# Integrative Analysis of Genetic Variation, Gene Expression, and Growth Phenotypes in Yeast

**Arefin Rahman Keya** | UCSF BMI 206 — Statistical Methods for Bioinformatics

## Project Overview

Understanding how genetic variation translates into phenotypic diversity is a central question in computational biology. This project integrates population-scale genomic, transcriptomic, and phenotypic datasets from *Saccharomyces cerevisiae* to investigate the relationships between genetic variation, baseline gene expression, and growth under environmental stress.

Building on previously identified genome-wide association study (GWAS) signals, this study examines whether baseline gene expression provides additional information about growth phenotypes beyond genetic variation alone, while accounting for population structure and genetic relatedness.

## Research Questions

- How are genetic variants associated with baseline gene expression and stress-dependent growth?
- Does baseline RNA abundance remain associated with growth after conditioning on genetic variation?
- Does incorporating baseline RNA improve out-of-sample growth prediction beyond genotype-based models?
- Does the incremental contribution of RNA persist after accounting for quantitative copy-number variation?

## Analytical Framework

**Genetic variation → Baseline gene expression → Growth phenotype**

The analysis investigates three GWAS-supported marker–RNA–phenotype relationships:

| Stress condition | Genetic marker | RNA feature | Matched isolates |
|---|---|---|---:|
| Copper | rsYHR055C | YHR054C | 913 |
| Arsenite | rsYPR201W | ARR3 | 887 |
| Salt | rsYDR038C | ENA5 | 663 |

The framework represents the biological relationships investigated rather than an established causal pathway.

## Key Findings

### Primary Analysis: Genotype–Expression–Phenotype Associations

Genetic marker classes were associated with differences in both baseline RNA abundance and stress-dependent growth across the three investigated conditions.

Kinship-adjusted linear mixed-model analysis (FaST-LMM) showed that RNA–growth associations weakened after conditioning on genetic marker class but remained statistically significant across all three systems after multiple-testing correction (adjusted P ≤ 0.0032).

These findings suggest that baseline transcriptional variation captures phenotypically relevant information beyond genetic classification, although part of the observed RNA–growth relationship is shared with genetic variation.

### Analytical Extension: Incremental Predictive Value of RNA

To extend the association analysis beyond statistical significance, five-fold cross-validated ordinary least squares (OLS) models were used to evaluate whether baseline RNA abundance improves out-of-sample growth prediction beyond genetic marker class and genetic background.

| Stress condition | Improvement in cross-validated R² |
|---|---:|
| Copper | +0.94 percentage points |
| Arsenite | +0.74 percentage points |
| Salt | +2.61 percentage points |

The predictive gains were modest and context-dependent, with the largest improvement observed under salt stress.

### Sensitivity Analysis: Quantitative Copy-Number Adjustment

For copper tolerance, the incremental predictive improvement from RNA decreased from 0.94 to 0.08 percentage points after accounting for log₂-transformed estimated copy number.

This attenuation suggests substantial overlap between the predictive information captured by baseline RNA and quantitative genetic variation, highlighting the importance of how genetic variation is represented in integrative models.

### Integrated Genotype–Expression–Phenotype Analysis

![Integrated genotype, baseline RNA, and growth analysis](outputs/genotype_rna_growth/combined_figure.png)

**Figure 1.** Integrated analysis of genetic variation, baseline RNA abundance, and growth under copper, arsenite, and salt stress. Panels A and B show growth and RNA abundance across genetic marker classes; panel C shows kinship-adjusted FaST-LMM RNA–growth associations before and after conditioning on genetic marker class; panel D shows incremental predictive performance from incorporating RNA into five-fold cross-validated OLS models.

[Full Research Report](BMI_206_Keya_report.docx) | [Summary Results — Table 1](outputs/genotype_rna_growth/table1.csv) | [Analysis Notebook](yeast_genotype_expression_growth.ipynb)

## Computational Methodology

The analytical workflow encompasses:

- **Data integration:** Harmonization of genomic, transcriptomic, and growth phenotype measurements across yeast isolates.
- **GWAS-based candidate selection:** Identification of significant marker–trait associations using empirical permutation-based significance thresholds.
- **Population structure and relatedness:** Genome-wide SNP-based principal component analysis and genetic kinship estimation.
- **Association analysis:** FaST-LMM modeling of genotype–growth, genotype–RNA, and conditional RNA–growth relationships.
- **Predictive modeling:** Five-fold cross-validation comparing genotype-based and genotype-plus-RNA OLS models.
- **Sensitivity analysis:** Evaluation of quantitative copy-number adjustment and alternative predictive modeling approaches.
- **Biological interpretation:** Assessment of the complementary information provided by genomic and transcriptomic measurements.

**Computational tools:** Python, pandas, NumPy, SciPy, statsmodels, FaST-LMM, PySnpTools, Matplotlib, and Jupyter Notebook.

## Data Sources

The analysis integrates previously published population-scale yeast genomic, transcriptomic, and phenotypic resources.

| Dataset | Description | Source |
|---|---|---|
| Genomic variation | Genome-wide SNPs and estimated copy numbers from 1,011 yeast isolates | [Peter et al., 2018](https://doi.org/10.1038/s41586-018-0030-5) |
| Growth phenotypes | Relative growth across 35 environmental conditions | [Yeast Genome Collection](http://1002genomes.u-strasbg.fr/files/) |
| Baseline transcriptomics | RNA abundance measurements; the included subset contains 969 isolates and 17 ORFs | [Caudal et al., 2024](https://doi.org/10.1038/s41588-024-01769-9) |
| GWAS results | Marker–trait associations and empirical permutation thresholds | Previously generated GWAS analyses |

### Included Data

The repository includes the input files required to reproduce the reported analysis.

| Directory | Contents |
|---|---|
| `data/genotypes/` | Genome-wide PLINK genotype matrix and estimated copy numbers |
| `data/growth/` | Normalized growth measurements across 35 conditions |
| `data/rna/` | Candidate-gene RNA abundance, annotation information, and search terms |
| `data/gwas/` | GWAS association extracts and permutation minima |

The bundled RNA dataset contains 16,473 rows, preserving matches across three annotation fields, including supplied counts, TPM, and annotation status.

No additional data downloads or preprocessing are required for the standard analysis after installing the Python dependencies. Compressed input files should remain in their original format.

## Repository Structure

```text
.
├── README.md
├── yeast_genotype_expression_growth.ipynb
├── BMI_206_Keya_report.docx
├── requirements.txt
├── requirements-full.txt
├── prepare_rna.py
├── prepare_gwas.py
├── data/
│   ├── genotypes/
│   ├── growth/
│   ├── rna/
│   └── gwas/
└── outputs/
    └── genotype_rna_growth/
        ├── combined_figure.png
        └── table1.csv
```

## Reproducing the Analysis

The original analysis was performed using Python 3.11.9 on macOS.

### Environment Setup

Clone the repository and navigate to the project directory. For macOS or Linux with Python 3.11 installed:

```bash
python3.11 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install jupyterlab
python -m pip check
```

Register the Jupyter kernel:

```bash
python -m ipykernel install --user --name yeast-growth --display-name "Python (Yeast FaST-LMM)"
```

For Windows, use the following commands to create and activate the virtual environment:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

For the complete original Python package snapshot, substitute `requirements-full.txt` for `requirements.txt`. Package availability and native build requirements may vary across platforms.

### Running the Notebook

```bash
python -m jupyterlab yeast_genotype_expression_growth.ipynb
```

Select the **Python (Yeast FaST-LMM)** kernel, restart the kernel, and run all cells.

If the original environment is already installed, select the existing kernel and skip the environment setup.

### Expected Results

A successful run should reproduce:

- 63 selected marker–trait pairs
- 56 distinct genetic markers
- 23 associated traits
- 913 matched isolates for copper
- 887 matched isolates for arsenite
- 663 matched isolates for salt

Figures, summary statistics, and supplementary analysis results are generated in:

```text
outputs/genotype_rna_growth/
```

Cross-validation fold assignments use random seed 42.

## Optional Data Preparation

The bundled datasets are sufficient for reproducing the reported analysis. The following scripts are provided for regenerating the input extracts or extending the analysis to additional genetic markers and RNA features.

### RNA Dataset

Download the [complete transcriptomic dataset](http://1002genomes.u-strasbg.fr/files/RNAseq/final_data_annotated_merged_04052022.tab.zip), extract the archive, and run:

```bash
python prepare_rna.py /path/to/final_data_annotated_merged_04052022.tab
```

### GWAS Dataset

The bundled GWAS extract retains associations with P ≤ 0.0001 and the lowest P-value per condition, preserving associations required for the empirical significance thresholds.

To regenerate the extract from the original GWAS scans:

```bash
python prepare_gwas.py /path/to/scans
```

The notebook preferentially uses all 35 original GWAS result files when available in `data/gwas/`.

These preparation scripts overwrite the bundled extracts and are not required for a standard analysis.

## Limitations and Future Directions

- **Causal interpretation:** Conditional associations and incremental predictive performance do not establish causal mediation between genetic variation, RNA abundance, and growth.
- **Baseline versus induced expression:** Baseline RNA measurements may not fully capture transcriptional responses induced by environmental stress.
- **Genetic representation:** Discrete genetic marker classes may obscure quantitative copy-number variation and other locus-specific genetic effects.
- **Predictive generalizability:** Genetically related isolates may occur across cross-validation folds. Relatedness-aware validation would provide a more stringent assessment of generalizability.
- **Modeling framework:** The primary analysis uses FaST-LMM for association testing and OLS for prediction. Supplementary analyses compare both prediction approaches using identical folds.
- **Candidate selection:** The analysis focuses on selected GWAS-supported systems rather than an exhaustive transcriptome-wide investigation.

Future work could incorporate stress-specific transcriptional measurements, relatedness-aware cross-validation, multigene expression models, and broader genotype–transcriptome–phenotype integration.

## References

1. Peter et al. (2018). Genome evolution across 1,011 *Saccharomyces cerevisiae* isolates. *Nature*. [https://doi.org/10.1038/s41586-018-0030-5](https://doi.org/10.1038/s41586-018-0030-5)
2. Caudal et al. (2024). *Nature Genetics*. [https://doi.org/10.1038/s41588-024-01769-9](https://doi.org/10.1038/s41588-024-01769-9)

## Acknowledgments

This work was completed as an individual research project for BMI 206: Statistical Methods for Bioinformatics at the University of California, San Francisco.
