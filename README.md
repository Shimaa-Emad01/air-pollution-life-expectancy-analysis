# Are We Living Longer or Shorter Due to Air Pollution?

## CS414 – Introduction to Data Science

### Semester Project | Track 8: Public Health & Environment

## 1. Project Overview

Air pollution is one of the major environmental challenges affecting public health worldwide. This project investigates the relationship between air pollution levels and life expectancy across different countries over time.

Using real-world data from multiple sources, we aim to explore whether countries with higher exposure to fine particulate matter (PM2.5) tend to have different life expectancy outcomes.

The project follows a complete Data Science workflow, starting with data collection and integration, followed by cleaning, missing value analysis, exploratory data analysis, statistical analysis, and visualization.

## 2. Research Question

**Main Question:**

Are We Living Longer or Shorter Due to Air Pollution?

**Analytical Question:**

How is air pollution (PM2.5) associated with life expectancy across countries over time?

> Note: This project explores statistical associations using observational data. It does not claim to establish a direct causal relationship between air pollution and life expectancy.

## 3. Project Objectives

- Explore global air pollution and life expectancy trends.
- Integrate datasets from different sources.
- Identify and handle data quality issues.
- Analyze missing values and compare imputation methods.
- Explore relationships between PM2.5 and life expectancy.
- Apply statistical techniques to interpret the findings.
- Communicate results through clear visualizations.

## 4. Data Sources

The project uses publicly available data from multiple sources.

| Dataset               | Source                                          | Description                                                                 |
| --------------------- | ----------------------------------------------- | --------------------------------------------------------------------------- |
| Life Expectancy       | CSV dataset from the selected GitHub repository | Life expectancy at birth across countries and years.                        |
| PM2.5 Air Pollution   | World Bank API                                  | Annual mean exposure to PM2.5, measured in µg/m³.                           |
| Additional indicators | World Bank API                                  | Planned Track 8 variables. They are not included in the current integrated dataset or notebooks yet. |

**World Bank Indicators:**

- PM2.5: `EN.ATM.PM25.MC.M3`
- Urban Population (% of total): `SP.URB.TOTL.IN.ZS`
- Current Health Expenditure (% of GDP): `SH.XPD.CHEX.GD.ZS`

Source links and dataset licenses will be documented and acknowledged in the final project.

## 5. Project Workflow

The project will be developed through the following stages, in order:

### Stage 1: Data Collection

- Identify reliable data sources.
- Retrieve datasets from CSV files and REST APIs.
- Preserve original raw data.
- Document data sources and collection methods.

### Stage 2: Data Integration

- Combine Life Expectancy and PM2.5 datasets.
- Use Country Code and Year as matching keys.
- Check matching records and identify unmatched observations.

### Stage 3: Data Cleaning

- Inspect data types and column names.
- Handle duplicate records.
- Standardize country names and country codes.
- Investigate invalid or unusual values.
- Document all cleaning decisions.

### Stage 4: Missing Values Analysis & Imputation

- Identify missing values and their patterns.
- Visualize missingness.
- Compare different approaches:
  - Global median.
  - Country median.
  - Country-wise linear interpolation.
- Evaluate how imputation affects data distributions and analysis results.

### Stage 5: Exploratory Data Analysis (EDA)

- Calculate descriptive statistics.
- Explore distributions of PM2.5 and life expectancy.
- Examine trends across countries and years.
- Identify initial patterns and relationships.

### Stage 6: Statistical Analysis

- Apply Pearson and/or Spearman correlation.
- Perform an appropriate statistical test.
- Interpret the results in the context of the research question.
- Discuss limitations and avoid unsupported causal conclusions.

### Stage 7: Data Visualization

- Create visualizations that communicate the main findings.
- Include appropriate titles, labels, and measurement units.
- Use plots to explain trends, distributions, and relationships.

### Stage 8: Ethics & Final Reporting

- Discuss privacy and consent considerations.
- Identify possible bias and data representation limitations.
- Explain how cleaning and imputation decisions may affect results.
- Document data sources, licenses, and AI-assisted work.
- Prepare the final report and presentation.

## 6. Team Collaboration & Task Selection

All team members will review the project workflow and select the stages they are interested in contributing to.

Tasks will be discussed and agreed upon collaboratively rather than being permanently assigned in advance.

The project stages must be completed in the defined order because later stages depend on the outputs of earlier ones.

Each contribution should include:

- A clear deliverable.
- Documented code and methodology.
- An explanation of decisions made.
- Verification of the results.
- An understanding of the work to support the final discussion.

## 7. Tools & Technologies

- Python 3
- Google Colab / Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Requests
- World Bank REST API
- Git & GitHub

## 8. Repository Structure and Notebook Guide

- data/raw/ holds the original life-expectancy data and both PM2.5 source files.
- data/processed/ holds matched, cleaned, imputed, and notebook-specific result files.
- Data_Cleaning/ holds the cleaning script and its report.
- notebooks/ holds the runnable notebooks.
- EDA_Descriptive_Statistics/, Statistical_Analysis/, and Visualization/ hold the stage notes and reports.

| Notebook | Purpose | Inputs and outputs |
|---|---|---|
| 01_02_03_data_collection_integration_cleaning.ipynb | Collect, integrate, and clean the sources. It uses the saved World Bank CSV when available and calls the API only if that file is missing. | Reads data/raw/; writes the integrated and cleaned CSVs plus the country mapping to data/processed/, and the cleaning report to Data_Cleaning/. |
| 04_missing_values_and_imputation.ipynb | Check missing values, compare imputation approaches, and save the imputed panel. | Reads clean_integrated_1990_2022.csv; writes imputed_1990_2022.csv in data/processed/. |
| 05_eda_descriptive_statistics.ipynb | A cumulative EDA notebook that independently repeats integration and imputation before describing distributions, outliers, correlations, and time trends. | Reads data/raw/; writes eda_integrated_1990_2022.csv and eda_imputed_1990_2022.csv. These separate outputs leave the canonical cleaned panel intact. |
| 06_statistical_analysis.ipynb | Test country-average PM2.5/life-expectancy correlations with Pearson and Spearman. | Reads the canonical cleaned panel from data/processed/. Results and interpretation are in the notebook and Statistical_Analysis/Readme.md. |
| 07_visualization.ipynb | Create distribution, relationship, time-series, and Egypt plots. | Reads data/raw/ and writes visualization_results.csv to data/processed/. Plots display in the notebook. |

The project contains two PM2.5 series. The statistical analysis uses the World Bank series as its primary measure and reports the other series as a source sensitivity check. See the cleaning report for their differences.

## 9. Run Locally

Run the setup commands from the repository root. The virtual environment keeps project packages separate from your system Python.

### Windows (PowerShell)

    py -3 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\jupyter-lab.exe

If the Python launcher py is unavailable, use python -m venv .venv instead. To rerun the standalone cleaning script after the collection/integration notebook:

    .\.venv\Scripts\python.exe Data_Cleaning\data_cleaning.py

### NixOS

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    export LD_LIBRARY_PATH="$(dirname "$(gcc -print-file-name=libstdc++.so.6)")${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    .venv/bin/jupyter lab

The NixOS command exposes GCC's C++ runtime library, which Jupyter needs in this environment. Windows does not need this step.

Open notebooks from the project in the order shown above and run all cells. The notebooks locate repository data folders when opened from the repository root or notebooks/ directory. In Colab, they prompt for the source files or cleaned CSV when those inputs are not already available.

The combined collection/integration/cleaning notebook uses the checked-in World Bank CSV, so the current dataset can be reproduced without an API request. If that CSV is removed, the notebook retrieves the indicator from the World Bank API and saves a local copy.

## 10. Ethical Considerations

The project will address:

- Data privacy and consent considerations.
- Bias caused by unequal data availability across countries and years.
- The impact of excluding records during cleaning.
- The potential impact of different imputation methods.
- Responsible interpretation of statistical findings.

All sources will be acknowledged, and all AI-assisted code will be documented according to the course guidelines.

## 11. Expected Outcomes

By the end of this project, we aim to produce:

- An integrated and documented dataset.
- A complete data cleaning and missing value analysis pipeline.
- Exploratory and statistical analysis results.
- Meaningful visualizations.
- An evidence-based discussion of the relationship between PM2.5 air pollution and life expectancy.
- A reproducible Jupyter/Colab project.
- A final academic report and presentation.

---

**Course:** CS414 – Introduction to Data Science
**Track:** 8 – Public Health & Environment
**Project Type:** Team Semester Project
