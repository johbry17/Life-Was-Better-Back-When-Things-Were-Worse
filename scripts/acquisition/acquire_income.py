"""
Acquire income data for Life Was Better project.

Sources:
  - CPS H-05: National median household income by race/Hispanic origin, 1967-present
  - CPS H-08: State median household income, nominal dollars, 1984-present
  - CPS H-08B: State three-year moving average median HH income
  - CPS H-11AR: Income quintile shares, real (CPI-U-RS adjusted) dollars
  - P60-282 Table A-1: Income distribution, households 1967-2023
  - P60-282 Table A-2: Households by total money income 1967-2023
  - SAIPE 1995: State/county poverty and median income estimates, 1995
  - SAIPE 1996: State/county poverty and median income estimates, 1996
  - SAIPE 2023: State/county poverty and median income estimates, 2023
  - SCF 2022: Survey of Consumer Finances summary tables (wealth, nominal)

Census API (requires CENSUS_API_KEY in .env):
  - ACS 1-year B19013: State median household income, 2005-present
  - Sign up: https://api.census.gov/data/key_signup.html

Usage:
  python scripts/acquisition/acquire_income.py

All downloaded files are preserved in data/raw/income/.
"""

import os
import sys
import requests
import csv
from pathlib import Path
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, ACQUISITION_DATE

load_dotenv()

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "income"
RAW.mkdir(parents=True, exist_ok=True)

MANIFEST = []

CPS_BASE = "https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-households/"
P60_BASE = "https://www2.census.gov/programs-surveys/demo/tables/p60/282/"
SAIPE_BASE = "https://www2.census.gov/programs-surveys/saipe/datasets/"
SCF_BASE = "https://www.federalreserve.gov/econres/files/"

DOWNLOADS = [
    # CPS national historical tables
    (f"{CPS_BASE}h05.xlsx", RAW / "cps_h05_hh_income_by_race.xlsx",
     "CPS H-05: Median HH income by race/Hispanic origin, 1967-2025 (current and CPI-U-RS adjusted)"),
    (f"{CPS_BASE}h08.xlsx", RAW / "cps_h08_hh_income_by_state.xlsx",
     "CPS H-08: Median HH income by state, nominal, 1984-2025"),
    (f"{CPS_BASE}h08b.xlsx", RAW / "cps_h08b_hh_income_state_3yr.xlsx",
     "CPS H-08B: State median HH income 3-year moving average, 1986-2024"),
    (f"{CPS_BASE}h11ar.xlsx", RAW / "cps_h11ar_income_quintiles_real.xlsx",
     "CPS H-11AR: Income quintile shares, real (CPI-U-RS adjusted), 1967-2023"),
    # P60-282 (Income in the United States: 2023, pub. September 2024)
    (f"{P60_BASE}tableA1.xlsx", RAW / "p60_282_tableA1.xlsx",
     "P60-282 Table A-1: Income distribution by household type, 1967-2023"),
    (f"{P60_BASE}tableA2.xlsx", RAW / "p60_282_tableA2.xlsx",
     "P60-282 Table A-2: Households by total money income, 1967-2023"),
    # SAIPE (Small Area Income and Poverty Estimates)
    # Note: SAIPE includes model-based median HH income estimates for states and counties
    # 1990s SAIPE estimates are benchmarked to 1990 decennial census
    (f"{SAIPE_BASE}1995/1995-state-and-county/est95us.dat", RAW / "saipe_est95us.dat",
     "SAIPE 1995: State median HH income and poverty estimates (model-based, fixed-width text)"),
    (f"{SAIPE_BASE}1996/1996-state-and-county/est96us.dat", RAW / "saipe_est96us.dat",
     "SAIPE 1996: State median HH income and poverty estimates (model-based, fixed-width text)"),
    (f"{SAIPE_BASE}2023/2023-state-and-county/est23us.xls", RAW / "saipe_est23us.xls",
     "SAIPE 2023: State+county median HH income and poverty estimates (Excel)"),
    # SAIPE documentation
    ("https://www2.census.gov/programs-surveys/saipe/technical-documentation/file-layouts/state-county/1996-estimate-layout.txt",
     RAW / "saipe_1996_layout.txt",
     "SAIPE 1996 file layout documentation"),
    # SCF (Survey of Consumer Finances) — wealth data, national only
    (f"{SCF_BASE}scf2022_tables_public_nominal_historical.xlsx",
     RAW / "scf2022_public_nominal_historical.xlsx",
     "SCF 2022: Family wealth summary statistics, nominal dollars, historical 1989-2022"),
]


def main():
    print("=" * 60)
    print("Acquiring INCOME data")
    print("=" * 60)
    session = requests.Session()

    for url, dest, label in DOWNLOADS:
        entry = download(url, dest, label, session=session)
        MANIFEST.append(entry)

    # ACS state-level (requires Census API key)
    api_key = os.getenv("CENSUS_API_KEY", "")
    if api_key:
        _acquire_acs_income(api_key)
    else:
        print("\n  NOTE: Set CENSUS_API_KEY in .env to download ACS state-level income (B19013)")
        print("  Register: https://api.census.gov/data/key_signup.html")

    # Save manifest
    _save_manifest()
    print(f"\nDone. {len([e for e in MANIFEST if e['status']=='downloaded'])} files downloaded.")


def _acquire_acs_income(api_key: str):
    """Download ACS 1-year B19013 (median household income) for all states, selected years."""
    print("\n  ACS B19013: State median household income")
    years = list(range(2005, 2024))
    for year in years:
        dest = RAW / f"acs1_b19013_state_income_{year}.json"
        if dest.exists():
            print(f"  SKIP: {dest.name}")
            continue
        url = (f"https://api.census.gov/data/{year}/acs/acs1"
               f"?get=NAME,B19013_001E,B19013_001M&for=state:*&key={api_key}")
        entry = download(url, dest, f"ACS 1-year B19013 state income {year}")
        MANIFEST.append(entry)


def _save_manifest():
    dest = Path(__file__).resolve().parents[2] / "data" / "metadata" / "acquisition_manifest_income.csv"
    dest.parent.mkdir(exist_ok=True)
    if not MANIFEST:
        return
    with open(dest, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["label", "url", "file", "size_bytes", "md5", "date", "status"])
        w.writeheader()
        w.writerows(MANIFEST)


if __name__ == "__main__":
    main()
