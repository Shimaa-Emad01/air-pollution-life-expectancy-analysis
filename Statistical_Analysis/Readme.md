# Step 5 — Statistical Analysis

The reproducible analysis is in [06_statistical_analysis.ipynb](../notebooks/06_statistical_analysis.ipynb). It uses the cleaned integrated file produced by the preceding stages and contains no cleaning, imputation, or visualization work.

## Findings

The cleaned panel at data/processed/clean_integrated_1990_2022.csv contains 6,600 matched country-year records: 200 countries across 1990–2022. For inference, each country contributes one pair of 33-year averages. This avoids treating repeated annual observations from the same country as independent.

| PM2.5 series | Pearson r | 95% CI for r | Pearson p-value | Spearman rho | Spearman p-value |
|---|---:|---:|---:|---:|---:|
| World Bank (primary) | -0.284 | [-0.407, -0.151] | 4.66 × 10⁻⁵ | -0.356 | 2.35 × 10⁻⁷ |
| Air CSV (source sensitivity) | -0.413 | [-0.522, -0.291] | 1.21 × 10⁻⁹ | -0.469 | 2.62 × 10⁻¹² |

For the World Bank series, both tests show a statistically significant inverse association between country-average PM2.5 and country-average life expectancy at the 0.05 level. The coefficients indicate a moderate association; they do not measure a causal effect.

The project README names World Bank indicator EN.ATM.PM25.MC.M3, so that series is primary. The other PM2.5 series is included as a sensitivity analysis because the cleaning report records source disagreement. The estimated association is stronger with that series, so the source choice affects the magnitude.

Removing the five life-expectancy rows marked for review leaves the estimates nearly unchanged: World Bank Pearson r = -0.284 and Spearman rho = -0.356; Air CSV Pearson r = -0.414 and Spearman rho = -0.469.

## Interpretation and limits

These are correlations between country-level averages over 1990–2022. They do not estimate within-country annual changes or establish that pollution caused life-expectancy differences. Country income, healthcare, conflict, age structure, and other factors may affect both measures. The tests also treat countries as independent, although neighboring countries can share conditions.

Correlations over all 6,600 country-year rows are included in the notebook for description only; their ordinary p-values are not used because annual observations repeat within each country. The cleaned file has no missing analysis values, so this stage does not impute data.

The World Bank describes EN.ATM.PM25.MC.M3 as population-weighted mean annual exposure to PM2.5 in micrograms per cubic meter: [indicator metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3).

## Run

Open the notebook locally from the project or in Google Colab. The notebook searches data/processed/clean_integrated_1990_2022.csv and prompts for that CSV in Colab if it is not available. The notebook uses Python's standard library and SciPy.
