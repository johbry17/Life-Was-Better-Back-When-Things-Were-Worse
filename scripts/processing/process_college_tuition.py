"""
Process NCES college tuition data into a clean historical time series.

Source: NCES Digest of Education Statistics 2024, Table 330.10
  "Average undergraduate tuition, fees, room, and board rates charged for
  full-time students in degree-granting postsecondary institutions,
  by level and control of institution: Selected academic years, 1963-64 through 2023-24"
  URL: https://nces.ed.gov/programs/digest/d24/tables/xls/tabn330.10.xlsx

The table provides both current (nominal) and constant 2023-24 dollar figures.
Columns extracted (column numbers from the NCES table):
  - Total tuition and fees, all institutions: col 5 (nominal), col 17 (constant)
  - 4-year total tuition and fees: col 6 (nominal), col 18 (constant)
  - Total tuition, fees, room & board: col 2 (nominal), col 14 (constant)

Academic years are reported as "YYYY-YY"; we map to the spring year (e.g., 1995-96 → 1996).

Output: data/processed/college_tuition_national_1963_2024.csv
"""

from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
RAW = ROOT / "data" / "raw" / "education" / "tabn330.10.xlsx"
PROC = ROOT / "data" / "processed"


def parse_year(label: str) -> int | None:
    """Convert academic year label to spring calendar year (e.g. '1995-96' → 1996)."""
    label = str(label).strip().replace("\n", "")
    # Match patterns like "1995-96" or "2000-01" or "2003-04"
    m = re.search(r"(\d{4})[–-](\d{2,4})", label)
    if m:
        base = int(m.group(1))
        end_part = m.group(2)
        if len(end_part) == 2:
            # Handle century rollover: 1999-00 → 2000
            spring = base + 1 if int(end_part) == (base + 1) % 100 else base
        else:
            spring = int(end_part)
        return spring
    return None


def main() -> None:
    print("Processing NCES college tuition data...")

    # The table has a complex multi-row header; parse raw to navigate it
    raw = pd.read_excel(RAW, sheet_name=0, header=None)

    # Find data rows: they start with an academic year pattern
    # Data rows begin around row 5 after header rows 0-4
    # The first column is the academic year / institution type label
    # Data structure:
    #   Col 0: academic year label (e.g., "1963-64", "All institutions")
    #   Cols 1-13: current dollar values
    #   Cols 13-24: constant 2023-24 dollar values
    #
    # From NCES table structure (1-indexed in table, 0-indexed here):
    #   col index 1 (table col 2): total T+F+R+B, all institutions, current $
    #   col index 4 (table col 5): tuition & fees, all institutions, current $
    #   col index 5 (table col 6): tuition & fees, 4-year, current $
    #   col index 13 (table col 14): total T+F+R+B, all institutions, constant $
    #   col index 16 (table col 17): tuition & fees, all institutions, constant $
    #   col index 17 (table col 18): tuition & fees, 4-year, constant $

    rows = []
    for idx, row in raw.iterrows():
        label = str(row[0]).strip()
        year = parse_year(label)
        if year is None or year < 1963:
            continue

        def to_float(val):
            if pd.isna(val):
                return None
            s = str(val).replace("$", "").replace(",", "").strip()
            try:
                return float(s)
            except ValueError:
                return None

        rows.append({
            "year": year,
            "total_tfrb_current": to_float(row[1]),         # all institutions, nominal
            "tuition_fees_current": to_float(row[4]),        # tuition+fees, all inst, nominal
            "tuition_fees_4yr_current": to_float(row[5]),    # tuition+fees, 4-year, nominal
            "total_tfrb_constant": to_float(row[13]),        # all institutions, real 2023-24$
            "tuition_fees_constant": to_float(row[16]),      # tuition+fees, all inst, real
            "tuition_fees_4yr_constant": to_float(row[17]),  # tuition+fees, 4-year, real
        })

    df = pd.DataFrame(rows).dropna(subset=["tuition_fees_constant"])
    df = df.sort_values("year").reset_index(drop=True)

    # Spot-check: 1995-96 academic year (spring 1996) tuition
    check = df[df["year"] == 1996]
    if len(check):
        print(f"  1995-96 (spring 1996):")
        print(f"    Tuition+fees all inst, current $: ${check['tuition_fees_current'].values[0]:,.0f}")
        print(f"    Tuition+fees all inst, real 2023-24$: ${check['tuition_fees_constant'].values[0]:,.0f}")
        print(f"    Total T+F+R+B, real 2023-24$: ${check['total_tfrb_constant'].values[0]:,.0f}")

    check24 = df[df["year"] == 2024]
    if len(check24):
        print(f"  2023-24:")
        print(f"    Tuition+fees all inst, current $: ${check24['tuition_fees_current'].values[0]:,.0f}")
        print(f"    Tuition+fees all inst, real 2023-24$: ${check24['tuition_fees_constant'].values[0]:,.0f}")
        print(f"    Total T+F+R+B, real 2023-24$: ${check24['total_tfrb_constant'].values[0]:,.0f}")

        pct_change = (check24['tuition_fees_constant'].values[0] - check['tuition_fees_constant'].values[0]) / check['tuition_fees_constant'].values[0] * 100 if len(check) else None
        if pct_change:
            print(f"  Real change 1996→2024: +{pct_change:.0f}%")

    out = PROC / "college_tuition_national_1963_2024.csv"
    df.to_csv(out, index=False)
    print(f"\n  Saved: {out.name} ({len(df)} rows, years {df['year'].min()}-{df['year'].max()})")


if __name__ == "__main__":
    main()
