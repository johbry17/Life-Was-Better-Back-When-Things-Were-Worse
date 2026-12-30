# Scope Decision Memo: Life Was Better Back When Things Were Worse

**Date:** 2026-11-29  
**Phase:** 2 — Expanded Acquisition and Scope Finalization  
**Status:** Foundation complete; publication-ready data acquired

---

## 1. What Was Already Present (Phase 1)

The initial phase produced:
- Six-indicator framework with national historical comparisons (CPS income, NCHS life expectancy, BJS NCVS crime, CPS education, GSS happiness, TIGER/Line geography)
- Five preliminary processed datasets covering national trends
- State life expectancy 2022 from NVSR 74-12 (51 state files)
- GSS happiness extraction from the full cumulative file

**Gaps identified:** No ACS state-level data (required API key); no housing data acquired; life expectancy gap 2019–2021; Gini and poverty not processed; well-being covered happiness but not social trust.

---

## 2. What Was Newly Acquired (Phase 2)

### New raw data files
| Source | Files | Purpose |
|--------|-------|---------|
| ACS B19013 (Census API) | 1 combined CSV | State median HH income 2005–2024 |
| ACS B25070 (Census API) | 1 combined CSV | State renter housing cost burden 2005–2024 |
| ACS B25091 (Census API) | 1 combined CSV | State owner housing cost burden 2005–2024 |
| ACS B15003 (Census API) | 1 combined CSV | State BA+ attainment 2008–2024 |
| NVSR 70-19, 71-01, 72-12 | 9 Excel files | National life tables 2019, 2020, 2021 |
| CPS H-08B | 1 Excel | State income 3-year moving average |
| SCF 2025 real historical | 1 Excel (2.5 MB) | Family net worth 1989–2025 (real 2025 $) |
| P60-282 tableA3, A5 | 2 Excel files | Gini + income quintile shares 1967–2023 |
| CPS hstpov2 | 1 Excel | National poverty rate 1959–2025 |
| CPS Gini ie2 | 1 CSV + XLS | Individual earnings inequality (note: worker-level, not household) |
| SAIPE est23us | 1 XLS | State poverty + income 2023 |
| SAIPE est95us | 1 dat | State poverty + income 1995 (supplement to 1996) |
| NVSR 75-1 Table.xlsx | 1 Excel | NVSR supplemental drug coding table (not useful) |

---

## 3. What Was Processed and Validated

### Processed datasets created or updated

| File | Rows | Key 1996 value | Key Recent value |
|------|------|----------------|-----------------|
| `national_life_expectancy_1900_2023.csv` | 121 | 76.1 yrs (1996) | 78.4 yrs (2023) |
| `state_life_expectancy_2022.csv` | 51 | — | 72.2–80.0 yrs (2022) |
| `ncvs_violent_victimization_1993_2023.csv` | 30 | 64.7/1,000 (1996) | 22.5/1,000 (2023) |
| `education_attainment_national_1947_2025.csv` | 70 | 23.6% (1996) | 38.6% (2024) |
| `gss_happiness_national_1972_2024.csv` | 35 | 89.5% happy (1996) | 79.7% (2022) |
| `gss_social_trust_national_1972_2024.csv` | 30 | 33.6% trust (1996) | 24.8% (2024) |
| `poverty_rate_national_1959_2025.csv` | 66 | 13.7% (1996) | 11.1% (2023) |
| `income_inequality_quintiles_1967_2023.csv` | 57 | 90/10 ratio=8.76 (1996) | 10.22 (2023) |
| `scf_family_net_worth_1989_2025.csv` | 13 | $122K median (1995) | $216K (2025) |
| `acs_state_income_2005_2024.csv` | 988 | — (ACS starts 2005) | $77,719 median (2023) |
| `acs_state_renter_burden_2005_2024.csv` | 988 | — | varies by state |
| `acs_state_owner_burden_2005_2024.csv` | 988 | — | varies by state |
| `acs_state_education_2008_2024.csv` | 832 | — (ACS starts 2008) | 36.2% BA+ (2023) |
| `saipe_state_comparison_1996_2023.csv` | 52 | poverty+income by state | poverty+income by state |
| `homicide_rate_national_1996_2019.csv` | 24 | 7.4/100k (1996) | 5.0/100k (2019) |
| `infant_mortality_national_1950_2022.csv` | 46 | 7.3/1,000 (1996) | 5.6/1,000 (2022) |
| `traffic_fatalities_national_1975_2023.csv` | 15 | 1.69/100M VMT (1996) | 1.37/100M VMT (2022) |

### Key findings from validation

- **CPS vs. ACS income divergence:** The 2023 CPS ASEC median household income ($80,610, from P60-282) differs from the 2023 ACS 1-year median ($77,719). These are different surveys with different reference periods. The CPS measures income in calendar year 2023 (collected March 2024); the ACS measures income in the 12 months preceding the interview throughout 2023. Both are correct for their own purposes; they should not be presented as the same measure.
- **ACS B15003 starts 2008:** Educational attainment table B15003 was not available in the ACS API for 2005–2007. CPS national data covers 1947–2025 and is the primary source for the full historical trend.
- **GSS weight variables confirmed:** In the gss7224_r3a.dta (2024 release), `WTSSALL` is populated for 1972–2018 and `WTSSPS` for 2021–2024. The GSS README notes "very important methodological changes" in the 2024 round. The 2021 GSS introduced a panel+cross-section design with new weighting. The switch from WTSSALL to WTSSPS is a real discontinuity; some of the apparent decline in happiness after 2018 reflects this methodological change.
- **SAIPE median income:** The SAIPE 2023 state median income ($77,719 for US) matches ACS exactly — SAIPE uses ACS data as an input. For state comparisons, SAIPE is appropriate for 1996 (model-based) vs. ACS-derived 2023.

---

## 4. What Was Deferred and Why

| Indicator | Decision | Reason |
|-----------|----------|--------|
| Working hours (BLS) | **Deferred** | BLS.gov returns 403 to all requests; FRED requires API key; no accessible download identified in this session |
| Healthcare out-of-pocket (MEPS) | **Deferred** | meps.ahrq.gov domain not resolvable in this environment; not accessible |
| State life expectancy 1996 | **Documented, not acquired** | Requires CDC WONDER age-specific mortality queries + life table construction; 2-4 hours of additional work |
| FARS microdata (traffic, state-level) | **Deferred to Phase 3** | National summary data acquired from NHTSA published values; FARS 2022 CSV = 34MB; state-level traffic comparison is a Phase 3 addition |
| Intergenerational mobility (Opportunity Insights) | **Deferred** | Measures outcomes across birth cohorts, not current living conditions; a separate analytical frame |
| AHS 1995 housing cost burden | **Deferred** | Pre-1997 AHS summary tables are PDF-only; microdata in legacy ASCII format; not proportionate to effort for a single historical data point |
| Higher education costs | **Deferred** | Multiple non-harmonized sources; substantial harmonization required |
| Childcare affordability | **Deferred** | No clean historical state comparison identified |
| Loneliness/social isolation | **Deferred** | No reliable 1996 baseline at comparable scale |
| World Happiness Report | **Deferred** | US coverage only from 2005/2006 |

---

## 5. Indicator Status Summary

### National historical comparisons: fully defensible

| Indicator | 1996 | Recent | Improvement? |
|-----------|------|--------|-------------|
| Median HH income (real) | $67,980 (2025$) | $87,460 (2025 CPS) | ✅ +29% (chain-weighted) / +20% (CPI-U) |
| Life expectancy | 76.1 yrs | 78.4 yrs (2023) | ✅ +2.3 yrs |
| Violent victimization (NCVS) | 64.7/1,000 | 22.5/1,000 (2023) | ✅ –65% |
| Bachelor's degree rate | 23.6% | 38.6% (2024) | ✅ +63% |
| Happiness (GSS) | 89.5% | 79.7% (2022)* | ❌ –10 pts* |
| Poverty rate (CPS) | 13.7% | 11.1% (2023) | ✅ –2.6 pp |
| Income inequality (90/10) | 8.76 | 10.22 (2023) | ❌ Worsened |
| Family net worth (median, real) | $122K (1995) | $216K (2025) | ✅ +77% |
| Infant mortality | 7.3/1,000 | 5.6/1,000 (2022) | ✅ –23% |
| Homicide rate (UCR) | 7.4/100k | 5.0/100k (2019) | ✅ –32% |
| Traffic fatalities (per VMT) | 1.69/100M | 1.37/100M (2022) | ✅ –19% |
| Social trust (GSS) | 33.6% | 24.8% (2024) | ❌ –9 pts |

*GSS methodological break at 2021; some decline may be real, some may be method effect

### State-level historical comparisons: limited (ACS era only)

| Indicator | Historical | Recent | State data quality |
|-----------|-----------|--------|-------------------|
| Income (median HH) | SAIPE 1996 (model-based) | ACS 2023 | Moderate (SAIPE ≠ ACS) |
| Poverty rate | SAIPE 1996 | SAIPE 2023 | Good (consistent method) |
| Housing cost burden (renter) | ❌ Not available pre-2005 | ACS 2023 | ACS era only |
| Housing cost burden (owner) | ❌ Not available pre-2005 | ACS 2023 | ACS era only |
| Educational attainment | ❌ ACS starts 2008 | ACS 2023 | ACS era only |
| Life expectancy | ❌ Requires CDC WONDER | NVSR 2022 | Current snapshot only |
| Violent crime | UCR 2019 | UCR 2019 | 2019 snapshot; 1996 in PDF |

### Geographic snapshots (single point, no historical comparison)

- State life expectancy 2022 (NVSR 74-12): full 50 states + DC
- State poverty rate + median income 2023 (SAIPE): full 50 states + DC + territories
- State housing cost burden 2005–2023 (ACS): trend available 2005–2023, no pre-2005

---

## 6. Recommended Final Indicator Set

### Core indicators: invest in full analysis

1. **Real Median Household Income** — National trend 1967–2023 (CPS) + State trend 2005–2023 (ACS). Geographic divergence is a central analytical question.

2. **Housing Affordability** — Renter and owner cost burden by state, 2005–2023 (ACS). Cannot compare to 1996 at state level, but the current geography is rich and the national trend can reference AHS historical context.

3. **Life Expectancy** — National trend 1960–2023 including COVID arc. State snapshot 2022. Flag the COVID dip prominently.

4. **Violent Victimization** — NCVS national 1993–2023 (dramatic story: –65%). UCR state-level 2019. Best single improvement indicator.

5. **Educational Attainment** — National trend 1947–2024 (CPS) + State 2008–2023 (ACS). Clean, well-measured, unambiguous improvement.

6. **Happiness** — GSS national 1972–2024. Headline contrast with material improvements. Document methodological break clearly.

### Supporting indicators: include in shorter sections

7. **Poverty Rate** — National 1959–2025 + State comparison 1996/2023 (SAIPE). Shows that gains did reach the bottom, though modestly.

8. **Family Net Worth (Wealth)** — SCF national 1989–2025. Median up 77% but mean up much faster — wealth concentration story.

9. **Income Inequality** — P60-282 quintile shares 1967–2023 and 90/10 ratio. Top quintile share: 47.9% (1996) → 50.4% (2023). Modest but consistent rise.

10. **Social Trust** — GSS TRUST national 1972–2024. 46% (1972) → 33.6% (1996) → 24.8% (2024). Dramatic decline over five decades. Document GSS limitations.

11. **Infant Mortality** — NCHS national 1950–2022. Clear improvement: 7.3 → 5.6/1,000.

### Safety indicators: include as a grouped section

12. **Violent Victimization** (NCVS, see above — Core #4)
13. **Homicide Rate** (UCR national 1996–2019, 7.4 → 5.0/100k)
14. **Traffic Fatalities** (NHTSA 1975–2023, 1.69 → 1.37 per 100M VMT)

Group these as "safety and risk" to show broad improvement across crime, murder, and traffic — one of the strongest areas of genuine progress.

### Geographic indicators: map-focused analysis

The income–housing affordability divergence is the strongest geographic question: some states gained income without affording housing; others show different patterns. Requires ACS 2023 state data for both income and housing.

### Deferred: future publications

- State life expectancy change (requires CDC WONDER work)
- Working hours
- Healthcare costs
- Intergenerational mobility

---

## 7. The Narrative Framework

Based on all validated data, the indicators separate into three clear groups:

**What genuinely improved:**
- Safety (dramatic: crime –65%, traffic fatalities –19%, homicide –32%)
- Health (life expectancy +2.3 yrs, infant mortality –23%)
- Material living standards (income +29% real, education +63%, poverty down modestly)
- Wealth (net worth median up 77% in real terms)

**What genuinely deteriorated:**
- Subjective well-being (happiness down ~10pp; note method caveat)
- Social trust (down 9pp since 1996, 21pp since 1972 peak)
- Income inequality (top quintile share up 2.5pp; 90/10 ratio up from 8.76 to 10.22)

**What is mixed or ambiguous:**
- Housing affordability: incomes rose, but housing costs rose faster in many markets; state-level divergence is large
- Poverty: improved nationally but several states worsened
- Traffic fatalities: per-VMT rate improved significantly, but raw deaths are similar to 1996 levels due to increased driving

**The core paradox (revised after Phase 3):** The original framing — "material conditions improved but people feel worse" — is now understood to be incomplete. Drug overdose deaths increased fivefold from 1999 to 2022, and 13 states saw life expectancy decline since 1996. The "paradox" isn't simply that people feel worse than the statistics suggest; for a substantial minority of Americans in specific communities and regions, the statistics themselves are worse. The more accurate framing is: national averages improved substantially, but those averages mask profound geographic and social divergence.

---

## 8. Unresolved Methodological Decisions (Updated)

1. **Which income measure to lead with?** CPS P60-282 ($80,610) or ACS B19013 ($77,719) for the 2023 comparison? **Resolved:** CPS for the national historical trend; ACS for state comparisons. Do not mix in a single trend chart.

2. **GSS happiness 2021+ methodological break.** **Resolved:** The defensible pre-2021 decline is 2.4pp (89.5%→87.1%). Post-2021 figures are presented with explicit redesign labeling and not combined with pre-2021 for magnitude claims.

3. **Traffic fatality denominator.** **Resolved:** Per-VMT as primary measure.

4. **Housing 1996 baseline.** **Resolved:** Present as 2005–2023 trend only, with explicit limitation note.

5. **Homicide: UCR or CDC NVSS?** **Resolved:** UCR for consistency with safety indicators.

6. **Income deflator (new).** **Resolved:** Chain-weighted C-CPI-U/R-CPI-U-RS gives +29% real gain 1996→2025. CPI-U gives approximately +20%. Both are presented in Methods. The previously cited 71% figure was an error.

7. **Drug overdose 1996 baseline (new).** The CDC WONDER series starts at 1999. The 1996 rate is estimated from published CDC reports (~4–5/100k). This limitation is documented explicitly.

---

## 9. Phase 3 New Indicators (Added December 2026)

| Indicator | Decision | Reason |
|-----------|----------|--------|
| Drug overdose deaths | **Added** | Fundamental counterpoint to safety narrative; fivefold increase 1999–2022 is the most significant deterioration in any indicator |
| Suicide rate | **Added (supporting)** | Complements drug overdose in "deaths of despair" framing |
| State life expectancy change (USMDB) | **Added** | Fills the critical state-level historical gap; reveals 13 states with declining LE |
| Food security (CPS-FSS) | **Added** | Objective indicator with 1998 baseline; shows cyclical pattern, not simple improvement |
| World Happiness Report ranking | **Added (supporting)** | Corroborates GSS happiness trend; US fell from #11 to #23 in international ranking |
| NDCP childcare prices | **Context only** | No 1996 baseline; covers 2008–2022; mentioned in text but no chart |
| College tuition (NCES) | **Context only** | Multi-section Excel too complex to parse reliably; mentioned in text but no chart |
| MEPS healthcare costs | **Documented and preserved** | Microdata (codebooks + PUFID) preserved in `data/raw/healthcare_cost/meps_docs/`; macro story captured by CMS NHE25 |
| FARS state traffic data | **Deferred** | National trend sufficient; state-level adds marginal value |
| BLS working hours | **Added (FRED series)** | AWHNONAG and CEU0500000007 historical series 1964–2026 acquired from FRED and preserved |

---

## 10. Phase 4 Final Publication Decisions (Added December 2026)

| Indicator | Decision | Reason |
|-----------|----------|--------|
| NHE healthcare spending | **Added** | CMS NHE25 aggregate: 89% real per capita growth 1996–2023; share of GDP 13.3% → 17.6% |
| OECD working hours international | **Added** | US works 466 hrs/yr more than Germany; important context for well-being paradox |
| MEPS out-of-pocket costs | **Preserved, deferred** | Microdata documented; full extraction requires fixed-width parsing of 1996 ASCII PUF; macro story covered |
| State LE change map | **Fixed** | Colorscale bug corrected: zmid=0 caused neutral zone to swallow all data; fixed with explicit zmin=-3, zmax=9 |
| Food security | **Retained as supporting** | Cyclical pattern noted; not presented as either improvement or deterioration |
| Working hours national trend | **Processed, not featured** | Minimal change (-0.6 hrs/wk 1996–2024) insufficient for main narrative; OECD international gap is the story |

