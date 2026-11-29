"""
Acquire violent crime / victimization data for Life Was Better project.

Sources:
  - BJS NCVS 2023: Criminal Victimization, 2023 (NCJ 309335) — includes appendix
    table with victimization rates 1993-2023
  - BJS NCVS 2022: Criminal Victimization, 2022
  - BJS NCVS 2016-2019: Supplemental tables (trend data)
  - FBI UCR 2019 Table 1: National violent crime by year, 2000-2019 (via curl)
  - FBI UCR 2019 Table 5: State violent crime rates, 2019 (via curl)
  - FBI UCR 2016 Table 1: National violent crime 1997-2016 (via curl)
  - FBI UCR 1996 Section 2 PDF: State offense data, 1996 (via curl)

Key methodological notes:
  - NCVS is a household survey capturing reported AND unreported victimization.
    National estimates only; not suitable for state-level analysis.
  - FBI UCR 1996-2019: Legacy Summary Reporting System (SRS). Near-universal
    agency coverage. 2019 is the last consistent SRS year.
  - FBI UCR 2021+: NIBRS-only, ~40% agency non-participation in 2021; not
    directly comparable to historical UCR data.
  - For state-level violent crime comparison, use UCR 2019 (Table 5) and
    UCR 1996 Section 2 PDF. The 1996 PDF requires tabular extraction.

FBI UCR files require curl (Python requests returns 403 from fbi.gov).

Usage:
  python scripts/acquisition/acquire_safety.py
"""

import sys, subprocess
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, download_curl, ACQUISITION_DATE

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "safety"
RAW.mkdir(parents=True, exist_ok=True)

BJS_BASE = "https://bjs.ojp.gov/sites/g/files/xyckuh236/files/media/document/"
UCR_BASE = "https://ucr.fbi.gov/crime-in-the-u.s"

# BJS NCVS files (accessible via requests)
BJS_DOWNLOADS = [
    (f"{BJS_BASE}cv23.zip", RAW / "bjs_ncvs_cv23.zip",
     "BJS NCVS 2023: Criminal Victimization (includes at01 rate trend 1993-2023)"),
    (f"{BJS_BASE}cv22.zip", RAW / "bjs_ncvs_cv22.zip",
     "BJS NCVS 2022: Criminal Victimization data tables"),
    (f"{BJS_BASE}cv19.zip", RAW / "bjs_ncvs_cv19.zip",
     "BJS NCVS 2019: Criminal Victimization data tables"),
    (f"{BJS_BASE}cv18.zip", RAW / "bjs_ncvs_cv18.zip",
     "BJS NCVS 2018: Criminal Victimization data tables"),
    (f"{BJS_BASE}cv17.zip", RAW / "bjs_ncvs_cv17.zip",
     "BJS NCVS 2017: Criminal Victimization data tables"),
    (f"{BJS_BASE}cv16.zip", RAW / "bjs_ncvs_cv16.zip",
     "BJS NCVS 2016: Criminal Victimization data tables"),
]

# FBI UCR files (require curl due to 403 from Python requests)
UCR_DOWNLOADS = [
    (f"{UCR_BASE}/2019/crime-in-the-u.s.-2019/tables/table-1/table-1.xls/output.xls",
     RAW / "ucr2019_table1_national.xls",
     "FBI UCR 2019 Table 1: National violent crime by year, 2000-2019"),
    (f"{UCR_BASE}/2019/crime-in-the-u.s.-2019/tables/table-5/table-5.xls/output.xls",
     RAW / "ucr2019_table5_state.xls",
     "FBI UCR 2019 Table 5: State violent crime rates, 2019"),
    (f"{UCR_BASE}/2016/crime-in-the-u.s.-2016/tables/table-1/table-1.xls/output.xls",
     RAW / "ucr2016_table1_national.xls",
     "FBI UCR 2016 Table 1: National violent crime by year, 1997-2016"),
    (f"{UCR_BASE}/1996/96sec2.pdf",
     RAW / "ucr1996_sec2_state_offenses.pdf",
     "FBI UCR 1996 Section 2: State offense data (PDF; requires tabular extraction)"),
]


def main():
    import requests
    print("=" * 60)
    print("Acquiring SAFETY (crime/victimization) data")
    print("=" * 60)

    print("\n--- BJS NCVS supplemental table zips ---")
    session = requests.Session()
    for url, dest, label in BJS_DOWNLOADS:
        download(url, dest, label, session=session)

    print("\n--- FBI UCR (via curl) ---")
    for url, dest, label in UCR_DOWNLOADS:
        download_curl(url, dest, label)

    print("\nDone.")
    print("\nNOTE: UCR 1996 state-level data (96sec2.pdf) requires PDF extraction.")
    print("Use pdfplumber or tabula-py to parse Table 5 from that PDF.")


if __name__ == "__main__":
    main()
