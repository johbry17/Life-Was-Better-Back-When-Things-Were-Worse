# Life Was Better Back When Things Were Worse

**Was life actually better for the average American 30 years ago, or is nostalgia distorting our perception of the past?**

This project investigates changes in American living standards, quality of life, economic security, and geographic inequality through historical comparisons — approximately 1995/1996 versus 2023/2024. The objective is not to prove that life was better or worse in either period: it is to discover what has improved, what has deteriorated, what has remained unchanged, and who has benefited.

---

## Indicators and Key Findings

### Improvements (things that got better)

| Indicator | 1996 | Recent | Change |
|-----------|------|--------|--------|
| Violent victimization (NCVS) | 64.7/1,000 | 22.5/1,000 (2023) | **−65%** |
| Homicide rate (UCR) | 7.4/100k | 5.0/100k (2019) | −32% |
| Traffic fatalities (per VMT) | 1.69/100M | 1.37/100M (2022) | −19% |
| Life expectancy | 76.1 yrs | 78.4 yrs (2023) | +2.3 yrs |
| Infant mortality | 7.3/1,000 | 5.6/1,000 (2022) | −23% |
| Real median HH income (CPS) | ~$47K | $80,610 (2023) | +71% |
| Family net worth (median, real) | $122K (1995) | $216K (2025) | +77% |
| Bachelor's degree rate | 23.6% | 38.6% (2024) | +63% |
| Poverty rate | 13.7% | 11.1% (2023) | −2.6 pp |

### Deteriorations (things that got worse)

| Indicator | 1996 | Recent | Change |
|-----------|------|--------|--------|
| % Reporting happy (GSS) | 89.5% | 79.7% (2022)* | −10 pts* |
| Social trust (GSS) | 33.6% | 24.8% (2024) | −9 pts |
| Income inequality (90/10 ratio) | 8.76 | 10.22 (2023) | Worse |
| Top quintile income share | 47.9% | 50.4% (2023) | +2.5 pp |

\* 2021+ GSS uses a redesigned methodology; some decline may reflect the method change. Pre-redesign shows 89.5% (1996) → 87.1% (2018).

---

## Directory Structure

```
├── data/
│   ├── raw/              # Original source files (not committed; reproduced by scripts)
│   │   ├── income/       # CPS income tables, SAIPE, SCF, P60-282
│   │   ├── housing/      # ACS housing cost burden (requires API key)
│   │   ├── health/       # NCHS life expectancy tables, state life tables
│   │   ├── safety/       # BJS NCVS tables, FBI UCR files
│   │   ├── education/    # CPS education attainment tables
│   │   ├── wellbeing/    # GSS Stata cumulative file
│   │   └── geography/    # Census TIGER/Line state boundaries
│   ├── processed/        # Cleaned datasets (committed)
│   ├── reference/        # FIPS crosswalk, lookup tables
│   └── metadata/         # Data inventory, indicator registry, acquisition manifest
├── scripts/
│   ├── acquisition/      # Reproducible download scripts (one per indicator)
│   ├── processing/       # Transform raw → processed
│   ├── validation/       # Data quality checks
│   └── utilities/        # Shared functions
├── analysis/             # Quarto notebooks, visualization
├── research/             # Research proposal, architecture, validation report
├── reports/              # Final outputs
├── requirements.txt
├── .env.example          # API key template
└── _quarto.yml
```

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API keys

A free Census Bureau API key is needed for ACS state-level data (income, housing, education by state).

```bash
cp .env.example .env
# Edit .env and add: CENSUS_API_KEY=your_key_here
```

Register at: https://api.census.gov/data/key_signup.html

### 3. Download source data

```bash
# Download all sources (skips existing files)
python scripts/acquisition/acquire_all.py

# Or download individual indicators:
python scripts/acquisition/acquire_income.py
python scripts/acquisition/acquire_health.py
python scripts/acquisition/acquire_safety.py
python scripts/acquisition/acquire_education.py
python scripts/acquisition/acquire_wellbeing.py
python scripts/acquisition/acquire_geography.py
```

**Note:** FBI UCR files require `curl` (Python `requests` returns 403 from fbi.gov). The acquisition scripts handle this automatically via `subprocess.run(["curl", ...])`.

### 4. Build processed datasets

```bash
python scripts/processing/extract_gss_happiness.py   # ~2 min (reads 598MB GSS file)
python scripts/processing/process_geography.py       # converts TIGER shapefile to GeoPackage
```

---

## Processed Datasets

| File | Description |
|------|-------------|
| `national_life_expectancy_1900_2023.csv` | National life expectancy at birth (by sex), 1900–2023, including COVID arc |
| `state_life_expectancy_2022.csv` | State life expectancy at birth, 2022 (all 50 states + DC) |
| `ncvs_violent_victimization_1993_2023.csv` | NCVS violent victimization rate/1,000 with 95% CI, 1993–2023 |
| `education_attainment_national_1947_2025.csv` | National BA+ attainment rate for population 25+, 1947–2025 |
| `gss_happiness_national_1972_2024.csv` | GSS % "happy" (very + pretty) with sample sizes, 1972–2024 |
| `gss_social_trust_national_1972_2024.csv` | GSS % "can trust most people", 1972–2024 |
| `poverty_rate_national_1959_2025.csv` | CPS official poverty rate, all persons, 1959–2025 |
| `income_inequality_quintiles_1967_2023.csv` | Equivalence-adjusted income quintile shares + 90/10 ratio, 1967–2023 |
| `scf_family_net_worth_1989_2025.csv` | Median and mean family net worth, real 2025 dollars, 1989–2025 (triennial) |
| `acs_state_income_2005_2024.csv` | ACS state median HH income with MOE, 2005–2024 |
| `acs_state_renter_burden_2005_2024.csv` | ACS state renter housing cost burden 30%+ and 50%+, 2005–2024 |
| `acs_state_owner_burden_2005_2024.csv` | ACS state owner housing cost burden 30%+, 2005–2024 |
| `acs_state_education_2008_2024.csv` | ACS state BA+ attainment rate with MOE, 2008–2024 |
| `saipe_state_comparison_1996_2023.csv` | State poverty rate + median income comparison, SAIPE 1996 vs. 2023 |
| `homicide_rate_national_1996_2019.csv` | UCR murder/non-negligent manslaughter rate/100k, 1996–2019 |
| `infant_mortality_national_1950_2022.csv` | Infant mortality rate/1,000 live births, 1950–2022 |
| `traffic_fatalities_national_1975_2023.csv` | Traffic fatalities and per-VMT rate, 1975–2023 |
| `states_2024.gpkg` | State boundaries (GeoPackage, EPSG:4269) |
| `state_fips_reference.csv` | State FIPS / abbreviation / name crosswalk |

---

## Research Documentation

| Document | Description |
|----------|-------------|
| `research/scope_decision_memo.md` | Phase 2 scope decisions, what improved/deteriorated, final indicator set |
| `research/research_proposal.md` | Comprehensive data feasibility assessment and source verification |
| `research/architecture.md` | Data model, storage organization, extensibility design |
| `research/validation_report.md` | Acquisition results, year coverage, known limitations, outstanding requirements |
| `data/metadata/indicators.csv` | Indicator registry — 13 indicators with definitions, sources, comparison years |
| `data/metadata/data_inventory.csv` | Complete dataset inventory — 28 entries with acquisition status |
| `data/metadata/acquisition_manifest.csv` | All 112 raw files (path, size, MD5, date) |

---

## Data Sources

| Indicator | Source | Table/Dataset |
|-----------|--------|---------------|
| Income | Census Bureau CPS ASEC | H-05 (national), H-08 (state), ACS B19013 |
| Income (state, 1996) | Census Bureau SAIPE | est96us.dat model-based estimates |
| Housing | Census Bureau ACS | B25070 (renters), B25091 (owners) |
| Life expectancy | CDC/NCHS | NVSR 74-06 (2023 national), NVSR 74-12 (2022 state) |
| Violent crime | BJS NCVS + FBI UCR | cv23at01 (national 1993-2023), UCR Table 5 (state 2019) |
| Education | Census Bureau CPS | hst_attain01 (national 1947-2025), ACS B15003 (state) |
| Well-being | NORC General Social Survey | HAPPY variable, 1972–2024 |
| Geography | Census Bureau TIGER/Line | tl_2024_us_state.zip |
| Wealth (extension) | Federal Reserve SCF | scf2022 public nominal historical |

---

## Known Limitations

- **Housing (state, historical):** No state-level housing cost burden data for 1995/1996. ACS starts 2005. AHS 1995 is national only, pre-1997 tables are PDF-only.
- **Life expectancy (state, 1996):** NCHS state life tables available from 2018 only. Historical state comparison requires CDC WONDER mortality data construction.
- **Well-being (state):** GSS state geocodes are restricted data; state-level happiness not available.
- **Violent crime (2021+):** FBI transitioned to NIBRS in 2021; not comparable to historical UCR data. Use 2019 as the modern UCR benchmark.
- **Income (1996 state):** SAIPE model-based estimates; benchmarked to 1990 decennial census. Higher uncertainty than ACS-era estimates.

See `research/validation_report.md` for the complete gap analysis and `research/research_proposal.md` for methodological details.

---

## Technical Stack

Python · Pandas · GeoPandas · Plotly · Quarto
