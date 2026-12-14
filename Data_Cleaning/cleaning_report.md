# Cleaning report - PM2.5 vs life expectancy (1990-2022)

## Summary

- Loaded integrated file: 6600 rows x 9 cols
- Duplicates: full-row = 0, (iso3_code, Year) = 0
- Country names differing across sources: 29 of 200 codes -> unified to one 'country' column (mapping saved).
- Aggregate / non-ISO3 rows in integrated file: 0 (the raw air-pollution file had 48 aggregate codes, the raw life-expectancy file 1956 rows without code + OWID_* codes; none leaked into the matched file)
- Panel: 200 countries x 33 years (1990-2022); balanced = True
- Mismatches vs raw sources (WB / air-csv / life-exp): 0 / 0 / 0
- Missing values per column: {'country_code': 0, 'country': 0, 'year': 0, 'life_expectancy': 0, 'pm25_wb': 0, 'pm25_air': 0}
- Hard-limit violations (PM2.5 <=0 or >500 ug/m3, life expectancy <10 or >100): 0

## Life expectancy flags

- `known_event`: 11 rows (real historical shocks - kept)
- `review`: 5 rows (statistical outliers with no known cause - kept, need a decision)

Rows flagged `review`:

| country | year | life_expectancy |
|---|---|---|
| CAF | 2009 | 14.67 |
| CAF | 2014 | 40.27 |
| CAF | 2019 | 31.53 |
| CAF | 2022 | 18.82 |
| SSD | 1998 | 19.05 |

## PM2.5 flags

- `pm25_wb_jump` (>30% year-over-year change in the World Bank series): 71 rows
- `pm25_source_conflict` (|air - wb| > 30 ug/m3): 46 rows
- Correlation between the two PM2.5 sources: 0.868; mean gap (air - wb) = 2.32 ug/m3