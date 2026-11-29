"""
Acquire housing cost burden data for Life Was Better project.

Sources:
  - ACS B25070: Gross rent as percentage of household income (renters), all states 2005-2024
  - ACS B25091: Selected monthly owner costs as percentage of household income, all states 2005-2024

Both datasets require a Census API key.
Register at: https://api.census.gov/data/key_signup.html

Notes:
  - ACS 2020 1-year was not released; 2020 is automatically skipped.
  - For historical comparison (1995/1996), no state-level equivalent exists.
    ACS began in 2005. Use AHS 1995 for national historical context.
  - Universe: B25070 = renter-occupied units with cash rent.
              B25091 = owner-occupied units (with and without mortgage).

Usage:
  python scripts/acquisition/acquire_housing.py
"""

import os, json, time, csv
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "housing"
RAW.mkdir(parents=True, exist_ok=True)

KEY = os.getenv("CENSUS_API_KEY", "")
HEADERS = {"User-Agent": "Mozilla/5.0 (Life Was Better research project)"}
YEARS = [y for y in range(2005, 2025) if y != 2020]


def acs_rows(year, variables, geo="state:*"):
    vars_str = ",".join(["NAME"] + variables)
    url = f"https://api.census.gov/data/{year}/acs/acs1?get={vars_str}&for={geo}&key={KEY}"
    r = requests.get(url, headers=HEADERS, timeout=30)
    if r.status_code != 200:
        return []
    try:
        raw = json.loads(r.text)
    except:
        return []
    if len(raw) < 2:
        return []
    header = raw[0]
    rows = []
    for row in raw[1:]:
        rec = {col: row[i] for i, col in enumerate(header)}
        for geo_col in ["state", "us"]:
            if geo_col in rec:
                rec["geo_id"] = rec.pop(geo_col)
        rows.append(rec)
    return rows


def download_table(table_id, variables, out_path):
    all_rows = []
    for year in YEARS:
        for geo, geo_label in [("state:*", "state"), ("us:1", "national")]:
            rows = acs_rows(year, variables, geo)
            if rows:
                for rec in rows:
                    rec["year"] = year
                    rec["geography_type"] = geo_label
                all_rows.extend(rows)
        time.sleep(0.1)
    if all_rows:
        all_keys = list(dict.fromkeys(k for r in all_rows for k in r))
        out = Path(out_path)
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=all_keys, extrasaction="ignore")
            w.writeheader()
            w.writerows(all_rows)
        yrs = sorted(set(r["year"] for r in all_rows))
        print(f"  Saved: {out.name} | {len(all_rows):,} rows | {yrs[0]}-{yrs[-1]}")


def main():
    if not KEY:
        print("ERROR: CENSUS_API_KEY not set in .env")
        return

    print("=" * 60)
    print("Acquiring HOUSING data (ACS B25070 + B25091)")
    print("=" * 60)

    print("\n--- B25070: Renter burden (gross rent as % of income) ---")
    download_table("B25070",
        ["B25070_001E","B25070_001M","B25070_007E","B25070_007M",
         "B25070_008E","B25070_008M","B25070_009E","B25070_009M",
         "B25070_010E","B25070_010M","B25070_011E"],
        RAW / "acs1_b25070_renter_burden_all_years.csv")

    print("\n--- B25091: Owner burden (monthly costs as % of income) ---")
    download_table("B25091",
        ["B25091_001E","B25091_001M","B25091_002E","B25091_002M",
         "B25091_007E","B25091_007M","B25091_008E","B25091_008M",
         "B25091_009E","B25091_009M","B25091_010E","B25091_010M",
         "B25091_012E","B25091_012M","B25091_017E","B25091_017M",
         "B25091_018E","B25091_018M","B25091_019E","B25091_019M",
         "B25091_020E","B25091_020M","B25091_011E"],
        RAW / "acs1_b25091_owner_burden_all_years.csv")

    print("\nDone.")


if __name__ == "__main__":
    main()
