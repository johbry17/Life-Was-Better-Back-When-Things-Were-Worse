"""
Acquire all data sources for Life Was Better project.

Runs all individual acquisition scripts in order.
Safe to re-run: existing files are skipped.

Usage:
  python scripts/acquisition/acquire_all.py

Environment:
  CENSUS_API_KEY  — required for ACS state-level data (B19013, B25070, B25091, B15003)
  Copy .env.example to .env and add your key (free from api.census.gov/data/key_signup.html)

Manual acquisitions (not automated):
  - BLS/FRED working hours (AWHNONAG, CEU0500000007): download from fred.stlouisfed.org
  - OECD average annual hours worked: download from stats.oecd.org
  - GSS Stata file (~650 MB): requires free registration at gss.norc.org
  - CDC WONDER mortality: interactive query at wonder.cdc.gov
  - IPUMS CPS Food Security Supplement: requires IPUMS account at cps.ipums.org
  - USMDB state life expectancy: download from mortality.org
  - MEPS FYC files (1996-2023): download from meps.ahrq.gov/mepsweb/data_stats/
  See data/raw/manual_extract/data_sources.md for instructions.
"""

import subprocess, sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "acquire_income.py",
    "acquire_health.py",
    "acquire_safety.py",
    "acquire_education.py",
    "acquire_wellbeing.py",
    "acquire_geography.py",
    "acquire_housing.py",
]


def main():
    print("=" * 60)
    print("Acquiring ALL data sources")
    print("=" * 60)
    for script in SCRIPTS:
        path = SCRIPTS_DIR / script
        print(f"\n{'=' * 60}")
        print(f"Running: {script}")
        print("=" * 60)
        result = subprocess.run([sys.executable, str(path)], check=False)
        if result.returncode != 0:
            print(f"  WARNING: {script} exited with code {result.returncode}")

    print("\n" + "=" * 60)
    print("All acquisition scripts complete.")
    print("Run processing scripts next:")
    print("  python scripts/processing/process_all.py")


if __name__ == "__main__":
    main()
