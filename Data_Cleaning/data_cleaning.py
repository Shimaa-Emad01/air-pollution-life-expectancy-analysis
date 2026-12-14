"""
Data cleaning: PM2.5 vs life expectancy (1990-2022)
Input : integrated_matched_1990_2022.csv  (+ raw sources for cross-checking)
Data outputs: data/processed/clean_integrated_1990_2022.csv,
              data/processed/country_name_mapping.csv
Report: Data_Cleaning/cleaning_report.md

Run after the collection/integration notebook:
     python3 Data_Cleaning/data_cleaning.py
Optional input bundle:
     python3 Data_Cleaning/data_cleaning.py <input_dir> data/processed
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

project_root = Path(__file__).resolve().parent.parent
in_dir = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else project_root
out_dir = Path(sys.argv[2] if len(sys.argv) > 2 else project_root / "data" / "processed")
out_dir.mkdir(parents=True, exist_ok=True)
report_path = Path(__file__).resolve().parent / "cleaning_report.md"

integrated_candidates = [
    in_dir / "integrated_matched_1990_2022.csv",
    in_dir / "data" / "processed" / "integrated_matched_1990_2022.csv",
    project_root / "data" / "processed" / "integrated_matched_1990_2022.csv",
]
integrated_path = next((path for path in integrated_candidates if path.is_file()), None)
if integrated_path is None:
    raise FileNotFoundError(
        "Run the collection/integration notebook first, or provide an input directory "
        "containing integrated_matched_1990_2022.csv."
    )

raw_candidates = [in_dir, in_dir / "data" / "raw", project_root / "data" / "raw"]
raw_dir = next(
    (
        directory for directory in raw_candidates
        if all(
            (directory / filename).is_file()
            for filename in ("pm25_world_bank.csv", "pm25-air-pollution.csv", "life-expectancy.csv")
        )
    ),
    None,
)
if raw_dir is None:
    raise FileNotFoundError(
        "Could not find the three source CSV files beside the input dataset, in data/raw/, "
        "or in the repository's data/raw/ directory."
    )

log = []  # report lines


def note(msg):
    log.append(msg)
    print(msg)


# ----------------------------------------------------------------- load
raw = pd.read_csv(integrated_path, encoding="utf-8-sig")
wb = pd.read_csv(raw_dir / "pm25_world_bank.csv", encoding="utf-8-sig")
ac = pd.read_csv(raw_dir / "pm25-air-pollution.csv", encoding="utf-8-sig")
le = pd.read_csv(raw_dir / "life-expectancy.csv", encoding="utf-8-sig")
note(f"Loaded integrated file: {raw.shape[0]} rows x {raw.shape[1]} cols")

df = raw.copy()

# ------------------------------------------------- 1) text hygiene + types
for c in df.select_dtypes(include=["object", "string"]).columns:
    df[c] = df[c].str.strip()
df["iso3_code"] = df["iso3_code"].str.upper()
df["Year"] = df["Year"].astype(int)
for c in ["life_expectancy_years", "pm25_wb_ug_m3", "pm25_air_csv_ug_m3"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# ------------------------------------------------------- 2) duplicates
n_full = df.duplicated().sum()
n_key = df.duplicated(["iso3_code", "Year"]).sum()
note(f"Duplicates: full-row = {n_full}, (iso3_code, Year) = {n_key}")
# rule if any are found: full duplicates dropped; key duplicates averaged
if n_full:
    df = df.drop_duplicates()
if df.duplicated(["iso3_code", "Year"]).any():
    num = ["life_expectancy_years", "pm25_wb_ug_m3", "pm25_air_csv_ug_m3"]
    txt = [c for c in df.columns if c not in num + ["iso3_code", "Year"]]
    df = (df.groupby(["iso3_code", "Year"], as_index=False)
            .agg({**{c: "mean" for c in num}, **{c: "first" for c in txt}}))
    note("Key duplicates were averaged.")

# ------------------------------------------------- 3) standardization
# 3a. one canonical country name (OWID/entity name, the life-expectancy source)
name_map = (df[["iso3_code", "country_or_entity", "wb_country_name", "air_csv_country_name"]]
            .drop_duplicates().rename(columns={"country_or_entity": "country"}))
n_diff = ((name_map.country != name_map.wb_country_name) |
          (name_map.country != name_map.air_csv_country_name)).sum()
note(f"Country names differing across sources: {n_diff} of {name_map.iso3_code.nunique()} codes "
     f"-> unified to one 'country' column (mapping saved).")
name_map.to_csv(out_dir / "country_name_mapping.csv", index=False)

df = df.rename(columns={
    "iso3_code": "country_code",
    "country_or_entity": "country",
    "Year": "year",
    "life_expectancy_years": "life_expectancy",
    "pm25_wb_ug_m3": "pm25_wb",
    "pm25_air_csv_ug_m3": "pm25_air",
})
df = df[["country_code", "country", "year", "life_expectancy", "pm25_wb", "pm25_air"]]

# 3b. every code must be an ISO3 *country* (no aggregates / regions)
agg_codes = set(ac["Country Code"]) - set(wb["Code"])  # regions exist only in air csv
bad = (~df.country_code.str.fullmatch(r"[A-Z]{3}")) | df.country_code.isin(agg_codes)
note(f"Aggregate / non-ISO3 rows in integrated file: {int(bad.sum())} "
     f"(the raw air-pollution file had {len(agg_codes)} aggregate codes, the raw life-expectancy file "
     f"{le.Code.isna().sum()} rows without code + OWID_* codes; none leaked into the matched file)")
df = df[~bad]

# 3c. panel completeness
cnt = df.groupby("country_code").size()
note(f"Panel: {df.country_code.nunique()} countries x {df.year.nunique()} years "
     f"({df.year.min()}-{df.year.max()}); balanced = {cnt.nunique() == 1}")

# 3d. cross-check against raw sources (values untouched?)
chk = df.merge(wb.rename(columns={"Code": "country_code", "Year": "year", "PM25": "w"})[["country_code", "year", "w"]],
               on=["country_code", "year"], how="left")
chk = chk.merge(ac.rename(columns={"Country Code": "country_code", "Year": "year",
                                   "PM2.5 air pollution µg/m³": "a"})[["country_code", "year", "a"]],
                on=["country_code", "year"], how="left")
chk = chk.merge(le.rename(columns={"Code": "country_code", "Year": "year",
                                   "Period life expectancy at birth - Sex: total - Age: 0": "l"})[["country_code", "year", "l"]],
                on=["country_code", "year"], how="left")
mism = {k: int((~np.isclose(chk[c], chk[k2])).sum())
        for k, c, k2 in [("wb", "pm25_wb", "w"), ("air", "pm25_air", "a"), ("le", "life_expectancy", "l")]}
note(f"Mismatches vs raw sources (WB / air-csv / life-exp): {mism['wb']} / {mism['air']} / {mism['le']}")

# ------------------------------------------------ 4) missing values
miss = df.isna().sum()
note(f"Missing values per column: {miss.to_dict()}")

# ---------------------------------------- 5) implausible-value checks
df = df.sort_values(["country_code", "year"]).reset_index(drop=True)

# 5a. hard physical limits -> would be set to NaN (none expected)
hard = (
    (df.pm25_wb <= 0) | (df.pm25_wb > 500) |
    (df.pm25_air <= 0) | (df.pm25_air > 500) |
    (df.life_expectancy < 10) | (df.life_expectancy > 100)
)
note(f"Hard-limit violations (PM2.5 <=0 or >500 ug/m3, life expectancy <10 or >100): {int(hard.sum())}")
df.loc[(df.pm25_wb <= 0) | (df.pm25_wb > 500), "pm25_wb"] = np.nan
df.loc[(df.pm25_air <= 0) | (df.pm25_air > 500), "pm25_air"] = np.nan
df.loc[(df.life_expectancy < 10) | (df.life_expectancy > 100), "life_expectancy"] = np.nan

# 5b. life expectancy: deviation from the country's 5-yr centred rolling median
med = df.groupby("country_code").life_expectancy.transform(
    lambda s: s.rolling(5, center=True, min_periods=3).median())
dev = df.life_expectancy - med
# mortality shocks only push life expectancy DOWN; an upward deviation is just the
# neighbouring shock year contaminating the rolling median, so only drops are flagged
df["le_outlier"] = dev < -10

# Documented historical shocks (real events, keep & label)
known = {
    ("RWA", 1994): "Rwandan genocide",
    ("HTI", 2010): "Haiti earthquake",
    ("BIH", 1992): "Bosnian war", ("BIH", 1993): "Bosnian war", ("BIH", 1994): "Bosnian war",
    ("BDI", 1993): "Burundi civil war", ("BDI", 1994): "Burundi civil war",
    ("SOM", 1991): "Somalia civil war / famine", ("SOM", 1992): "Somalia civil war / famine",
    ("SOM", 2011): "Somalia famine",
    ("ERI", 1999): "Eritrea-Ethiopia war",
}
df["le_note"] = [known.get((c, y), "") for c, y in zip(df.country_code, df.year)]
# any hand-labelled event year is flagged even if rolling median did not trigger
df["le_flag"] = np.where(df.le_note != "", "known_event",
                         np.where(df.le_outlier, "review", ""))
df = df.drop(columns=["le_outlier"])

# 5c. PM2.5: year-over-year jump > 30% and gap between the two sources
pct = df.groupby("country_code").pm25_wb.pct_change()
df["pm25_wb_jump"] = pct.abs() > 0.30
df["pm25_gap"] = df.pm25_air - df.pm25_wb
df["pm25_source_conflict"] = df.pm25_gap.abs() > 30  # ug/m3

# ------------------------------------------------ 6) save
df = df.round({"life_expectancy": 4, "pm25_wb": 4, "pm25_air": 4, "pm25_gap": 4})
df.to_csv(out_dir / "clean_integrated_1990_2022.csv", index=False)

# ------------------------------------------------ 7) report
rev = df[df.le_flag == "review"]
rep = []
rep.append("# Cleaning report - PM2.5 vs life expectancy (1990-2022)\n")
rep.append("## Summary\n")
rep += [f"- {l}" for l in log]
rep.append("\n## Life expectancy flags\n")
rep.append(f"- `known_event`: {int((df.le_flag == 'known_event').sum())} rows (real historical shocks - kept)")
rep.append(f"- `review`: {len(rev)} rows (statistical outliers with no known cause - kept, need a decision)")
rep.append("\nRows flagged `review`:\n")
rep.append("| country | year | life_expectancy |\n|---|---|---|")
for _, r in rev.iterrows():
    rep.append(f"| {r.country_code} | {r.year} | {r.life_expectancy:.2f} |")
rep.append("\n## PM2.5 flags\n")
rep.append(f"- `pm25_wb_jump` (>30% year-over-year change in the World Bank series): {int(df.pm25_wb_jump.sum())} rows")
rep.append(f"- `pm25_source_conflict` (|air - wb| > 30 ug/m3): {int(df.pm25_source_conflict.sum())} rows")
rep.append(f"- Correlation between the two PM2.5 sources: {df[['pm25_wb','pm25_air']].corr().iloc[0,1]:.3f}; "
           f"mean gap (air - wb) = {df.pm25_gap.mean():.2f} ug/m3")
report_path.write_text("\n".join(rep), encoding="utf-8")
print("Saved data outputs to", out_dir)
print("Saved cleaning report to", report_path)
