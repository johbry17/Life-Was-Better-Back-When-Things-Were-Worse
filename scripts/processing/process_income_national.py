"""
Extract national median household income trend from CPS ASEC H-05.

Input:  data/raw/income/cps_h05_hh_income_by_race.xlsx
Output: data/processed/national_income_1967_2025.csv

The H-05 table covers "All Races" median and mean household income in both
current dollars and 2025 real dollars (C-CPI-U 2000+, R-CPI-U-RS pre-2000).

The raw file has a complex multi-row header and multiple racial groups stacked
vertically. We extract only the "All Races" block.

Some years appear twice because Census retroactively revised estimates after
methodology changes (e.g., CPS redesign, questionnaire revisions). Year strings
may also carry footnote markers like "(42)" or "(37)". We take the first
occurrence of each year (which is the most recent published revision) and
strip footnote markers.
"""

import re
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
RAW = BASE / "data" / "raw" / "income" / "cps_h05_hh_income_by_race.xlsx"
OUT = BASE / "data" / "processed" / "national_income_1967_2025.csv"


def extract_all_races(path: Path) -> pd.DataFrame:
    """Read the All Races block from the H-05 spreadsheet."""
    df = pd.read_excel(path, header=None, dtype=str)

    # Locate the first data row: the row immediately after both header rows
    # (rows 7 and 8 in the file, 0-indexed).
    # The data starts at row 9 (0-indexed) with the most recent year at top.
    # We scan from row 9 until we hit a non-year string in column 0, which
    # signals the start of a new racial-group block ("White alone", etc.).
    year_re = re.compile(r"^\d{4}")
    rows = []
    for idx in range(9, len(df)):
        raw_year = str(df.iat[idx, 0]).strip()
        if not year_re.match(raw_year):
            # Hit a racial-group header or end of All Races block
            break
        # Columns (0-indexed): 0=year, 1=n_thou, 2=median_current, 3=median_2025,
        #                       4=mean_current, 5=mean_2025
        rows.append({
            "year_raw": raw_year,
            "households_thou": df.iat[idx, 1],
            "median_current":  df.iat[idx, 2],
            "median_2025":     df.iat[idx, 3],
            "mean_current":    df.iat[idx, 4],
            "mean_2025":       df.iat[idx, 5],
        })

    result = pd.DataFrame(rows)

    # Strip footnote markers: "2024 (42)" → 2024
    result["year"] = result["year_raw"].str.extract(r"^(\d{4})")[0].astype(int)

    # Convert numeric columns
    for col in ["households_thou", "median_current", "median_2025", "mean_current", "mean_2025"]:
        result[col] = pd.to_numeric(result[col].str.replace(",", ""), errors="coerce")

    # Keep only the first occurrence of each year (most recent published revision)
    result = result.drop_duplicates(subset="year", keep="first")

    result = (
        result[["year", "households_thou", "median_current", "median_2025",
                "mean_current", "mean_2025"]]
        .sort_values("year")
        .reset_index(drop=True)
    )
    result["source"] = "CPS_H-05_AllRaces"
    return result


def main():
    if not RAW.exists():
        raise FileNotFoundError(f"Raw file not found: {RAW}")

    df = extract_all_races(RAW)
    df.to_csv(OUT, index=False)

    print(f"Saved {len(df)} rows to {OUT.name}")
    print(f"Years: {df.year.min()}–{df.year.max()}")
    for yr in [1967, 1980, 1996, 2000, 2010, 2019, 2023, 2025]:
        row = df[df.year == yr]
        if not row.empty:
            r = row.iloc[0]
            print(f"  {yr}: median ${r.median_2025:,.0f} (2025$)  "
                  f"mean ${r.mean_2025:,.0f}")


if __name__ == "__main__":
    main()
