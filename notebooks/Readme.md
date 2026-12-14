# Notebook Guide

Run the notebooks from the repository using the project environment described in the top-level README. Data paths work when the Jupyter server starts in the repository root or notebooks/ directory.

## Workflow

1. 01_02_03_data_collection_integration_cleaning.ipynb — reads the source files in data/raw/, uses the saved World Bank export when present, and writes the integrated panel, cleaned panel, country mapping, and cleaning report.
2. 04_missing_values_and_imputation.ipynb — reads the cleaned panel and writes imputed_1990_2022.csv to data/processed/.
3. 05_eda_descriptive_statistics.ipynb — a self-contained cumulative EDA notebook. It re-reads the raw sources and performs its own integration and imputation before analysis. Its outputs use the eda_ prefix so they do not replace the canonical cleaned or imputed files.
4. 06_statistical_analysis.ipynb — runs Pearson and Spearman tests using country averages from the canonical cleaned panel.
5. 07_visualization.ipynb — builds plots from the raw sources and writes visualization_results.csv to data/processed/.

The EDA and visualization notebooks repeat some preparation steps so they can be run independently. They read data/raw/ and save their own results in data/processed/. Existing input data is not required to be uploaded in a local run.

In Colab, upload the listed raw files or cleaned CSV when a notebook prompts for them. The first notebook can use a checked-in World Bank export without making a network request.
