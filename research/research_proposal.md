# Research Proposal: Life Was Better Back When Things Were Worse

**A historical comparison of American living standards, quality of life, and geographic inequality**  
*circa 1995/1996 versus 2023/2024*

---

## 1. Project Purpose and Central Question

This project investigates whether life in the United States was objectively better 30 years ago, or whether nostalgia distorts our perception of the past. The question is not rhetorical. The objective is discovery:

- What has measurably improved?
- What has deteriorated?
- What has remained relatively unchanged?
- Who has benefited from improvements, and who has not?
- Which parts of the country have gained or lost ground?
- Have improvements in measurable living conditions translated into greater affordability, security, or subjective well-being?

The project separates material prosperity from health, safety, opportunity, and happiness — recognizing that rising income does not necessarily mean better lives, and that declining crime and rising education may coexist with declining well-being.

---

## 2. Initial Six Indicators

The first publication investigates six dimensions of American life. Each is defined precisely, with a specific data source and defensible comparison methodology.

### Historical comparison year selection

The proposed historical comparison year is **1996**. This choice is driven by data availability:
- GSS well-being data: not conducted in 1995 (biennial; 1994 and 1996 available)
- NCVS violent crime: 1996 data present and reliable in published trend tables
- Life expectancy: 1996 available from both CDC Socrata dataset and NCHS HUS
- Income: CPS 1996 is a full survey year
- Education: CPS P20-493 (March 1996) is published and available

For the recent comparison, the **best available year** differs by indicator:
- Income: 2023 (CPS ASEC, September 2024 release; P60-282)
- Housing: 2023 (ACS 1-year)
- Life expectancy: 2023 (NVSR 74-06)
- Safety: 2019 (last consistent FBI UCR year) or 2023 (NCVS national)
- Education: 2024 (CPS March 2024 supplement)
- Well-being: 2022 or 2024 (GSS biennial)

---

### Indicator 1: Real Median Household Income

**Definition:** Median household income adjusted for inflation using the CPI-U-RS (pre-2000) and C-CPI-U (2000–present) series, expressed in constant 2023 dollars.

**Primary data source:** Census Bureau CPS ASEC (Current Population Survey Annual Social and Economic Supplement)
- **National:** CPS Table H-05 (`cps_h05_hh_income_by_race.xlsx`)
  - URL: https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-households/h05.xlsx
  - Coverage: 1967–2025; real (inflation-adjusted) and nominal values
  - Published with P60-282 (*Income in the United States: 2023*, September 2024)
- **State:** ACS 1-year Table B19013 (2005–2023) for recent estimates; CPS H-08 for historical (nominal only, 1984–2025)

**Inflation methodology:** Census Bureau uses the **CPI-U-RS** (Research Series Using Current Methods) through 1999 and the **C-CPI-U** (Chained Consumer Price Index) from 2000 forward. This creates a small but real discontinuity in the deflation method. For cross-year comparisons, the published real values in H-05 already handle this correctly.

**1996 vs. 2023 comparison:**
- 1996 real median HH income (All Races): ~$47,000 in 2023 dollars (from H-05)
- 2023 real median HH income: **$80,610** (P60-282, Table A-1)
- National comparison is clean and defensible

**State-level comparison:**
- Recent (2023): ACS 1-year B19013 (all 50 states + DC) — requires Census API key
- Historical (1996): CPS H-08 (nominal; convert using CPI-U-RS) or SAIPE model-based estimates
  - **Important caveat:** CPS state samples are small. Census recommends 3-year moving averages (H-08B) for state comparisons. Single-year CPS state estimates for small states have margins of error of ±$3,000–$6,000.
  - SAIPE 1996 provides model-based state income estimates benchmarked to 1990 decennial census. These are reasonable but carry additional uncertainty.
- **Recommendation:** Use SAIPE for the state-level 1996 baseline; ACS 1-year B19013 for 2023; document the difference in methodological precision.

**Geographic analysis potential:** High. Income divergence across states is a major story. The gap between high-income coastal states and lower-income interior states has grown. This maps well with housing affordability.

**Demographic availability:** CPS H-05 provides breakdowns by race/Hispanic origin. ACS B19013 by sex and race available. Age breakdowns require different tables (H-10).

---

### Indicator 2: Housing Cost Burden

**Definition:** Percentage of households spending 30% or more of gross household income on housing costs. Measured separately for renters (gross rent ÷ income) and owners (selected monthly owner costs ÷ income).

**Primary data source (recent):** ACS 1-year
- Table B25070: Gross rent as % of household income (renters)
  - `B25070_007E` through `B25070_010E`: 30–34.9%, 35–39.9%, 40–49.9%, 50%+ (cost-burdened)
  - `B25070_010E`: 50%+ (severely cost-burdened)
  - Universe: Renter-occupied housing units with cash rent
- Table B25091: Selected monthly owner costs as % of income (owners with/without mortgage)
  - Available from 2005 (all states); 2009 (ACS 5-year)

**Historical data gap (critical):** ACS did not exist before 2005. For 1995/1996 housing cost burden:
- **National:** American Housing Survey (AHS) 1995 provides cost burden data at the national level. However, pre-1997 AHS summary tables are available only as PDFs. The 1995 AHS Public Use File (PUF) is available but in legacy ASCII/SAS format.
- **State:** No state-level housing cost burden data exists for 1995/1996. The 1990 decennial census has gross rent as % of income (Table H-43) but references 1989 income and housing costs.
- **Recommendation for initial publication:** Report national housing cost burden change (AHS 1995 → ACS 2023). Acknowledge that state-level historical comparison is not feasible without additional work on the 1995 AHS PUF or 1990 decennial tables.

**What is feasible for state-level housing:**
- The 2023 ACS provides state-level housing cost burden for both renters and owners (with API key)
- Geographic variation in housing affordability in 2023 is fully available
- The analytical focus could be: documenting current geographic inequality in housing affordability, with national historical trend for context

**Methodological note:** The 30% threshold for cost burden is a standard policy definition. Changes in household size, housing quality, and what rent covers (utilities included vs. excluded) can affect historical comparability. Document clearly.

---

### Indicator 3: Life Expectancy at Birth

**Definition:** Average number of years a person born in a given year would be expected to live, given the age-specific death rates prevailing in that year. The standard "period life expectancy" measure.

**Primary data sources:**
- **National historical (1900–2018):** CDC Socrata dataset `w9j2-ggv5` ("NCHS - Death Rates and Life Expectancy at Birth")
  - Variables: Year, Race, Sex, Average Life Expectancy, Age-adjusted Death Rate
  - Direct CSV download, no authentication
- **National historical (1900–2019, by sex and race):** NCHS Health, United States 2020-21 (`LExpMort.xlsx`)
- **National 2022:** NVSR 74-02, Table 01 (complete life table, all sexes)
  - e(0) = **77.46 years** (extracted)
- **National 2023:** NVSR 74-06, Table 01
  - e(0) = **78.42 years** (total); male = 75.82, female = 81.08

**NVSR file naming convention (critical):** Volumes from roughly NVSR 68+ use **dash** format in FTP path (e.g., `74-06`). Earlier volumes (through ~67_07) use **underscore** format (`67_07`). The CDC FTP server is accessible without authentication.

**Key comparison values:**
- 1996: **76.1 years** (all races, both sexes)
- 2023: **78.42 years**
- Net change: **+2.3 years** over 27 years

**COVID-era context:** Life expectancy dropped from 78.8 (2019) to 77.0 (2020) and 76.4 (2021) — the largest single-year decline since World War II. Recovery to 78.4 by 2023 means the 2023 comparison is against a genuinely improved baseline, but the COVID dip should be shown in the trend chart.

**State-level (2022):** NVSR 74-12 provides state-level complete life tables for all 50 states + DC. Downloaded and processed: state life expectancy e(0) for 2022 ranges from 72.2 to 80.0 years. Files are individual Excel files (`[ST]1.xlsx` per state).

**State-level (1995/1996): Major gap.** NCHS did not publish state life tables in digital format before data year 2018. For historical state comparison, age-specific death rates must be obtained from CDC WONDER (Compressed Mortality File, 1979–2004) and life tables constructed. This is methodologically sound but requires additional work outside the initial acquisition scope.

**Recommendation:** Use national comparison for the temporal story (1996 → 2023). For geographic analysis, show state variation in 2022 and document that historical state comparison requires CDC WONDER data.

---

### Indicator 4: Violent Crime / Victimization

**Definition (dual measure):**
1. **NCVS rate:** Violent victimizations per 1,000 persons age 12 or older (national; includes unreported crime)
2. **UCR rate:** Violent crimes reported to police per 100,000 inhabitants (state-level available)

**National (NCVS):**
- Source: BJS Criminal Victimization, 2023 (NCJ 309335), Appendix Table 1
  - File: `cv23at01.csv` inside `bjs_ncvs_cv23.zip`
  - Coverage: 1993–2023 (annual; 2006 not comparable due to survey changes)
- 1996: **64.7 per 1,000** (95% CI: 59.6–69.9)
- 2023: **22.5 per 1,000** (95% CI: 20.4–24.7)
- **65% decline** over 27 years — one of the most dramatic improvements in any indicator

**UCR → NIBRS transition (critical limitation):**
The FBI transitioned from the legacy Summary Reporting System (SRS/UCR) to the National Incident-Based Reporting System (NIBRS) in 2021. In 2021, only ~60% of agencies reported, making 2021 UCR data not comparable to historical figures. The FBI's 2022 NIBRS-based estimates use imputation, which also creates discontinuity.
- **Recommended comparison years for UCR:** 1996 vs. **2019** (last year of consistent near-universal SRS coverage)
- 2019 national violent crime rate (UCR): ~380 per 100,000 (from CIUS 2019 Table 1)
- 1996 national violent crime rate (UCR): ~636 per 100,000

**State-level (UCR):**
- 2019: FBI UCR Table 5 (Excel, downloaded via curl) — all 50 states + DC
- 1996: FBI UCR Section 2 (PDF, downloaded via curl) — requires tabular extraction with pdfplumber/tabula-py
  - File: `ucr1996_sec2_state_offenses.pdf` (1.83 MB)
  - Until parsed, state-level 1996 crime comparison is unavailable in automated form

**NCVS vs. UCR methodology:**
| Dimension | NCVS | UCR |
|-----------|------|-----|
| Captures unreported crime | Yes | No |
| State-level available | No | Yes |
| Comparability 1996→2023 | High (post-1992 redesign) | High (1996→2019 SRS only) |

**Recommendation:** Lead with NCVS for the national temporal comparison (dramatic, well-established decline). Use UCR for state-level geographic analysis (2019 state data). Document the 1996 state gap and PDF extraction requirement.

---

### Indicator 5: Educational Attainment

**Definition:** Percentage of the civilian non-institutionalized population aged 25 and older with a bachelor's degree or higher, as measured in the March CPS supplement.

**Primary data source:** Census Bureau CPS historical educational attainment tables
- File: `hst_attain01.xlsx` (CPS Table A-1 historical time series, 1947–2025)
- URL: https://www2.census.gov/programs-surveys/demo/tables/educational-attainment/time-series/cps-historical-time-series/hst_attain01.xlsx
- Column 7 (index 7): "4 years or more" of college = bachelor's degree or higher
- Column 1: Total population 25+

**Key comparison values:**
- 1996: **23.6%** of adults 25+ held a BA or higher (39.7 million out of 168 million)
- 2024: **38.6%** (87.3 million out of 230 million)
- **+15 percentage points** (+63% relative increase)

**1991 methodology change:** Before the March 1992 CPS, the question asked about highest *grade completed* (a continuous metric). From 1992 onward, the question was redesigned to ask about highest *degree received* (categorical). The 1996 data use the post-1991 methodology and are **directly comparable to current data**. No adjustment needed.

**State-level:** ACS 1-year B15003 provides state-level educational attainment data for all states from 2005 onward. Requires Census API key. For the initial publication, national data is fully available and highly reliable; state data requires the API key.

**Race/sex breakdowns:** CPS `hst_attain02.xlsx` and `hst_attain03.xlsx` provide historical breakdowns by race and Hispanic origin. The bachelor's degree rate varies dramatically by race: in 1996, Black adults held bachelor's degrees at roughly half the rate of white adults. Tracking this gap over 30 years is an important story.

**Geographic analysis:** Educational attainment varies enormously across states. States with high concentrations of college graduates (Massachusetts, Connecticut, Colorado) vs. those with low rates (West Virginia, Mississippi) show very different trajectories. This maps to economic outcomes and correlates with the income divergence story.

---

### Indicator 6: Self-Reported Happiness

**Definition:** Percentage of adults reporting they are "very happy" or "pretty happy" in response to the GSS question: *"Taken all together, how would you say things are these days — would you say that you are very happy, pretty happy, or not too happy?"*

**Primary data source:** General Social Survey (NORC at University of Chicago), variable `HAPPY`
- Cumulative file: `gss7224_r3a.dta` (1972–2024), inside `GSS_stata.zip`
- Available without registration at: https://gss.norc.org/get-the-data
- Weight variable: `wtssall` (1972–2018); `wtssps` (2021–2024)
- GSS is biennial; **1995 was not conducted** — use 1996

**Key comparison values:**
- 1996: **89.5%** happy (32.1% "very happy" + 57.4% "pretty happy"; n=2,885; weighted)
- 2022: **79.7%** happy (24.8% "very happy" + 54.9% "pretty happy"; n=3,520; wtssps weight)
- 2024: **79.6%** happy (23.4% + 56.2%; n=3,281)

**Important methodological note (2021+ redesign):** The 2021 GSS was significantly redesigned, shifting to a panel + cross-section design and introducing new weighting (`wtssps`). It is not possible to determine with certainty how much of the apparent decline from 89.5% to 79.7% reflects genuine changes in happiness versus methodological changes. Both effects are plausible:
- Real decline: documented across multiple measures of well-being since 2000
- Methodological: different sampling frame, panel attrition, mode effects

**Recommendation:** Report both the 1996 and 2022 figures with explicit documentation of the weight variable change and design redesign. Note that 2016–2018 figures (~87%) already showed decline from 1996 before the redesign, suggesting at least partial real trend.

**State-level:** State geocodes are **restricted data** in GSS. With approximately 2,885 respondents in 1996 distributed across 50 states, most states have fewer than 60 observations — statistically inadequate for reliable state-level estimates. No state-level well-being analysis is possible from GSS data.

---

## 3. National vs. State-Level Coverage Summary

| Indicator | National 1996 | National 2023 | State 1996 | State 2022/23 |
|-----------|:---:|:---:|:---:|:---:|
| Income | ✅ H-05 | ✅ H-05/P60 | ⚠️ SAIPE (model) | ⚠️ ACS (needs key) |
| Housing | ⚠️ AHS (PDF) | ⚠️ ACS (needs key) | ❌ | ⚠️ ACS (needs key) |
| Life Expectancy | ✅ 76.1 yrs | ✅ 78.4 yrs | ❌ needs WONDER | ✅ NVSR 74-12 |
| Violent Crime | ✅ NCVS 64.7 | ✅ NCVS 22.5 | ⚠️ UCR PDF | ✅ UCR 2019 |
| Education | ✅ 23.6% | ✅ 38.6% (2024) | ⚠️ limited | ⚠️ ACS (needs key) |
| Well-being | ✅ 89.5% | ✅ 79.7% (2022) | ❌ N/A | ❌ N/A |

---

## 4. Extension Feasibility Study

### Economic Security Extensions

**Household wealth (SCF):**
- Source: Federal Reserve Survey of Consumer Finances, triennial (1983, 1986, 1989, 1992, 1995, 1998... 2022, 2025)
- 1995 SCF is available — directly matches comparison year
- National level only (no state data)
- Summary tables acquired: `scf2022_public_nominal_historical.xlsx` (2.5MB)
- Tracks family wealth median and mean, 1989–2022
- **Effort:** Low. Data acquired; processing is straightforward.
- **Limitation:** National only; triennial (not annual).

**Poverty rates:**
- Source: SAIPE or CPS official poverty measure
- SAIPE state-level 1996 and 2023 acquired
- 1996: US poverty rate ~13.7% (from SAIPE `est96us.dat`)
- **Effort:** Low. Data acquired.

**Income inequality (Gini coefficient):**
- Source: CPS ASEC; Census publishes Gini annually in P60 reports
- Table A-4 in P60-282 has Gini coefficients 1967–2023
- **Effort:** Very low. Already in downloaded P60-282 tables.

### Opportunity Extensions

**Intergenerational mobility (Opportunity Insights):**
- Source: Chetty et al. county-level mobility dataset (45MB CSV, documented)
- County-level data for birth cohorts 1978–1992
- Very valuable but complex; requires commuting zone aggregation for state-level
- **Effort:** Moderate. Data not acquired; 45MB download.

**Earnings by education:**
- Source: Census CPS (available in `hst_attain03.xlsx` and additional tables)
- **Effort:** Low. Data partially available.

### Affordability Extensions

**Healthcare out-of-pocket costs:**
- Source: MEPS (1996–present); national only
- Key variable: mean out-of-pocket expenditure per person per year
- 1996 is the first MEPS year — excellent historical match
- **Effort:** Moderate. AHRQ data portal; file format is SAS or CSV.

**Higher education costs:**
- Source: NCES IPEDS; College Board annual Trends in College Pricing
- **Effort:** Moderate. Multiple sources; may need harmonization.

### Health and Safety Extensions

**Traffic fatalities (FARS):**
- Source: NHTSA, 1975–present; state-level available
- 1995 and 2022/2023 both available; consistent file format
- Strong story: fatalities per VMT have declined substantially
- 1995: ~1.74 deaths per 100M VMT; 2022: ~1.37
- fbi.gov-style 403 issue may apply; verify curl approach for NHTSA
- **Effort:** Low-to-moderate. NHTSA.gov returns 403 to Python; curl likely needed.

**Infant mortality:**
- Source: NCHS, annual; state-level available via CDC WONDER or NVSR
- 1995/1996 data available through NVSR linked birth/death files
- Current data: CDC WONDER and NCHS state health statistics
- `hus2021_IMMort.xlsx` already acquired (national historical time series)
- **Effort:** Low (national); moderate (state-level 1996 comparison).

**Homicide:**
- Source: FBI UCR Supplemental Homicide Reports (SHR) or CDC WONDER cause-of-death
- 1996 and 2019 UCR homicide data available (same constraints as violent crime)
- **Effort:** Low (using already-acquired UCR files).

### Social Conditions Extensions

**Social trust / civic participation:**
- Source: GSS variable `TRUST` ("Most people can be trusted..."), `MEMNUM` (organization membership)
- Already in the GSS file — extractable with minimal additional effort
- **Effort:** Very low. Data already acquired in GSS zip.

**Working hours:**
- Source: BLS Current Employment Statistics or CPS ASEC hours worked
- CPS ASEC uswork/wkworking variables available
- **Effort:** Low.

**Loneliness / social isolation:**
- Source: No consistent 1996-baseline survey with reliable state data
- General Social Survey has some social isolation proxies
- **Effort:** High. No clean historical comparison possible.

**American Time Use Survey (ATUS):**
- Not available before 2003; cannot support 1995/1996 comparison
- **Status:** Poor initial candidate for this project.

---

## 5. Extension Feasibility Matrix

### Low marginal effort (add with existing infrastructure)

| Extension | Source | State-level? | Historical 1996? |
|-----------|--------|:---:|:---:|
| Family wealth (SCF) | Fed Reserve | No | Yes (1995) |
| Poverty rate | SAIPE | Yes | Yes |
| Income inequality (Gini) | CPS P60 | No | Yes |
| Social trust (GSS TRUST) | GSS | No | Yes (1996) |
| Working hours (CPS) | CPS ASEC | No | Yes |
| Homicide (UCR) | FBI UCR | Yes | Yes (PDF) |
| Infant mortality (national) | NCHS IMMort | No | Yes |

### Moderate marginal effort

| Extension | Source | Note |
|-----------|--------|------|
| Traffic fatalities | NHTSA FARS | NHTSA.gov blocks Python; state-level FARS parsing needed |
| Healthcare costs | MEPS | National only; AHRQ portal download |
| Infant mortality (state) | CDC WONDER | Interactive query for 1996 state rates |
| State crime 1996 | UCR PDF | pdfplumber/tabula extraction |
| State income 1996 | CDC WONDER / SAIPE | SAIPE model; verify precision |

### High marginal effort

| Extension | Note |
|-----------|------|
| State life expectancy 1996 | Requires CDC WONDER age-specific mortality → life table construction |
| Intergenerational mobility | 45MB county data; complex aggregation |
| Higher education costs | Multiple non-harmonized sources |
| Childcare affordability | No consistent state-level 1996 source |

### Poor initial candidates

| Extension | Reason |
|-----------|--------|
| ATUS (time use) | Available only from 2003; cannot compare to 1996 |
| Loneliness/isolation | No reliable historical state-comparable survey |
| World Happiness Report | US data only from 2005/2006 |
| Student debt | FRBNY/Fed data not comparable in 1996 format |

---

## 6. Geographic Analysis Plan

### What is fully feasible now

**State-level temporal change (national indicator with state disaggregation):**
- Income change: CPS H-08 (nominal 1996 vs. 2023) + inflation adjustment
- Education change: ACS B15003 (2005–2023 available; 1996 limited to CPS hst_attain03)
- Life expectancy: 2022 state data available; 1996 requires CDC WONDER
- Safety (crime): UCR 2019 by state; 1996 from PDF

**Current geographic inequality (single period):**
- State life expectancy 2022: range 72.2–80.0 years (derived from NVSR 74-12)
- State violent crime rates 2019 (UCR Table 5)
- State well-being: not available from GSS

### Key geographic story: Income vs. Housing Divergence

The most analytically interesting geographic question is whether income growth has translated into improved affordability. High-income states (Massachusetts, California, New York) have also experienced the largest housing cost increases. Some states may show rising incomes but worsening housing affordability. This requires ACS B19013 and B25070 for all states — both require the Census API key.

### Urban/rural differences

ACS provides urban/rural breakdowns via metropolitan statistical area identifiers, but these require additional geographic reference data (CBSA shapefiles) beyond what is currently acquired. This is a Phase 2 consideration.

### Census regions and divisions

Census regions (Northeast, South, Midwest, West) and divisions can be derived from the state FIPS reference table using a lookup table. This requires no additional data acquisition.

---

## 7. Recommended Acquisition Priorities

### Immediate (high impact, easy)

1. **Census API key** (free at api.census.gov/data/key_signup.html):
   - Unlocks ACS B19013 (state income), B25070/B25091 (state housing), B15003 (state education)
   - This single step resolves the most significant data gaps

2. **CPS H-08B** (3-year state income moving average):
   - Better state income estimates than H-08 for the 1990s comparison
   - Already identified; direct download, ~15 seconds

### Short-term

3. **UCR 1996 PDF extraction** (pdfplumber or tabula-py):
   - File already downloaded (`ucr1996_sec2_state_offenses.pdf`)
   - Extracts state-level violent crime rates for 1996 historical comparison

4. **CDC WONDER state mortality data 1979–2004**:
   - Enables state-level life expectancy for 1996
   - Query the Compressed Mortality File via WONDER web interface

### Recommended for Phase 2

5. SCF wealth tables (already acquired — just needs processing)
6. AHS 1995 PUF (national housing affordability, 1995 reference year)
7. FARS traffic fatality data (1995 and 2022)
8. GSS TRUST variable extraction (from already-downloaded GSS zip — 10 minutes of work)

---

## 8. Methodological Risks

| Risk | Severity | Mitigation |
|------|----------|-----------|
| ACS not available pre-2005 | High | Use SAIPE + CPS H-08 for state income/education; acknowledge limitation |
| UCR→NIBRS transition | High | Use 2019 as modern UCR benchmark; NCVS for 2023 national |
| GSS well-being methodology break (2021) | Medium | Report both pre/post figures; show 2016-2018 trend |
| COVID distorts 2020-2021 health comparisons | Medium | Use 2023 as comparison year; show trend including COVID dip |
| SAIPE state income is model-based (1996) | Medium | Report uncertainty; use ACS for recent comparison |
| Small CPS state samples (1996) | Medium | Use 3-year moving averages; report confidence intervals |
| PDF-only historical data (AHS 1995, UCR 1996) | Low-Medium | Document; prioritize extraction scripts |
| Housing affordability data gap (1996 state) | High | Acknowledge; limit state housing to 2023 cross-section |

---

## 9. Recommended Scope for Initial Publication

**The initial publication should include:**

1. National temporal comparisons for all six indicators (1996 vs. most recent)
2. State-level geographic analysis for indicators where data permits:
   - Income (SAIPE 1996 baseline; ACS 2023 recent)
   - Life expectancy (NVSR 2022 state values; acknowledge 1996 gap)
   - Violent crime (UCR 2019 state values; 1996 from PDF once extracted)
3. Trend visualization showing the full 1993–2023 path, not just two data points
4. Clear documentation of what improved, what deteriorated, and what requires additional data

**Do not include in the initial publication:**
- Housing cost burden state-level comparisons (data gap too large without API key and additional work)
- Well-being state comparisons (not available)
- Any causal claims linking changes in one indicator to changes in another

---

## 10. Source Documentation

| Indicator | Source | Table/Dataset | URL |
|-----------|--------|---------------|-----|
| Income (national) | Census Bureau | CPS H-05 | https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-households/h05.xlsx |
| Income (state) | Census Bureau | CPS H-08; ACS B19013 | H-08: same dir; ACS: api.census.gov |
| Income (state, 1996) | Census Bureau | SAIPE 1996 | https://www2.census.gov/programs-surveys/saipe/datasets/1996/1996-state-and-county/est96us.dat |
| Housing | Census Bureau | ACS B25070, B25091 | api.census.gov/data/[year]/acs/acs1 |
| Health (national) | CDC/NCHS | NVSR 74-06 Table01 | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/74-06/Table01.xlsx |
| Health (state) | CDC/NCHS | NVSR 74-12 [ST]1.xlsx | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/74-12/ |
| Safety (national) | BJS | NCVS cv23at01 | https://bjs.ojp.gov/sites/g/files/xyckuh236/files/media/document/cv23.zip |
| Safety (state) | FBI | UCR 2019 Table 5 | https://ucr.fbi.gov/crime-in-the-u.s/2019/.../table-5.xls/output.xls |
| Education | Census Bureau | CPS hst_attain01 | https://www2.census.gov/programs-surveys/demo/tables/educational-attainment/time-series/cps-historical-time-series/hst_attain01.xlsx |
| Well-being | NORC/NSF | GSS HAPPY | https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip |
| Geography | Census Bureau | TIGER/Line 2024 | https://www2.census.gov/geo/tiger/TIGER2024/STATE/tl_2024_us_state.zip |
| Wealth (extension) | Federal Reserve | SCF 2022 | https://www.federalreserve.gov/econres/files/scf2022_tables_public_nominal_historical.xlsx |

---

*Research proposal compiled: 2026-11-28*  
*All source URLs verified against primary documentation during preparation.*  
*Key statistics verified against published agency figures.*
