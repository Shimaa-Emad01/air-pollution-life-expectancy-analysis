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
| Additional indicators | World Bank API                                  | Urbanization and healthcare expenditure indicators, as required by Track 8. |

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
  - Row deletion.
  - SimpleImputer.
  - KNNImputer.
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

## 8. Repository Structure

The repository keeps original inputs, processed datasets, stage code, and notebooks in separate locations:

- data/raw/ contains the source CSV and World Bank API response.
- data/processed/ contains the cleaned integrated dataset and country-name mapping.
- Data_Cleaning/ contains the cleaning script and its report.
- notebooks/ contains the combined collection/integration/cleaning workflow, missing-values notebook, and statistical-analysis notebook.
- EDA_Descriptive_Statistics/, Statistical_Analysis/, and Visualization/ contain stage notes and reports.
- requirements.txt lists the Python packages used by the project.

The current notebook files are 01_02_03_data_collection_integration_cleaning.ipynb, 04_missing_values_and_imputation.ipynb, and 06_statistical_analysis.ipynb. The EDA and visualization notebooks are still pending.

## 9. Reproducibility

To reproduce the project:

1. Clone the repository.
2. Install the required dependencies.
3. Use the saved raw datasets or run the data collection notebook to retrieve the required data.
4. Execute the notebooks in the documented workflow order.
5. Review the generated datasets, tables, and visualizations.

Install dependencies using:

```bash
pip install -r requirements.txt
```

API responses should be saved locally so that the analysis can be reproduced without repeatedly requesting data from the API.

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
