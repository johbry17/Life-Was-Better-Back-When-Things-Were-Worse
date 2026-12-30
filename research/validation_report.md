# Validation Report — Phase 2

**Project:** Life Was Better Back When Things Were Worse
**Date:** 2026-11-29
**Phase:** 2 — Expanded acquisition and validation

This report supersedes the Phase 1 validation report.

---

## 1. Files Acquired

112 raw files, 68 MB total. See data/metadata/acquisition_manifest.csv.

Processed datasets created: 18 files in data/processed/.

---

## 2. Indicator Validation

### Income

**CPS H-05 national historical:** 430 rows, 1967-2025. 1996 and 2023 confirmed present.
2023 CPS real median HH income: **$80,610** (from P60-282 tableA3, 50th percentile).

**CPS vs. ACS divergence (documented):**
- ACS 2023 B19013 US: **$77,719**
- CPS 2023 P60-282: **$80,610**
Different surveys, different reference periods. Do not combine in a single trend chart.
ACS is used for state comparisons (2005+); CPS for the national trend (1967-present).

**ACS B19013 (state, 2005-2024):** 988 rows. Negative values filtered. 2020 absent.

**SAIPE 1996 state:** 52 geographies. US poverty 13.7%, median income $35,492.
SAIPE 2023 state: 52 geographies. US poverty 12.5%, median income $77,719.
NOTE: Several states show poverty rate INCREASES 1996-2023 (IN +2.9pp, NV +2.6pp, WI +1.9pp).
SAIPE 1996 estimates are model-based and benchmarked to the 1990 decennial census.

---

### Housing

**ACS B25070 renter burden (2005-2024):** 988 rows. 30%+ and 50%+ measures calculated.
"Not computed" (B25070_011E) correctly excluded from denominator.

**ACS B25091 owner burden (2005-2024):** 988 rows. Mortgage and no-mortgage holders combined.

**Critical gap:** No 1996 state housing cost burden data. ACS started 2005.
AHS 1995 national renter burden (~25-27% cost-burdened) is published but PDF-only; not extracted.
Housing analysis limited to 2005-2023 ACS trend.

---

### Health: Life Expectancy

**National 1900-2023 (121 rows):**
- COVID arc: 2019=78.85, 2020=76.99, 2021=76.37, 2022=77.46, 2023=78.42
- 1996: **76.1 years** | 2023: **78.42 years**
All values match NCHS published figures.

**State 2022 (51 geographies):** Range 72.2 (WV) to 80.0 (HI).
HI, MA, NJ highest; WV, MS, KY lowest.

**State 1996:** Not acquired. Requires CDC WONDER Compressed Mortality File queries.

---

### Safety: NCVS

**National 1993-2023 (30 rows):**
- 1996: **64.7/1,000** (CI: 59.6-69.9) | 2023: **22.5/1,000** (CI: 20.4-24.7)
- 2006 methodological break flagged (note_2006_break=1)
- **65% decline** in violent victimization rate

NCVS is national only; state-level not available.

---

### Safety: FBI UCR

**National (UCR 2016+2019 T1, 2000-2019):**
- Violent crime 2000: 506.5/100k | 2019: 366.7/100k
- Homicide 1996: **7.4/100k** (published UCR annual report)
- Homicide 2019: 5.0/100k
UCR->NIBRS transition documented; use 2019 as final consistent comparison year.

**State (UCR 2019 T5):** Valid Excel file. Multi-row structure requires parsing to extract state totals.

---

### Education

**CPS national 1947-2025 (70 rows):**
- 1996: **23.6% BA+** | 2024: **38.6% BA+** (+15pp, +63%)
1991 methodology change: post-1991 data (including 1996) is comparable to present.

**ACS state 2008-2024 (832 rows):**
B15003 not available 2005-2007 in Census API.
US ACS 2023: 36.2% BA+ (CPS 2023: 37.7%; small survey difference).

---

### Well-being: Happiness

**Weight variable (gss7224_r3a.dta, 2024 release):**
- WTSSALL populated for 1972-2018; WTSSPS for 2021-2024
- Other weights (WTSS, WTSSNR) all zero in this release
- GSS README warns of "very important methodological changes" in the 2024 round

**Key values:**
- 1996: **89.5%** happy | 2018: 87.1% (last pre-redesign) | 2022: **79.7%** | 2024: 79.6%
Pre-2021 trend alone shows real decline (89.5%->87.1%). Post-2021 may include method effect.

---

### Well-being: Social Trust

**GSS TRUST variable (30 rows, 1972-2024):**
- 1972: **46.3%** trust | 1996: **33.6%** | 2024: **24.8%**
- Dramatic long-term decline: -21pp since 1972; -9pp since 1996
Same weight variable approach and limitations as HAPPY.

---

### Poverty

**CPS national 1959-2025 (66 rows):**
- 1996: **13.7%** | 2023: 11.1% | 2025: 10.2%
- State comparison (SAIPE): saved in saipe_state_comparison_1996_2023.csv

---

### Income Inequality

**P60-282 Table A-5 (57 rows, 1967-2023, equivalence-adjusted):**
- 1996 top quintile share: 47.9% | 2023: 50.4%
- 1996 90/10 ratio: 8.76 | 2023: 10.22
- P60-282 Table A-3 Gini (money income): 2022=0.488, 2023=0.485

---

### Family Net Worth (SCF)

**SCF 2025 real historical, Table 4 (13 rows, 1989-2025):**
- 1995: median **$122K** | 2025: median **$216K** (real 2025 $)
- 1995: mean **$451K** | 2025: mean **$1,232K**
- Median +77%; mean +173% — wealth concentration visible
SCF family definition differs from Census household.

---

### Infant Mortality

**HUS 2020-21 + NCHS published (46 rows, 1950-2022):**
- 1996: **7.3/1,000** | 2022: **5.6/1,000**
2020-2022 from NCHS data briefs (not primary table). Source documented.

---

### Homicide

**UCR national (24 rows, 1996-2019):**
- 1996: **7.4/100k** (published value) | 2019: **5.0/100k**
1996 value from published UCR annual report (digital table starts 1997).

---

### Traffic Fatalities

**NHTSA published values (15 rows, 1975-2023):**
- 1996: **1.69/100M VMT** | 2022: **1.37/100M VMT** (-19%)
- Raw counts: 1996=42,065; 2022=42,795 (similar; VMT increased substantially)
Per-VMT rate is the appropriate normalized measure.

---

## 3. Geographic Summary

| Indicator | Nat. 1996 | Nat. Recent | State 1996 | State Recent |
|-----------|:---------:|:-----------:|:----------:|:------------:|
| Income (CPS/ACS) | ✅ | ✅ | SAIPE ⚠️ | ACS ✅ |
| Housing burden | — | ✅ | ❌ | ACS ✅ |
| Life expectancy | ✅ 76.1 | ✅ 78.4 | ❌ WONDER req. | ✅ 2022 |
| Victimization (NCVS) | ✅ 64.7 | ✅ 22.5 | ❌ | ❌ |
| Violent crime (UCR) | ✅ 506 | ✅ 2019 | PDF ⚠️ | ✅ 2019 |
| Education | ✅ 23.6% | ✅ 38.6% | ❌ | ACS 2008+ ✅ |
| Happiness (GSS) | ✅ 89.5% | ✅ 87.1% (pre-2021) | ❌ | ❌ |
| Poverty | ✅ 13.7% | ✅ 11.1% | SAIPE ✅ | SAIPE ✅ |
| Inequality | ✅ 8.76 | ✅ 10.22 | ❌ | ❌ |
| Net worth (SCF) | ✅ $122K | ✅ $216K | ❌ | ❌ |
| Social trust | ✅ 33.6% | ✅ 24.8% | ❌ | ❌ |
| Infant mortality | ✅ 7.3 | ✅ 5.6 | ❌ | ❌ |
| Homicide | ✅ 7.4 | ✅ 5.0 | PDF ⚠️ | ✅ 2019 |
| Traffic fatalities | ✅ 1.69 | ✅ 1.37 | ❌ | ❌ |
| Drug overdose deaths | 1999 baseline: 6.1/100k | ✅ 32.6 (2022); 23.1 (2024) | ❌ | ❌ |
| Suicide | 1999 baseline: 10.5/100k | ✅ 14.2 (2022) | ❌ | ❌ |
| State life expectancy | ✅ USMDB (est. ~75.8 national avg) | ✅ USMDB 2022 | ✅ USMDB 1991-2022 | ✅ USMDB 2022 |
| Food security | 1998 baseline: 11.8% (FSSTATUS not available 1996-97) | ✅ 13.5% (2023-24) | ❌ | ❌ |
| World Happiness | 2011 baseline: 7.27 (rank 11) | ✅ 6.82 (2025, rank 23) | ❌ | ❌ |

---

## 4. Phase 3 Additions (2026-12-29)

### New Processed Datasets

| Dataset | Key 1996/1999 value | Key Recent value | Notes |
|---------|--------------------|-----------------:|-------|
| `drug_overdose_national_1999_2024.csv` | 1999: 6.1/100k | 2022: 32.6; 2024: 23.1/100k | CDC WONDER, age-adjusted |
| `suicide_national_1999_2024.csv` | 1999: 10.5/100k | 2022: 14.2/100k | CDC WONDER, age-adjusted |
| `deaths_of_despair_national_1999_2024.csv` | 1999: 16.6/100k combined | 2022: 46.8/100k combined | Additive approximation |
| `state_life_expectancy_historical_1991_2022.csv` | 1996: varies by state | 2022: varies (13 states declined) | USMDB, 51 geographies |
| `food_security_national_1996_2024.csv` | 1998: 11.8% | 2023: 13.5% | IPUMS CPS-FSS; 1996-97 excluded (methodology change) |
| `world_happiness_us_2011_2025.csv` | 2011: 7.27 (rank 11) | 2025: 6.82 (rank 23) | WHR 2026 Cantril ladder, 3yr avg |

### Key Validation Findings

- **Income deflator corrected:** The previously reported 71% real income gain was an error from mixing nominal and real values across different years. Corrected to 29% (chain-weighted C-CPI-U) or 20% (CPI-U), both measured 1996→2025 in 2025 dollars.
- **State life expectancy gap confirmed:** 13 states had lower life expectancy in 2022 than in 1996 per USMDB. West Virginia: −2.4 years. The national +2.3 year improvement masks substantial geographic divergence.
- **Drug overdose magnitude:** From ~6/100k (1999) to 32.6/100k (2022) — the largest single deterioration in any indicator in this dataset. The opioid epidemic killed over 100,000 Americans annually at peak.
- **Food security cyclical, not improving:** 2023–2024 rates (13.5%) higher than pre-pandemic low (10%) and comparable to 1998–2000 baseline; not a simple improvement story.
- **GSS happiness pre-2021 reframed:** The defensible pre-2021 decline is 2.4pp (89.5%→87.1%), not the ~10pp implied by showing pre- and post-redesign data as continuous.

### Outstanding Requirements (Revised)

1. **UCR 1996 state data** — PDF extraction still pending; not material to central findings
2. **AHS 1995 housing** — PDF-only; not extracted; documented as limitation
3. **MEPS healthcare costs** — Deferred; complex microdata harmonization
4. **FARS state traffic** — Deferred; national trend adequate for central argument
5. **State drug overdose by state** — Would strengthen geographic analysis but not critical for current publication

*Phase 2 report: 2026-11-29. Phase 3 revisions: 2026-12-29. Phase 4 (publication) revisions: 2026-12-29.*

---

## 5. Phase 4 Final Publication Additions (2026-12-29)

### New Processed Datasets

| Dataset | Key 1996 value | Key Recent value | Notes |
|---------|----------------|-----------------|-------|
| `national_healthcare_expenditure_1960_2025.csv` | 1996: $3,966/capita nominal; 13.3% GDP | 2023: $14,540/capita nominal; 17.6% GDP | CMS NHE25; real 2023$ using CPI-U |
| `working_hours_national_1964_2026.csv` | 1996: 34.30 hrs/wk (AWHNONAG) | 2024: 33.72 hrs/wk | BLS/FRED monthly series → annual averages |
| `working_hours_oecd_2023.csv` | — | 2023: US 1,805 hrs/yr vs Germany 1,339 | OECD 10-country snapshot |

### New Figures

| Figure | Description | Status |
|--------|-------------|--------|
| `healthcare_spending.png` | NHE as % of GDP, 1960–2025 | New |
| `working_hours_oecd.png` | OECD bar chart, 10 countries, 2023 | New |

### State LE Change Map Bug Fix (Critical)

**Root cause identified:** The `zmid=0` parameter in `go.Choropleth` with no explicit zmin/zmax forces a symmetric colorscale range around 0. With data spanning -2.4 (WV) to +8.4 (DC), the range was set to ±8.4. The neutral (grey) zone covered changes from −2.52 to +2.52 years, placing WV's −2.43 year decline inside the neutral zone. Only NY (+3.9) and NJ (+3.5) showed non-neutral colors.

**Fix applied:** Removed `zmid=0`. Set `zmin=-3, zmax=9`. Positioned the neutral point at the correct colorscale fraction: 3/12 = 0.25 (corresponding to 0 change). This gives:
- WV (−2.43 yrs): position=0.048 → deep coral ✓
- KY (−1.30 yrs): position=0.142 → coral ✓
- Average improvement (+2.3 yrs): position=0.44 → moderate blue ✓
- DC (+8.36 yrs): position=0.947 → deep navy ✓

**Data was correct throughout.** The bug was entirely in colorscale parameterization.

### MEPS Data Preservation

The MEPS full-year consolidated household component PUF files (1996–2024, ~900 MB total) were inventoried, documented, and preserved:
- Codebooks and documentation PDFs (61 files) copied to `data/raw/healthcare_cost/meps_docs/`
- PUFID reference files (CSV and XLSX) preserved
- NHE25 Summary (CMS aggregate data) extracted from zip and preserved in `data/raw/healthcare_cost/nhe25_summary/`
- Full microdata files preserved in `data/raw/manual_extract/meps/` pending owner review and deletion decision

MEPS microdata extraction deferred due to complexity of parsing the 1996 ASCII fixed-width format. Aggregate healthcare cost story covered by CMS NHE25 data.

### Working Hours Data Preservation

- `AWHNONAG.csv` → `data/raw/labor/`
- `CEU0500000007.csv` → `data/raw/labor/`
- `oecd_avg_annual_hours_worked_1988_2024.csv` → `data/raw/labor/`

### Key Validation Findings (Phase 4)

- **State LE map data confirmed**: 51 states with valid 1996 and 2022 observations, 13 declined, 38 improved. Pivot produces correct output. Bug was visualization-only.
- **NHE real per capita growth**: 1996 $7,702 → 2023 $14,540 (2023$) = 89% real increase. Healthcare grew ~3× faster than real median HH income (29%).
- **Working hours minimal change**: AWHNONAG 1996: 34.30 hrs/wk → 2024: 33.72 hrs/wk (−0.58 hrs). OECD US: 1887 hrs/yr (1996) → 1805 hrs/yr (2023) (−4.3%).
- **US vs Germany gap**: 1,805 − 1,339 = 466 hours more per year (nearly 12 extra 40-hour weeks).
- **Income deflator note**: The 71% figure in earlier documentation was an error (mixing nominal and real values). Corrected to 29% (chain-weighted) or 20% (CPI-U).

