# Life Was Better Back When Things Were Worse

**Was life actually better for the average American 30 years ago, or is nostalgia distorting our perception of the past?**

This project investigates changes in American living standards, quality of life, economic security, and geographic inequality through historical comparisons — approximately 1995/1996 versus 2023/2024. The objective is not to prove that life was better or worse in either period: it is to discover what has improved, what has deteriorated, what has remained unchanged, and who has benefited.

---

## Initial Six Indicators

| Indicator | Historical | Recent | Change |
|-----------|-----------|--------|--------|
| Real Median HH Income | ~$47K (1996, 2023$) | $80,610 (2023) | +71% |
| Life Expectancy | 76.1 yrs (1996) | 78.4 yrs (2023) | +2.3 yrs |
| Violent Victimization | 64.7/1,000 (1996) | 22.5/1,000 (2023) | −65% |
| Bachelor's Degree Rate | 23.6% (1996) | 38.6% (2024) | +63% |
| % Reporting Happy | 89.5% (1996 GSS) | 79.7% (2022 GSS) | −10 pts* |
| Housing Cost Burden | — | — | In progress† |

\* 2021+ GSS uses a redesigned methodology (see research proposal for details)  
† Requires Census API key for state-level ACS data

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
| `national_life_expectancy_1900_2023.csv` | Life expectancy at birth (national, by sex), 1900–2023 |
| `state_life_expectancy_2022.csv` | State life expectancy at birth, 2022 (all 50 states + DC) |
| `ncvs_violent_victimization_1993_2023.csv` | NCVS violent victimization rate/1,000 with 95% CI, 1993–2023 |
| `education_attainment_national_1947_2025.csv` | National BA+ attainment rate for population 25+, 1947–2025 |
| `gss_happiness_national_1972_2024.csv` | GSS % "happy" (very + pretty) with sample sizes, 1972–2024 |
| `states_2024.gpkg` | State boundaries (GeoPackage, EPSG:4269) |
| `state_fips_reference.csv` | State FIPS / abbreviation / name crosswalk |

---

## Research Documentation

| Document | Description |
|----------|-------------|
| `research/research_proposal.md` | Comprehensive data feasibility assessment, source verification, extension feasibility matrix |
| `research/architecture.md` | Data model, storage organization, extensibility design |
| `research/validation_report.md` | Acquisition results, year coverage, known limitations, outstanding requirements |
| `data/metadata/indicators.csv` | Indicator registry (definition, source, comparison years, limitations) |
| `data/metadata/data_inventory.csv` | Complete dataset inventory with acquisition status |
| `data/metadata/acquisition_manifest.csv` | All files downloaded (path, size, acquisition date) |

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
