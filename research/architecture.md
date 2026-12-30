# Technical Architecture: Life Was Better Back When Things Were Worse

## Overview

This document describes the data model, storage organization, and architectural decisions for the project. The design prioritizes correctness and extensibility over engineering complexity — a focused initial publication on six indicators, built on foundations that can support additional indicators, geographic levels, and demographic breakdowns without redesign.

---

## Directory Structure

```
life-was-better/
├── data/
│   ├── raw/              # Original source files, never modified
│   │   ├── income/
│   │   ├── housing/
│   │   ├── health/
│   │   ├── safety/
│   │   ├── education/
│   │   ├── wellbeing/
│   │   └── geography/
│   ├── processed/        # Cleaned, harmonized, defensible datasets
│   ├── reference/        # Stable lookup tables (FIPS crosswalks, etc.)
│   └── metadata/         # Data inventory, indicator registry, manifest
├── scripts/
│   ├── acquisition/      # Reproducible download scripts
│   ├── processing/       # Transform raw → processed
│   ├── validation/       # Data quality checks
│   └── utilities/        # Shared functions
├── analysis/             # Quarto notebooks, figures
├── research/             # Proposal, architecture, validation report
└── reports/              # Final outputs
```

---

## Core Data Model

### Long-format observations table

The central analytical structure is a tidy long-format DataFrame where each row is one observation — one indicator value for one geography in one year for one demographic group.

```python
observations = {
    "indicator_id":        str,   # e.g. "income", "health", "safety"
    "indicator_name":      str,   # display name
    "year":                int,   # reference year of the data
    "geography_level":     str,   # "national", "state", "county", "region"
    "geography_id":        str,   # FIPS code or abbreviation
    "geography_name":      str,   # full name
    "demographic_group":   str,   # "all", "male", "female", "white", etc.
    "population_universe": str,   # e.g. "households", "persons age 25+"
    "value":               float, # the measured quantity
    "unit":                str,   # e.g. "USD_2023", "years", "pct", "per_1000"
    "numerator":           float, # optional (e.g. persons with BA degree)
    "denominator":         float, # optional (e.g. total persons 25+)
    "standard_error":      float,
    "margin_of_error":     float,
    "ci_lower":            float,
    "ci_upper":            float,
    "source_id":           str,   # links to metadata/data_inventory.csv
    "dataset_id":          str,   # exact dataset identifier
    "methodology_note":    str,   # any comparability caveats
    "inflation_basis":     str,   # e.g. "2023_CPI-U-RS" or null
}
```

### Why long format

- Each indicator, year, geography, and demographic group is a separate row
- New indicators are added by appending rows, not columns
- Filtering, grouping, and visualization are uniform regardless of indicator
- Missing values are explicit absence rather than NaN columns

### Handling different structures

| Data type | Approach |
|-----------|----------|
| National single value per year | geography_level="national", geography_id="US" |
| State observations | geography_level="state", geography_id=FIPS code |
| Demographic breakdown | Separate rows with demographic_group filled |
| Survey estimates with MOE | standard_error, margin_of_error, ci_lower, ci_upper columns |
| Suppressed/unreliable estimates | value=NaN, methodology_note="suppressed: [reason]" |
| Rate vs. count | unit field distinguishes; numerator/denominator preserve components |
| Inflation-adjusted dollars | inflation_basis field records the deflator and base year |

---

## Indicator Metadata Registry

Stored as `data/metadata/indicators.csv`. Each indicator is one row.

Required fields:
- `indicator_id` — unique slug (e.g., "income")
- `display_name` — human-readable title
- `definition` — precise definition of what is being measured
- `unit` — measurement unit
- `direction` — "higher_is_better" / "lower_is_better" / "none"
- `population_universe` — who is counted
- `primary_source` — agency/institution
- `primary_dataset` — table or series identifier
- `national_coverage` — year range for national estimates
- `state_coverage` — year range and caveats for state estimates
- `comparison_year_historical` — the defensible historical comparison year used
- `comparison_year_recent` — the defensible recent comparison year used
- `known_limitations` — methodological breaks, comparability caveats

Adding a seventh indicator requires only: creating a new row in this CSV, placing source files in an appropriate `data/raw/[indicator]/` directory, and adding a row-creation step in the processing pipeline.

---

## Data Provenance

Every processed observation must be traceable to its original source.

### Source traceability chain

```
raw file → processing script → processed file → observations table
   ↑              ↑                  ↑
 acquisition    version/date     methodology_note
  manifest       in script        in observations
```

### Acquisition manifest (`data/metadata/acquisition_manifest.csv`)

Records for each downloaded file:
- Relative file path
- File size in bytes
- Source URL
- Acquisition date
- MD5 checksum (where computed)

### Data inventory (`data/metadata/data_inventory.csv`)

For each investigated dataset:
- Dataset ID and description
- Source agency
- Table/series identifier
- Geographic level
- Year coverage
- Acquisition status (acquired / requires_api_key / documented_not_acquired / etc.)
- API key requirements

---

## Geographic Reference

State boundaries: Census TIGER/Line 2024, GCS NAD83 (EPSG:4269)

```python
import geopandas as gpd
states = gpd.read_file("data/processed/states_2024.gpkg")
# Columns: STATEFP, STUSPS, NAME, ALAND, AWATER, geometry
```

FIPS crosswalk: `data/reference/state_fips_reference.csv`
- state_fips (zero-padded 2-digit string)
- state_abbr (2-letter postal abbreviation)
- state_name (full name)

**Why 2024 boundaries for historical comparisons:** US state boundaries have been stable since the mid-20th century. The 2024 TIGER/Line boundaries are appropriate for all historical comparisons in this project. No material boundary changes affect the 1995/1996 vs. 2023/2024 comparison.

---

## Shared Utilities (`scripts/utilities/utils.py`)

Reusable functions implemented for the initial six indicators:

| Function | Purpose |
|----------|---------|
| `download(url, dest, label)` | Safe download with skip-if-exists, MD5 checksum |
| `download_curl(url, dest, label)` | Download via system curl (for FBI UCR and other sites that block Python requests) |

Utilities justified by planned extensions but not yet implemented:
- Inflation adjustment (CPI-U-RS deflation to a common base year)
- Geographic FIPS standardization (state abbr ↔ FIPS ↔ name)
- Percentage and rate calculation helpers
- Survey estimate combination with uncertainty propagation
- Missing-value classification (missing vs. suppressed vs. unreliable)

**Avoid premature abstraction.** Only implement utilities when two or more indicators use the same logic. The goal is a maintainable codebase, not a framework.

---

## Adding a Seventh Indicator: Example

Suppose the next indicator is **traffic fatalities** (FARS).

**What reuses existing components:**
1. `data/raw/safety/` directory (place FARS files here, or create `data/raw/traffic/`)
2. `acquire_safety.py` pattern for the acquisition script
3. Long-format observations table (add rows with indicator_id="traffic_fatalities")
4. `indicators.csv` registry (add one row)
5. TIGER/Line state boundaries (already in `data/processed/states_2024.gpkg`)
6. `state_fips_reference.csv` (already available for FIPS joins)

**What requires new components:**
1. `scripts/acquisition/acquire_traffic.py` — NHTSA FARS download (curl for NHTSA if needed)
2. `scripts/processing/process_traffic.py` — parse FARS person/vehicle/crash files, compute rates
3. FHWA VMT denominators (vehicle miles traveled by state and year) — separate download
4. One new row in `data/metadata/indicators.csv`
5. One new section in `data/metadata/data_inventory.csv`

**Estimated marginal effort:** 2-4 hours for a single-year comparison. Historical state-level FARS data (1995 vs. 2019) is straightforward: both years available, consistent file format, clean state identifiers.

---

## Git and Storage Policy

### What is committed
- All scripts (acquisition, processing, validation, utilities)
- All metadata CSV files
- Processed datasets (small CSVs / GeoPackage)
- Documentation (`.md` files)
- Configuration templates (`.env.example`, `requirements.txt`)
- Geographic reference files

### What is excluded from Git (`.gitignore`)
- `data/raw/` — source files are reproduced by acquisition scripts
- `data/processed/states_2024.gpkg` — large binary (reproduced by `process_geography.py`)
- `data/raw/wellbeing/GSS_stata.zip` — 48MB; reproduced by `acquire_wellbeing.py`
- `.env` — contains API keys
- Python caches and virtual environments

### Regenerating data
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Add Census API key (for ACS state-level data)
cp .env.example .env
# edit .env: CENSUS_API_KEY=your_key

# 3. Download all source data
python scripts/acquisition/acquire_all.py
# USMDB, CDC WONDER, IPUMS CPS-FSS require manual download; see data/raw/manual_extract/data_sources.md

# 4. Build processed datasets
python scripts/processing/extract_gss_happiness.py
python scripts/processing/process_geography.py
python scripts/processing/process_income_national.py
python scripts/processing/process_deaths_of_despair.py
python scripts/processing/process_state_life_expectancy.py
python scripts/processing/process_food_security.py
python scripts/processing/process_world_happiness.py
python scripts/processing/process_labor_hours.py
python scripts/processing/process_healthcare_costs.py

# 5. Generate figures (21 charts × 2 themes = 42 PNGs)
python analysis/create_figures.py

# 6. Render site
quarto render
```
