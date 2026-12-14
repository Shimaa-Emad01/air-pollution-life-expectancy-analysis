# Data Cleaning

The cleaning implementation is in data_cleaning.py, and its generated report is cleaning_report.md.

Run the script from the repository root with an input directory containing integrated_matched_1990_2022.csv plus the original source files:

    python3 Data_Cleaning/data_cleaning.py /path/to/input_bundle data/processed

The cleaned integrated dataset and country-name mapping are written to data/processed/. The report is written beside the script. The combined workflow notebook is in notebooks/01_02_03_data_collection_integration_cleaning.ipynb.
