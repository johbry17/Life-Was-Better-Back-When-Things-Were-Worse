"""
Process CDC WONDER drug overdose and suicide mortality data.

Sources:
  - CDC WONDER Multiple Cause of Death 1999-2020 (pre-ICD-10 coding change era)
  - CDC WONDER Multiple Cause of Death 2018-2025 Single Race (most recent)

Both files are tab-delimited text exports from CDC WONDER, saved with .tsv extension.
The 2018-2025 file uses Single Race classification; both are age-adjusted.

Drug overdose ICD codes (applied at CDC WONDER query time):
  X40-X44, X60-X64, X85, Y10-Y14 (accidental, intentional, undetermined)

Suicide ICD codes:
  X60-X84, Y87.0

Outputs:
  data/processed/drug_overdose_national_1999_2025.csv
  data/processed/suicide_national_1999_2025.csv
  data/processed/deaths_of_despair_national_1999_2025.csv

The overlap year 2018-2020 is used to verify series consistency before splicing.
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
RAW = ROOT / "data" / "raw" / "health" / "cdc_wonder"
PROC = ROOT / "data" / "processed"


def read_wonder(path: Path) -> pd.DataFrame:
    """
    Read a CDC WONDER tab-delimited export, dropping footer notes.

    CDC WONDER appends narrative notes after the data rows, preceded by
    a blank 'Notes' field. Filter to data rows only.
    """
    df = pd.read_csv(path, sep="\t", dtype=str)
    # Notes rows have a non-null Notes column and no Year
    df = df[df["Year"].notna() & (df["Year"] != "Total")].copy()
    df["year"] = df["Year"].astype(float).astype(int)
    df["deaths"] = pd.to_numeric(df["Deaths"], errors="coerce")
    df["crude_rate"] = pd.to_numeric(df["Crude Rate"], errors="coerce")
    df["age_adjusted_rate"] = pd.to_numeric(df["Age Adjusted Rate"], errors="coerce")
    df["population"] = pd.to_numeric(df["Population"], errors="coerce")
    return df[["year", "deaths", "population", "crude_rate", "age_adjusted_rate"]]


def splice_series(early: pd.DataFrame, recent: pd.DataFrame, label: str) -> pd.DataFrame:
    """
    Splice two overlapping CDC WONDER series into a unified annual series.

    Strategy: use the early (1999-2020) series through 2020, then switch
    to the recent (2018-2025) series from 2021 onward. The overlap (2018-2020)
    is verified for consistency.
    """
    overlap_years = set(early["year"]) & set(recent["year"])
    for y in sorted(overlap_years):
        e = early.loc[early["year"] == y, "age_adjusted_rate"].values[0]
        r = recent.loc[recent["year"] == y, "age_adjusted_rate"].values[0]
        diff = abs(e - r)
        if diff > 2.0:
            print(f"  WARNING {label} year {y}: early={e:.1f} recent={r:.1f} diff={diff:.1f}")

    combined = pd.concat([
        early[early["year"] <= 2020],
        recent[recent["year"] >= 2021],
    ]).sort_values("year").reset_index(drop=True)
    return combined


def main() -> None:
    print("Processing CDC WONDER deaths of despair data...")

    # ── Drug overdose ──────────────────────────────────────────────────────────
    drug_early = read_wonder(RAW / "drug_overdose_1999_2020.tsv")
    drug_recent = read_wonder(RAW / "drug_overdose_2018_2025.tsv")
    drug = splice_series(drug_early, drug_recent, "drug_overdose")
    drug["cause"] = "drug_overdose"
    out_drug = PROC / "drug_overdose_national_1999_2025.csv"
    drug.to_csv(out_drug, index=False)
    print(f"  Saved: {out_drug.name} ({len(drug)} rows)")
    print(f"  Range: {drug['year'].min()}-{drug['year'].max()}")
    print(f"  Note: {drug['year'].max()} data may be provisional (CDC WONDER most recent year)")
    print(f"  1999 rate: {drug.loc[drug['year']==1999,'age_adjusted_rate'].values[0]:.1f}/100k")
    print(f"  2022 rate: {drug.loc[drug['year']==2022,'age_adjusted_rate'].values[0]:.1f}/100k")
    print(f"  2024 rate: {drug.loc[drug['year']==2024,'age_adjusted_rate'].values[0]:.1f}/100k")

    # ── Suicide ───────────────────────────────────────────────────────────────
    sui_early = read_wonder(RAW / "suicide_1999_2020.tsv")
    sui_recent = read_wonder(RAW / "suicide_2018_2025.tsv")
    suicide = splice_series(sui_early, sui_recent, "suicide")
    suicide["cause"] = "suicide"
    out_sui = PROC / "suicide_national_1999_2025.csv"
    suicide.to_csv(out_sui, index=False)
    print(f"\n  Saved: {out_sui.name} ({len(suicide)} rows)")
    print(f"  1999 rate: {suicide.loc[suicide['year']==1999,'age_adjusted_rate'].values[0]:.1f}/100k")
    print(f"  2022 rate: {suicide.loc[suicide['year']==2022,'age_adjusted_rate'].values[0]:.1f}/100k")

    # ── Combined deaths of despair ─────────────────────────────────────────────
    # Merge on year; compute combined rate and total deaths
    combined = drug[["year", "deaths", "population", "age_adjusted_rate"]].merge(
        suicide[["year", "deaths", "age_adjusted_rate"]],
        on="year",
        suffixes=("_drug", "_suicide"),
    )
    combined["total_deaths"] = combined["deaths_drug"] + combined["deaths_suicide"]
    # Combined age-adjusted rate = sum (approximate; additive for independent causes)
    combined["age_adjusted_rate_combined"] = (
        combined["age_adjusted_rate_drug"] + combined["age_adjusted_rate_suicide"]
    )
    combined = combined.rename(columns={
        "age_adjusted_rate_drug": "drug_overdose_rate",
        "age_adjusted_rate_suicide": "suicide_rate",
    })
    out_comb = PROC / "deaths_of_despair_national_1999_2025.csv"
    combined.to_csv(out_comb, index=False)
    print(f"\n  Saved: {out_comb.name} ({len(combined)} rows)")
    print(f"  1999 combined rate: {combined.loc[combined['year']==1999,'age_adjusted_rate_combined'].values[0]:.1f}/100k")
    print(f"  2022 combined rate: {combined.loc[combined['year']==2022,'age_adjusted_rate_combined'].values[0]:.1f}/100k")


if __name__ == "__main__":
    main()
