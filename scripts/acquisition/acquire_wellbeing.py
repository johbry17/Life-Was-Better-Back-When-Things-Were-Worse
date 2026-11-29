"""
Acquire well-being (happiness) data for Life Was Better project.

Sources:
  - GSS Cumulative Data File, Stata format, 1972-2024 (NORC at University of Chicago)
    Variable: HAPPY (Taken all together, how would you say things are these days?)
    Response: 1=Very happy, 2=Pretty happy, 3=Not too happy
    Years: biennial from 1994; 2021, 2022, 2024 (panel)
    Geography: National only. State geocodes are restricted (formal application to NORC required).
    Weight variables: wtssall (1972-2018), wtssps (2021-2024)

Key notes:
  - GSS was NOT conducted in 1995. Use 1996 as the historical reference year.
  - 2021-2024 GSS uses a redesigned panel + cross-section methodology (wtssps weight).
    Not directly comparable to pre-2021 GSS on the same scale; note the methodological break.
  - The cumulative Stata .dta file is 598MB uncompressed; the zip is ~48MB.
    Extract only needed variables to avoid storing the full 598MB file.

Usage:
  python scripts/acquisition/acquire_wellbeing.py
"""

import sys, requests
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, ACQUISITION_DATE

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "wellbeing"
RAW.mkdir(parents=True, exist_ok=True)

NORC_BASE = "https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/"


def main():
    print("=" * 60)
    print("Acquiring WELL-BEING (GSS happiness) data")
    print("=" * 60)
    session = requests.Session()

    # Cumulative file (1972-2024); required for full trend analysis
    download(
        f"{NORC_BASE}GSS_stata.zip",
        RAW / "GSS_stata.zip",
        "GSS Cumulative Stata file 1972-2024 (~48MB zip / 598MB uncompressed). "
        "Contains HAPPY, YEAR, WTSSALL, WTSSPS and all other GSS variables.",
        session=session,
    )

    print("\nDone.")
    print("\nNOTE: After downloading, run the extraction:")
    print("  python scripts/processing/extract_gss_happiness.py")
    print("  This extracts HAPPY+weights, saves to data/processed/gss_happiness_national_1972_2024.csv")
    print("  The full 598MB .dta file is NOT extracted to disk.")


if __name__ == "__main__":
    main()
