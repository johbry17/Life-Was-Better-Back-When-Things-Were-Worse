# Life Was Better Back When Things Were Worse

**Was American life objectively better around 1996, or does nostalgia distort our perception of the past?**

This project investigates fifteen indicators of American living standards, health, safety, economic security, and wellbeing — comparing the mid-1990s baseline with the most recently available data. The objective is not to prove that life was better or worse in either period: it is to discover what has genuinely improved, what has deteriorated, what has remained mixed, and where national averages conceal the lived diversity of American experience.

**[Read the full publication →](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/)**

---

## Key Findings

### What improved — nationally, on average

| Indicator | 1996 | Recent | Change |
|-----------|------|--------|--------|
| Violent victimization (NCVS) | 64.7/1,000 | 22.5/1,000 (2023) | **−65%** |
| Homicide rate (UCR) | 7.4/100k | 5.0/100k (2019) | −32% |
| Traffic fatalities (per VMT) | 1.69/100M | 1.37/100M (2022) | −19% |
| Life expectancy (national) | 76.1 yrs | 78.4 yrs (2023) | +2.3 yrs |
| Infant mortality | 7.3/1,000 | 5.6/1,000 (2022) | −23% |
| Bachelor's degree rate | 23.6% | 38.6% (2024) | +15 pp |
| Poverty rate | 13.7% | 11.1% (2023) | −2.6 pp |
| Family net worth (median, real) | $122K (1995) | $216K (2025) | +77% |
| Household income (real, chain-weighted) | $68,000 (1996, 2025$) | $87,460 (2025) | +29% |

### What deteriorated

| Indicator | 1999 or 1996 | Recent | Change |
|-----------|------|--------|--------|
| Drug overdose deaths (age-adjusted) | 6.1/100k (1999) | 32.6/100k (2022) | **+430%** |
| Suicide rate (age-adjusted) | 10.5/100k (1999) | 14.2/100k (2022) | +35% |
| Social trust (GSS) | 33.6% (1996) | 24.8% (2024) | −9 pp |
| Top quintile income share | 47.9% (1996) | 50.4% (2023) | +2.5 pp |
| Happiness (GSS, pre-2021 only) | 89.5% (1996) | 87.1% (2018) | −2.4 pp |
| US World Happiness rank | #11 (2011) | #23 (2025) | fell 12 places |

### What is mixed or geographically divergent

| Indicator | Situation |
|-----------|-----------|
| Life expectancy (state) | 13 states had *lower* LE in 2022 than 1996 (WV: −2.4 yrs) |
| Housing cost burden | No 1996 baseline; 48% of renters cost-burdened in 2023 |
| Food security | Cyclical; 2023–24 rate (13.5%) above pre-pandemic low, below recession peak |
| Income distribution | Median up 29%; mean wealth up 173%; concentration at top |
| Healthcare spending | NHE per capita grew 89% in real terms (1996–2023), 3× faster than household income |
| Working hours | Minimal change since 1996; US works 466 hrs/yr more than Germany |

**The central finding:** National averages improved substantially, but those averages mask profound geographic divergence. The drug overdose crisis killed more Americans in 2022 than all violent crime combined, concentrated in the same rural and Appalachian communities where life expectancy has declined. The "paradox" between improving statistics and declining wellbeing is partly real: for a substantial minority of Americans, the statistics themselves are worse.

---

## Selected Figures

### Thirteen states had lower life expectancy in 2022 than in 1996

![State life expectancy change 1996 to 2022](reports/figures/light/state_le_change_map.png)

*Coral/warm = life expectancy declined since 1996. West Virginia (−2.4 yrs), New Mexico (−1.8 yrs), and Kentucky (−1.3 yrs) show the steepest declines. DC (+8.4 yrs), New York (+3.9 yrs), and New Jersey (+3.5 yrs) improved most.*

### Drug overdose deaths increased fivefold while violent crime fell

![Drug overdose deaths per 100,000, 1999–2025](reports/figures/light/deaths_of_despair.png)

### Thirteen states had lower life expectancy in 2022 than in 1996

![State life expectancy change 1996 to 2022](reports/figures/light/state_le_change_map.png)

### Violent victimization fell 65 percent — the most dramatic improvement

![Violent crime rate fell from 64.7 to 22.5 per 1,000 between 1996 and 2023](reports/figures/light/violent_crime_ncvs.png)

### Happiness and social trust declined while material conditions improved

![GSS happiness and social trust have declined since 1996](reports/figures/light/happiness_trust.png)

### Nearly half of all renters are cost-burdened, in every state

![Renter cost burden map 2023](reports/figures/light/renter_burden_map.png)

---

## Publication Pages

| Page | Description |
|------|-------------|
| [Overview](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/overview.html) | Accessible narrative — the central story and argument |
| [Analysis](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/analysis.html) | Detailed evidence, all visualizations, indicator-by-indicator findings |
| [Data](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/data.html) | Sources, variable definitions, coverage, and known limitations |
| [Methods](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/reports/methods.html) | Research design, analytical decisions, reproducibility |

---

## Data Sources

| Indicator | Source | Table / Dataset |
|-----------|--------|-----------------|
| National household income | Census Bureau CPS ASEC | H-05, All Races |
| State household income | Census Bureau ACS | B19013 |
| State income, 1996 | Census Bureau SAIPE | est96us |
| Housing cost burden | Census Bureau ACS | B25070 (renters), B25091 (owners) |
| Life expectancy (national) | CDC/NCHS | NVSR 74-06 and prior volumes |
| Life expectancy (state, 2022) | CDC/NCHS | NVSR 74-12 |
| Life expectancy (state, historical) | US Mortality Database (USMDB) | USMDB_e0.xlsx |
| Drug overdose deaths | CDC WONDER | Multiple Cause of Death |
| Suicide | CDC WONDER | Multiple Cause of Death |
| Violent victimization | BJS NCVS | cv23at01 |
| Homicide rate | FBI UCR | 1996 annual report; 2019 T1 |
| Traffic fatalities | NHTSA | Published annual values |
| Educational attainment | Census Bureau CPS | hst_attain01 |
| State education | Census Bureau ACS | B15003 |
| Food security | IPUMS CPS Food Security Supplement | FSSTATUS variable |
| Happiness, social trust | NORC General Social Survey | HAPPY, TRUST variables |
| International happiness | World Happiness Report 2026 | WHR26 Figure 2.1 |
| Poverty rate | Census Bureau CPS ASEC | hstpov2 |
| State poverty | Census Bureau SAIPE | est96us / est23us |
| Income inequality | Census Bureau P60-282 | Table A-5 |
| Family net worth | Federal Reserve SCF | Table 4, real 2025$ |
| Infant mortality | NCHS | HUS 2020–21; NCHS data briefs |
| National healthcare expenditure | CMS National Health Expenditure Accounts | NHE25 Summary (Table 1) |
| Personal healthcare costs (OOP, insured) | AHRQ MEPS | FYC Full-Year Consolidated, 1996–2023 (28 annual files) |
| Avg weekly hours (national, historical) | BLS / FRED | AWHNONAG, CEU0500000007 |
| Avg annual hours worked (international) | OECD | DSD_HW@DF_AVG_ANN_HRS_WKD (10 countries) |

---

## Repository Structure

```
├── data/
│   ├── raw/              # Original source files (not committed)
│   │   ├── income/       # CPS, SAIPE, SCF, P60-282, CPIAUCSL
│   │   ├── housing/      # ACS housing cost burden
│   │   ├── health/       # NCHS, NVSR, USMDB, CDC WONDER
│   │   ├── safety/       # BJS NCVS, FBI UCR
│   │   ├── education/    # CPS attainment, NCES tuition
│   │   ├── wellbeing/    # GSS Stata file, CPS-FSS, WHR
│   │   ├── childcare/    # NDCP childcare prices (deferred)
│   │   ├── healthcare_cost/  # CMS NHE25; MEPS documentation + raw extract
│   │   ├── labor/        # BLS FRED series; OECD working hours
│   │   └── geography/    # Census TIGER/Line shapefiles
│   ├── processed/        # Cleaned datasets (committed; 25 files)
│   ├── reference/        # FIPS crosswalk
│   └── metadata/         # Data inventory, indicators, acquisition manifest
├── scripts/
│   ├── acquisition/      # Reproducible download scripts
│   ├── processing/       # Transform raw → processed
│   ├── utilities/        # Shared functions
│   └── visualizations/
│       └── create_figures.py # Generate all PNG figures (light and dark)
├── reports/
│   ├── overview.qmd      # Main narrative publication page
│   ├── analysis.qmd      # Detailed evidence and visualizations
│   ├── data.qmd          # Sources and variable definitions
│   ├── methods.qmd       # Research design and reproducibility
│   ├── figures/          # Pre-generated PNGs (light/ and dark/)
│   ├── themes/           # Archipelago SCSS themes
│   └── scripts/site.js
├── research/
│   ├── research_proposal.md
│   ├── scope_decision_memo.md
│   ├── architecture.md
│   └── validation_report.md
├── docs/                 # Rendered Quarto site (GitHub Pages)
├── _quarto.yml
└── requirements.txt
```

---

## Setup and Reproduction

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

Requires Python 3.x. Key packages: pandas, geopandas, plotly, kaleido, requests, openpyxl.

### 2. Configure API key (for ACS state data)

```bash
cp .env.example .env
# Edit .env: CENSUS_API_KEY=your_key_here
```

Register at: https://api.census.gov/data/key_signup.html

### 3. Download raw data

```bash
python scripts/acquisition/acquire_all.py
```

Skips existing files. FBI UCR downloads use `curl` automatically. The GSS zip (~650 MB) downloads from NORC (requires free registration). USMDB, CDC WONDER, and IPUMS CPS-FSS files require manual download; see `data/raw/manual_extract/data_sources.md`.

### 4. Process datasets

```bash
python scripts/processing/process_income_national.py
python scripts/processing/extract_gss_happiness.py           # ~2 min
python scripts/processing/process_geography.py
python scripts/processing/process_deaths_of_despair.py
python scripts/processing/process_state_life_expectancy.py   # ~2 min
python scripts/processing/process_food_security.py           # ~2 min
python scripts/processing/process_world_happiness.py
python scripts/processing/process_labor_hours.py             # BLS + OECD working hours
python scripts/processing/process_healthcare_costs.py        # CMS NHE25 aggregate spending
python scripts/processing/process_meps_healthcare.py         # MEPS OOP + uninsured (uses local AHRQ format files)
```

### 5. Generate figures

```bash
python scripts/visualizations/create_figures.py
```

Outputs 44 PNG files (22 charts × 2 color modes) to `reports/figures/`.

### 6. Render site

```bash
quarto render
```

---

## Known Limitations

- **Housing 1996 baseline:** No state-level ACS housing cost burden data before 2005. The housing analysis uses the 2005–2023 ACS trend only.
- **Drug overdose 1996 baseline:** CDC WONDER Multiple Cause of Death series begins at 1999. The 1996 rate (~4–5/100k) is estimated from other published CDC sources.
- **UCR post-2019:** FBI's NIBRS transition creates a counting discontinuity. UCR homicide analysis ends at 2019.
- **GSS 2021 redesign:** Panel design and new weight variable create a statistical break. Pre- and post-2021 happiness/trust values are not directly comparable.
- **SAIPE 1996 uncertainty:** Model-based estimates benchmarked to the 1990 census carry higher uncertainty than post-2005 estimates.
- **State violent crime (1996):** UCR 1996 state data is PDF-only and was not extracted.
- **Food security 1996–97:** The standard FSSTATUS variable uses a post-1998 methodology. This series begins at 1998.
- **Deferred indicators:** Intergenerational mobility (different analytical frame), state-level FARS traffic (national sufficient), state-level drug overdose (would strengthen geographic analysis but CDC WONDER requires additional queries).

---

## Tools and Technologies

Python · Pandas · GeoPandas · Plotly · Kaleido · Quarto · SCSS

---

## License

Original written content, documentation, and visualizations: [CC BY 4.0](LICENSE.md)  
Source code: [MIT License](LICENSE-CODE.md)

Third-party data are subject to their respective licenses. The General Social Survey data are courtesy of NORC at the University of Chicago and are not included in this repository. IPUMS CPS data: Flood et al. (2026), IPUMS CPS: Version 14.0, doi:10.18128/D030.V14.0.

## Author

Bryan Johns, January 2027  
[bryan.johns@informedwanderer.com](mailto:bryan.johns@informedwanderer.com) | [LinkedIn](https://www.linkedin.com/in/b-johns/) | [GitHub](https://github.com/johbry17) | [Portfolio](https://informedwanderer.com)  
— Fluent in Data. Fluent in Human.