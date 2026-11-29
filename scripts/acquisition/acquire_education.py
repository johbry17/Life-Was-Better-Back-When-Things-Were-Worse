"""
Acquire educational attainment data for Life Was Better project.

Sources:
  - CPS hst_attain01.xlsx: Table A-1 historical time series, 1947-2025
    (national; both sexes, 25+; bachelor's degree or more)
  - CPS hst_attain02.xlsx: Table A-2 (sex breakdown)
  - CPS hst_attain03.xlsx: Table A-3 (race/Hispanic breakdown, by state subset)
  - CPS hst_attain04.xlsx: Table A-4 (additional breakdowns)
  - CPS 1996 P20-493 tab06.txt: Cross-tabulated attainment data for 1996
  - CPS 2024 attain01-09: Detailed 2024 educational attainment tables

Census API (requires CENSUS_API_KEY):
  - ACS 1-year B15003: Educational attainment for population 25+, all states
    Variable sum for bachelor's+: B15003_022E + B15003_023E + B15003_024E + B15003_025E
    Denominator: B15003_001E (total population 25+)
    Available from 2005 (all states) through 2023.

Key comparability note:
  - 1991 methodology change: before 1992 CPS, question asked highest GRADE completed
    (continuous); from 1992 onward, highest DEGREE received (categorical).
    1995/1996 data use post-1991 methodology and are directly comparable to current data.

Usage:
  python scripts/acquisition/acquire_education.py
"""

import os, sys, requests
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, ACQUISITION_DATE

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "education"
RAW.mkdir(parents=True, exist_ok=True)

HIST_BASE = "https://www2.census.gov/programs-surveys/demo/tables/educational-attainment/time-series/cps-historical-time-series/"
DETAIL_1996 = "https://www2.census.gov/programs-surveys/demo/tables/educational-attainment/1996/p20-493/"
DETAIL_2024 = "https://www2.census.gov/programs-surveys/demo/tables/educational-attainment/2024/cps-detailed-tables/"

DOWNLOADS = [
    # Historical time series (all years, national)
    (f"{HIST_BASE}hst_attain01.xlsx", RAW / "hst_attain01.xlsx",
     "CPS Table A-1: Education attainment by sex (25+), 1947-2025"),
    (f"{HIST_BASE}hst_attain02.xlsx", RAW / "hst_attain02.xlsx",
     "CPS Table A-2: Education attainment by race/origin (25+), historical"),
    (f"{HIST_BASE}hst_attain03.xlsx", RAW / "hst_attain03.xlsx",
     "CPS Table A-3: Education attainment by race/sex (25+), historical with state data"),
    (f"{HIST_BASE}hst_attain04.xlsx", RAW / "hst_attain04.xlsx",
     "CPS Table A-4: Additional education attainment breakdown, historical"),
    # 1996 P20-493 tables
    (f"{DETAIL_1996}tab06.txt", RAW / "cps1996_p20_493_tab06.txt",
     "CPS P20-493 Table 6: Education attainment cross-tabulation, March 1996 CPS"),
    (f"{DETAIL_1996}tab14.txt", RAW / "cps1996_p20_493_tab14.txt",
     "CPS P20-493 Table 14: Education attainment summary, March 1996 CPS"),
]

# 2024 detailed tables (9 demographic breakdowns of Table A-1)
for n in range(1, 10):
    DOWNLOADS.append((
        f"{DETAIL_2024}attain01_2024_{n}.xlsx",
        RAW / f"cps2024_attain01_{n}.xlsx",
        f"CPS 2024 detailed Table 1 part {n}: Educational attainment 2024",
    ))


def main():
    print("=" * 60)
    print("Acquiring EDUCATION data")
    print("=" * 60)
    session = requests.Session()
    for url, dest, label in DOWNLOADS:
        download(url, dest, label, session=session)

    # ACS state-level (requires Census API key)
    api_key = os.getenv("CENSUS_API_KEY", "")
    if api_key:
        _acquire_acs_education(api_key, session)
    else:
        print("\n  NOTE: Set CENSUS_API_KEY in .env to download ACS state-level education (B15003)")
        print("  API call: B15003_001E,B15003_022E-B15003_025E for all states, 2005-2023")

    print("\nDone.")


def _acquire_acs_education(api_key, session):
    print("\n  ACS B15003: State educational attainment")
    for year in range(2005, 2024):
        dest = RAW / f"acs1_b15003_state_educ_{year}.json"
        if dest.exists():
            print(f"  SKIP: {dest.name}")
            continue
        vars_str = "NAME,B15003_001E,B15003_022E,B15003_023E,B15003_024E,B15003_025E"
        url = (f"https://api.census.gov/data/{year}/acs/acs1"
               f"?get={vars_str}&for=state:*&key={api_key}")
        download(url, dest, f"ACS 1-year B15003 state education {year}", session=session)


if __name__ == "__main__":
    main()
