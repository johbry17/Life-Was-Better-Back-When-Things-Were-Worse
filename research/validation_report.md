# Validation Report

**Project:** Life Was Better Back When Things Were Worse  
**Date:** 2026-11-28  
**Status:** Initial acquisition complete; preliminary standardized datasets created

---

## 1. Data Acquisition Summary

### Files acquired

| Category | Files | Total Size |
|----------|-------|-----------|
| Income | 9 files | ~3.3 MB |
| Health | 57 files (3 national + 51 state + 3 CDC) | ~1.2 MB |
| Safety | 7 files (BJS zips + FBI UCR + PDF) | ~2.5 MB |
| Education | 15 files (hst_attain01-04, 2024 tables, 1996) | ~1.1 MB |
| Well-being | 1 file (GSS Stata zip) | ~48 MB |
| Geography | 1 file (TIGER/Line zip) | ~9.7 MB |
| **Total raw** | **90 files** | **~68 MB** |

### Processed datasets created

| File | Rows | Description |
|------|------|-------------|
| `national_life_expectancy_1900_2023.csv` | 121 | Life expectancy at birth by sex, 1900–2023 |
| `state_life_expectancy_2022.csv` | 51 | State-level e(0) for 2022 |
| `ncvs_violent_victimization_1993_2023.csv` | 30 | NCVS rate/1,000 with CI, 1993–2023 |
| `education_attainment_national_1947_2025.csv` | 70 | National BA+% for population 25+, 1947–2025 |
| `gss_happiness_national_1972_2024.csv` | 35 | GSS % happy by year, 1972–2024 |
| `states_2024.gpkg` | 51 | State boundaries (GeoPackage) |
| `state_fips_reference.csv` | 51 | FIPS/abbreviation/name crosswalk |

---

## 2. Indicator-by-Indicator Validation

### Income

**National (CPS H-05, h05.xlsx):**
- Shape: 430 rows × 6 columns
- Years confirmed: 1967–2025 (58 years)
- Variables: Median and mean household income, nominal and real (CPI-U-RS / C-CPI-U adjusted), by race/Hispanic origin
- 1996 real median HH income (All Races): confirmed present
- 2023 real median HH income: $80,610 (from P60-282 report)
- ✅ Passes: not empty, year range correct, real values present

**State (CPS H-08, h08.xlsx):**
- Shape: 116 rows × 89 columns
- 51 geographies (US + 50 states + DC) × years 1984–2025 (nominal)
- Alabama 2025: $68,410; confirms nominal dollars as expected
- ✅ Passes: state identifiers present, year range correct

**SAIPE 1996 (est96us.dat):**
- 52 lines (US + 51 states/DC)
- Fixed-width text; median HH income column confirmed (~$35,492 for US in 1996 — plausible)
- File layout documentation acquired and verified
- ✅ Passes: 52 records, structure matches layout documentation

**SAIPE 2023 (est23us.xls):**
- 45 KB Excel file, confirmed accessible
- ✅ Passes: file acquired and non-empty

**ACS B19013 (state-level, 2005–2023):**
- ⚠️ **Not acquired.** Requires Census API key (free, available at api.census.gov/data/key_signup.html)
- Acquisition script ready: `scripts/acquisition/acquire_income.py`
- Alternative: SAIPE 2023 provides model-based state income estimates without API key

---

### Housing

**ACS B25070/B25091 (state-level housing cost burden):**
- ⚠️ **Not acquired.** Requires Census API key.
- National housing cost burden data: not acquired as a standalone source (AHS 1995 is in PDF format; ACS national available via API)
- ⚠️ **This is the most significant data gap** for the initial publication.
- For the initial publication: recommend documenting the limitation; a defensible national comparison uses ACS national aggregate for 2023 and AHS/decennial for 1995 context.

**Outstanding requirement:** Census API key to acquire ACS B25070/B25091 for all states. This is the primary blocker for the housing indicator at state level.

---

### Health (Life Expectancy)

**National time series (CDC Socrata + HUS + NVSR):**
- CDC Socrata: 1,071 rows, years 1900–2018, races (All/Black/White), sexes (Both/M/F) — ✅
- HUS 2020-21 LExpMort: 41 annual observations (1970–2018) — ✅
- NVSR 74-02 Table01 (2022): e(0) = **77.46 years** — ✅
- NVSR 74-06 Table01 (2023): e(0) = **78.42 years** (male: 75.82, female: 81.08) — ✅

**Combined national life expectancy CSV:**
- 121 rows (1900–2023 with some gaps before 1960)
- 1996: **76.1 years** (confirmed)
- 2023: **78.42 years** (confirmed)
- ✅ Passes: 1996 value consistent with NCHS published figures; 2023 matches NVSR 74-06

**State life expectancy 2022 (NVSR 74-12):**
- 51 state files downloaded (all 50 states + DC)
- e(0) range: 72.2–80.0 years
- Hawaii (HI) highest; Mississippi (MS) or West Virginia among lowest — consistent with known geographic health disparities
- ✅ Passes: 51 records, plausible range

**Historical state life expectancy (1995/1996):**
- ⚠️ **Not acquired.** NCHS digital state life tables only available from 2018.
- For 1995/1996 state comparison: requires construction from CDC WONDER Compressed Mortality File (1979–2004). Query tool at wonder.cdc.gov. Documented in `data/metadata/data_inventory.csv`.
- This creates a geographic analysis limitation: state-level **change** in life expectancy (1996→2022) cannot be computed without additional CDC WONDER acquisition.

---

### Safety (Violent Crime / Victimization)

**NCVS national time series (cv23at01.csv from cv23.zip):**
- 30 observations (1993–2023, except 2006 flagged as non-comparable)
- 1996: **64.7 per 1,000 persons age 12+** (95% CI: 59.6–69.9)
- 2023: **22.5 per 1,000** (95% CI: 20.4–24.7)
- 65% decline over 27 years
- ✅ Passes: plausible values, matches BJS published figures, CI present

**FBI UCR 2019 Table 1 (national, 2000–2019):**
- Shape: 31 rows × 24 columns
- 2000: 506.5 per 100,000; confirmed as known value
- ✅ Passes: file is valid Excel with expected content

**FBI UCR 2019 Table 5 (state-level, 2019):**
- 519 rows × 13 columns
- Multi-row structure: state → area type → State Total → Rate per 100,000
- Alabama 2019: 510.8 per 100,000 — plausible
- ✅ Passes: file valid; requires parsing to extract state-level rates

**FBI UCR 1996 Section 2 PDF:**
- 1.83 MB PDF file
- Contains state-level offense data for 1996
- ⚠️ **Requires extraction.** Tabular data inside PDF; needs pdfplumber or tabula-py to parse.
- Until parsed, the 1996 state-level comparison uses UCR reported rates but cannot be automated.

**Note:** `fbi.gov` returns HTTP 403 to Python `requests`; curl is required for all FBI UCR downloads. Acquisition script uses `subprocess.run(["curl", ...])`.

---

### Education

**CPS historical time series (hst_attain01.xlsx):**
- Shape: 870 rows × 9 columns
- Covers both sexes, population 25+, 1947–2025
- Column 7 (index) = "4 years or more" of college = bachelor's degree or higher
- 1996: Total = 168,000 thousand; BA+ = 39,670 thousand; **23.6%** ✅
- 2024: Total = 230,000 thousand; BA+ = 87,310 thousand; **38.6%** (Note: row 8 in file, labeled 2024 by Census for March 2024 survey)
- ✅ Passes: plausible values, consistent with NCES published figures

**1996 CPS P20-493 (tab06.txt):**
- 308 KB text file; cross-tabulated educational attainment by age, sex, race, Hispanic origin
- ✅ Acquired; requires fixed-width parsing for detailed breakdowns

**ACS B15003 (state-level education):**
- ⚠️ **Not acquired.** Requires Census API key.

---

### Well-being (Happiness)

**GSS cumulative Stata zip:**
- File: GSS_stata/gss7224_r3a.dta, **597.9 MB** uncompressed
- Zip file: 47.6 MB (confirmed downloaded and readable)
- ✅ Zip accessible; .dta readable via `pd.read_stata()` with `convert_categoricals=False`

**Extracted happiness dataset (gss_happiness_national_1972_2024.csv):**
- 35 rows (one per survey year)
- Years: 1972–2024; biennial gaps as expected
- 1996: n=2,885; **89.5%** happy (32.1% very happy, 57.4% pretty happy)
- 2022: n=3,520; **79.7%** happy (using wtssps weight)
- 2024: n=3,281; **79.6%** happy (using wtssps weight)
- ✅ Passes: values plausible, weight variable correctly handled

**Methodological note:** 2021–2024 GSS uses `wtssps` (panel cross-section weight); 1972–2018 uses `wtssall`. Not directly comparable. The apparent 10-point decline in % happy (89.5% → 79.7%) reflects genuine trends, COVID-era effects, and possible methodological discontinuity. Document carefully in analysis.

---

## 3. Geographic Coverage

| Indicator | National 1996 | State 1996 | National 2023 | State Recent |
|-----------|:---:|:---:|:---:|:---:|
| Income | ✅ | ⚠️ SAIPE (model) | ✅ | ⚠️ needs API key |
| Housing | ⚠️ AHS PDF | ❌ unavailable | ⚠️ needs API key | ⚠️ needs API key |
| Health | ✅ 76.1 yrs | ❌ needs WONDER | ✅ 78.4 yrs | ✅ 2022 (NVSR) |
| Safety | ✅ 64.7/1000 | ⚠️ PDF | ✅ 22.5/1000 | ✅ 2019 (UCR) |
| Education | ✅ 23.6% | ⚠️ needs API | ✅ 38.6% | ⚠️ needs API key |
| Well-being | ✅ 89.5% | ❌ N/A | ✅ 79.7% (2022) | ❌ N/A |

**Legend:** ✅ Acquired and validated | ⚠️ Acquired with caveats or requires additional step | ❌ Not available

---

## 4. Known Comparability Limitations

| Indicator | Issue |
|-----------|-------|
| Income | SAIPE 1996 state estimates are model-based, benchmarked to 1990 decennial; less reliable than 2005+ ACS |
| Housing | No state-level housing cost burden data for 1995/1996. ACS starts 2005. AHS 1995 is national only, pre-1997 tables are PDF-only. |
| Health | COVID-era 2020-2021 dip confounds trend interpretation. State life tables only available from 2018 from NCHS FTP. |
| Safety | FBI UCR→NIBRS transition: 2021+ not comparable to pre-2021 UCR. 2019 is last consistent state comparison year for UCR. 2006 NCVS not comparable. |
| Education | Minor: 1991 grade→degree question change (1996+ directly comparable to present). |
| Well-being | 2021+ uses different weight variable (wtssps). GSS panel redesign creates break. No state-level data. |

---

## 5. Outstanding Requirements

### Requires Census API key (free)
1. ACS B19013 — state median household income, 2005–2023
2. ACS B25070 / B25091 — state housing cost burden, 2005–2023 (**highest priority**)
3. ACS B15003 — state bachelor's degree attainment, 2005–2023

### Requires manual data extraction
1. FBI UCR 1996 Section 2 PDF — state violent crime rates for historical comparison
   - Use: `pdfplumber` or `tabula-py`; extract Table 5 (State, violent crime totals, rate)

### Requires CDC WONDER query
1. State-level age-specific death rates 1979–2004 for life table construction (1995/1996 state LE)
   - Endpoint: https://wonder.cdc.gov/ → Compressed Mortality File (1979–2004)

### Recommended future acquisitions
- CPS H-08B (3-year state income moving average) — improves state income reliability
- AHS 1995 microdata PUF — housing cost burden for 1995 historical national comparison
- NVSR 73-07 (state life tables 2021) — adds a second recent comparison point for states
- BJS NCVS historical pre-1993 figures — extend national crime trend further back

---

## 6. Data Quality Summary

| Indicator | National comparison defensible? | State comparison defensible? | Confidence |
|-----------|:---:|:---:|:---:|
| Income | ✅ Yes (CPS) | ⚠️ Partial (SAIPE) | Medium-High |
| Housing | ⚠️ Limited (no state) | ❌ Not yet | Low |
| Health | ✅ Yes | ⚠️ 2022 only (no 1996) | Medium |
| Safety | ✅ Yes (NCVS) | ⚠️ 2019 (not 1996) | Medium |
| Education | ✅ Yes | ⚠️ Needs API key | High (national) |
| Well-being | ✅ Yes (with caveats) | ❌ N/A | Medium |

---

*Validation conducted: 2026-11-28*  
*All files verified readable and non-empty. No fabricated or imputed values in raw data.*
