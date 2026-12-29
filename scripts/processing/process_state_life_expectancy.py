"""
Process US Mortality Database (USMDB) state-level life expectancy data.

Source: UC Berkeley/UC San Diego United States Mortality Database
  File: USMDB_e0.xlsx (downloaded from usa.demog.berkeley.edu)
  URL: https://usa.demog.berkeley.edu/wp-content/uploads/2026/01/USMDB_e0.xlsx
  Coverage: All 50 states + DC, 1991-2022, by sex (and both-sex combined)

The USMDB provides period life expectancy at birth for US states, filling
the critical gap in NCHS state-level data (which only covers 2018+).

Output: data/processed/state_life_expectancy_historical_1991_2022.csv

Columns:
  state_abbr, state_name, year, life_expectancy_both, life_expectancy_male,
  life_expectancy_female
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
RAW = ROOT / "data" / "raw" / "health" / "USMDB_e0.xlsx"
PROC = ROOT / "data" / "processed"

# Standard USMDB state identifiers → full names
STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas",
    "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
    "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii",
    "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
    "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine",
    "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska",
    "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
    "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island",
    "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington",
    "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming",
}


def parse_usmdb_sheet(xl: pd.ExcelFile, sheet: str) -> pd.DataFrame:
    """
    Parse one USMDB e0 sheet (Both-sex, Male, or Female) into tidy format.

    The USMDB spreadsheet has a 2-row header: row 0 is a title, row 1 is
    the actual column headers (PopName, full.name, region, division, state,
    county.fips, 2022, 2021, ..., 1991). Data rows follow.
    """
    raw = xl.parse(sheet, header=None)
    # Row 1 contains the actual headers
    header = raw.iloc[1].tolist()
    data = raw.iloc[2:].copy()
    data.columns = header

    # Year columns are stored as floats (2022.0, 2021.0, ...)
    year_cols = [c for c in header if isinstance(c, float) and 1900 < c < 2030]

    # Filter to 50 states + DC (2-letter uppercase abbreviations)
    state_rows = data[
        data["PopName"].notna() &
        data["PopName"].apply(
            lambda x: isinstance(x, str) and len(x) == 2 and x.isupper()
        )
    ].copy()

    # Melt to long format
    melted = state_rows[["PopName"] + year_cols].melt(
        id_vars="PopName",
        var_name="year_float",
        value_name="life_expectancy",
    )
    melted["year"] = melted["year_float"].astype(int)
    melted["life_expectancy"] = pd.to_numeric(melted["life_expectancy"], errors="coerce")
    melted = melted.rename(columns={"PopName": "state_abbr"})
    return melted[["state_abbr", "year", "life_expectancy"]].copy()


def main() -> None:
    print("Processing USMDB state life expectancy...")
    xl = pd.ExcelFile(str(RAW))

    both = parse_usmdb_sheet(xl, "Both-sex e0").rename(
        columns={"life_expectancy": "life_expectancy_both"}
    )
    male = parse_usmdb_sheet(xl, "Male e0").rename(
        columns={"life_expectancy": "life_expectancy_male"}
    )
    female = parse_usmdb_sheet(xl, "Female e0").rename(
        columns={"life_expectancy": "life_expectancy_female"}
    )

    df = both.merge(male, on=["state_abbr", "year"]).merge(
        female, on=["state_abbr", "year"]
    )
    df["state_name"] = df["state_abbr"].map(STATE_NAMES)

    # Sort and reorder
    df = df[["state_abbr", "state_name", "year",
             "life_expectancy_both", "life_expectancy_male", "life_expectancy_female"]]
    df = df.sort_values(["state_abbr", "year"]).reset_index(drop=True)

    # Validation checks
    states_found = df["state_abbr"].nunique()
    year_range = (df["year"].min(), df["year"].max())
    assert states_found == 51, f"Expected 51 (50+DC), got {states_found}"
    print(f"  States: {states_found} | Years: {year_range[0]}-{year_range[1]}")

    # Spot-check key values
    us_check = df[df["state_abbr"] == "WV"]
    wv_1996 = us_check.loc[us_check["year"] == 1996, "life_expectancy_both"].values[0]
    wv_2022 = us_check.loc[us_check["year"] == 2022, "life_expectancy_both"].values[0]
    print(f"  WV 1996: {wv_1996:.2f} yrs | WV 2022: {wv_2022:.2f} yrs (change: {wv_2022-wv_1996:+.2f})")

    hi_check = df[df["state_abbr"] == "HI"]
    hi_1996 = hi_check.loc[hi_check["year"] == 1996, "life_expectancy_both"].values[0]
    hi_2022 = hi_check.loc[hi_check["year"] == 2022, "life_expectancy_both"].values[0]
    print(f"  HI 1996: {hi_1996:.2f} yrs | HI 2022: {hi_2022:.2f} yrs (change: {hi_2022-hi_1996:+.2f})")

    # States that declined from 1996 to 2022
    pivot = df[df["year"].isin([1996, 2022])].pivot(
        index="state_abbr", columns="year", values="life_expectancy_both"
    )
    pivot["change"] = pivot[2022] - pivot[1996]
    declined = pivot[pivot["change"] < 0].sort_values("change")
    print(f"\n  States where LE declined 1996->2022 ({len(declined)}):")
    for st, row in declined.iterrows():
        print(f"    {st}: {row[1996]:.1f} -> {row[2022]:.1f} ({row['change']:+.1f})")

    out = PROC / "state_life_expectancy_historical_1991_2022.csv"
    df.to_csv(out, index=False)
    print(f"\n  Saved: {out.name} ({len(df)} rows)")


if __name__ == "__main__":
    main()
