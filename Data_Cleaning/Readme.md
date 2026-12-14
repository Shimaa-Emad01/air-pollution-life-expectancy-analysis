# Data Cleaning

The cleaning implementation is in data_cleaning.py, and its report is cleaning_report.md. The combined collection/integration/cleaning notebook is in notebooks/01_02_03_data_collection_integration_cleaning.ipynb.

Run the collection/integration notebook first, then run the standalone cleaner from the repository root:

    .venv/bin/python Data_Cleaning/data_cleaning.py

It reads integrated_matched_1990_2022.csv from data/processed/ and the original source CSV files from data/raw/. It writes clean_integrated_1990_2022.csv and country_name_mapping.csv to data/processed/, and updates this folder's cleaning_report.md.

To use a separate input bundle, provide a directory containing the integrated CSV and all three source CSVs:

    .venv/bin/python Data_Cleaning/data_cleaning.py /path/to/input_bundle data/processed
