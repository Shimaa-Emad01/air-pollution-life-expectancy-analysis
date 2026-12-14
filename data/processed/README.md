# Processed data and notebook outputs

Checked-in outputs:

- clean_integrated_1990_2022.csv — cleaned panel used by the statistical-analysis notebook.
- country_name_mapping.csv — country-name differences retained from the cleaning workflow.

Generated when the corresponding notebook runs:

- integrated_matched_1990_2022.csv — intermediate country-year match from the collection/integration notebook.
- imputed_1990_2022.csv — output of the missing-values notebook.
- eda_integrated_1990_2022.csv and eda_imputed_1990_2022.csv — separate intermediate outputs from the cumulative EDA notebook.
- visualization_results.csv — matched dataset used by the visualization notebook.

Raw source files remain in data/raw/. EDA-specific outputs use separate names so they do not overwrite the canonical cleaned or imputed datasets.
