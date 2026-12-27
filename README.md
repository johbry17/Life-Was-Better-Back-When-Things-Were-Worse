# Life Was Better Back When Things Were Worse

**Was American life objectively better around 1996, or does nostalgia distort our perception of the past?**

This project investigates twelve indicators of American living standards, health, safety, economic security, and wellbeing — comparing the mid-1990s baseline with the most recently available data. The objective is not to prove that life was better or worse in either period: it is to discover what has genuinely improved, what has deteriorated, what has remained mixed, and where national averages conceal the lived diversity of American experience.

**[Read the full publication →](https://johbry17.github.io/Life-Was-Better-Back-When-Things-Were-Worse/)**

---

## Key Findings

### What improved

| Indicator | 1996 | Recent | Change |
|-----------|------|--------|--------|
| Violent victimization (NCVS) | 64.7/1,000 | 22.5/1,000 (2023) | **−65%** |
| Homicide rate (UCR) | 7.4/100k | 5.0/100k (2019) | −32% |
| Traffic fatalities (per VMT) | 1.69/100M | 1.37/100M (2022) | −19% |
| Life expectancy | 76.1 yrs | 78.4 yrs (2023) | +2.3 yrs |
| Infant mortality | 7.3/1,000 | 5.6/1,000 (2022) | −23% |
| Bachelor's degree rate | 23.6% | 38.6% (2024) | +15 pp |
| Poverty rate | 13.7% | 11.1% (2023) | −2.6 pp |
| Family net worth (median, real) | $122K (1995) | $216K (2025) | +77% |

### What deteriorated or remained mixed

| Indicator | 1996 | Recent | Change |
|-----------|------|--------|--------|
| % Reporting happy (GSS, pre-2021) | 89.5% | 87.1% (2018) | −2.4 pp |
| % Reporting happy (GSS, post-redesign) | — | 79.6% (2024) | * |
| Social trust (GSS) | 33.6% | 24.8% (2024) | −9 pp |
| Top quintile income share | 47.9% | 50.4% (2023) | +2.5 pp |
| Renter housing cost burden | — | 48% (2023) | No 1996 baseline |

\* The 2021 GSS introduced a major methodological redesign; the post-2021 series is not directly comparable to pre-2021. See Methods.

**The central paradox:** Material conditions improved substantially by almost every standard measure. Yet Americans report being less happy and trusting each other less. That gap is itself a central finding.

---

## Selected Figures

### Violent victimization fell 65 percent — the most dramatic improvement

![Violent crime rate fell from 64.7 to 22.5 per 1,000 between 1996 and 2023](reports/figures/light/violent_crime_ncvs.png)

### Happiness and social trust declined while material conditions improved

![GSS happiness and social trust have declined since 1996](reports/figures/light/happiness_trust.png)

### Nearly half of all renters are cost-burdened, in every state

![Renter cost burden map 2023](reports/figures/light/renter_burden_map.png)

### Life expectancy rose — then COVID erased a decade of progress

![Life expectancy at birth 1960-2023](reports/figures/light/life_expectancy.png)

### Income and housing: higher incomes don't guarantee affordability

![State income vs renter burden scatter](reports/figures/light/income_housing_scatter.png)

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
| Violent victimization | BJS NCVS | cv23at01 |
| Homicide rate | FBI UCR | 1996 annual report; 2019 T1 |
| Traffic fatalities | NHTSA | Published annual values |
| Educational attainment | Census Bureau CPS | hst_attain01 |
| State education | Census Bureau ACS | B15003 |
| Happiness, social trust | NORC General Social Survey | HAPPY, TRUST variables |
| Poverty rate | Census Bureau CPS ASEC | hstpov2 |
| State poverty | Census Bureau SAIPE | est96us / est23us |
| Income inequality | Census Bureau P60-282 | Table A-5 |
| Family net worth | Federal Reserve SCF | Table 4, real 2025$ |
| Infant mortality | NCHS | HUS 2020–21; NCHS data briefs |

---

## Repository Structure

```
├── data/
│   ├── raw/              # Original source files (not committed)
│   │   ├── income/       # CPS, SAIPE, SCF, P60-282
│   │   ├── housing/      # ACS housing cost burden
│   │   ├── health/       # NCHS life expectancy, state life tables
│   │   ├── safety/       # BJS NCVS, FBI UCR
│   │   ├── education/    # CPS education attainment
│   │   ├── wellbeing/    # GSS Stata cumulative file
│   │   └── geography/    # Census TIGER/Line shapefiles
│   ├── processed/        # Cleaned datasets (committed; 19 files)
│   ├── reference/        # FIPS crosswalk
│   └── metadata/         # Data inventory, indicators, acquisition manifest
├── scripts/
│   ├── acquisition/      # Reproducible download scripts
│   ├── processing/       # Transform raw → processed
│   └── utilities/        # Shared functions
├── analysis/
│   └── create_figures.py # Generate all PNG figures (light and dark)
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

Skips existing files. FBI UCR downloads use `curl` automatically. The GSS zip (~650 MB) downloads from NORC.

### 4. Process datasets

```bash
python scripts/processing/process_income_national.py
python scripts/processing/extract_gss_happiness.py   # ~2 min
python scripts/processing/process_geography.py
```

### 5. Generate figures

```bash
python analysis/create_figures.py
```

Outputs 32 PNG files (16 charts × 2 color modes) to `reports/figures/`.

### 6. Render site

```bash
quarto render
```

---

## Known Limitations

- **Housing 1996 baseline:** No state-level ACS housing cost burden data before 2005. The housing analysis uses the 2005–2023 ACS trend only.
- **Life expectancy (state, historical):** NCHS state life tables available from 2018. No 1996 state comparison.
- **UCR post-2019:** FBI's NIBRS transition creates a counting discontinuity. UCR analysis ends at 2019.
- **GSS 2021 redesign:** Panel design and new weight variable create a statistical break. Pre- and post-2021 happiness/trust values are not directly comparable.
- **SAIPE 1996 uncertainty:** Model-based estimates benchmarked to the 1990 census carry higher uncertainty than post-2005 estimates.
- **State violent crime (1996):** UCR 1996 state data is PDF-only and was not extracted. UCR 2019 state table is available.
- **Deferred indicators:** Working hours (BLS blocked), healthcare costs (MEPS inaccessible), intergenerational mobility (different analytical frame).

---

## Tools and Technologies

Python · Pandas · GeoPandas · Plotly · Kaleido · Quarto · SCSS

---

## License

Original written content, documentation, and visualizations: [CC BY 4.0](LICENSE.md)  
Source code: [MIT License](LICENSE-CODE.md)

Third-party data are subject to their respective licenses. The General Social Survey data are courtesy of NORC at the University of Chicago and are not included in this repository.

## Author

Bryan Johns, January 2027  
[bryan.johns@informedwanderer.com](mailto:bryan.johns@informedwanderer.com) | [LinkedIn](https://www.linkedin.com/in/b-johns/) | [GitHub](https://github.com/johbry17) | [Portfolio](https://informedwanderer.com)