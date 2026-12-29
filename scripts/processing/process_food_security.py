"""
Process CPS Food Security Supplement (IPUMS extract) into annual food insecurity rates.

Source: IPUMS CPS food security extract (cps_00001.csv)
  Covering 1996-2025 (December supplement, annual)
  FSSTATUS variable: 1=food secure, 2=low food security, 3=very low food security
  Missing/NIU: 98=refused, 99=not in universe

The food security supplement is administered annually (December), making it
directly comparable across years. The USDA/ERS defines:
  - "Food secure": FSSTATUS = 1
  - "Food insecure": FSSTATUS = 2 or 3 (low or very low food security)
  - "Very low food security" (the more severe category): FSSTATUS = 3

Uses household-level weight (HWTFINL) for the reference person (PERNUM=1)
to avoid double-counting households.

Output: data/processed/food_security_national_1996_2024.csv
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
RAW = ROOT / "data" / "raw" / "wellbeing" / "cps_fss" / "cps_00001.csv"
PROC = ROOT / "data" / "processed"


def main() -> None:
    print("Processing CPS Food Security Supplement...")
    print(f"  Reading {RAW.name} (this may take ~1-2 minutes)...")

    # Read only needed columns to limit memory usage
    usecols = ["YEAR", "PERNUM", "HWTFINL", "FSSTATUS"]
    df = pd.read_csv(RAW, usecols=usecols, dtype={"FSSTATUS": "float64"})

    # Keep only reference persons (PERNUM=1) to get one observation per household
    hh = df[df["PERNUM"] == 1].copy()
    print(f"  Households: {len(hh):,}")

    # Valid food security responses: 1, 2, 3 (exclude 98=refused, 99=NIU)
    hh_valid = hh[hh["FSSTATUS"].isin([1.0, 2.0, 3.0])].copy()
    print(f"  Households with valid FSSTATUS: {len(hh_valid):,}")

    # Compute weighted annual rates by year
    results = []
    for year, grp in hh_valid.groupby("YEAR"):
        total_wt = grp["HWTFINL"].sum()
        # Food insecure = FSSTATUS 2 or 3
        insecure_wt = grp.loc[grp["FSSTATUS"].isin([2.0, 3.0]), "HWTFINL"].sum()
        # Very low food security = FSSTATUS 3
        very_low_wt = grp.loc[grp["FSSTATUS"] == 3.0, "HWTFINL"].sum()

        pct_insecure = insecure_wt / total_wt * 100
        pct_very_low = very_low_wt / total_wt * 100
        n_hh = len(grp)

        results.append({
            "year": year,
            "pct_food_insecure": round(pct_insecure, 2),
            "pct_very_low_food_security": round(pct_very_low, 2),
            "n_households": n_hh,
            "total_weight": total_wt,
        })

    out_df = pd.DataFrame(results).sort_values("year").reset_index(drop=True)

    # Validation spot-checks against USDA published figures
    # USDA 2023: ~12.8% food insecure; 2015: ~12.7%
    print("\n  Year | % Food Insecure | % Very Low")
    for _, row in out_df.iterrows():
        print(f"  {int(row['year'])} | {row['pct_food_insecure']:.1f}% | {row['pct_very_low_food_security']:.1f}%")

    out = PROC / "food_security_national_1996_2024.csv"
    out_df.to_csv(out, index=False)
    print(f"\n  Saved: {out.name} ({len(out_df)} rows)")
    r1996 = out_df.loc[out_df["year"] == 1996, "pct_food_insecure"].values[0]
    r2023 = out_df.loc[out_df["year"] == 2023, "pct_food_insecure"].values[0]
    print(f"  1996: {r1996:.1f}% | 2023: {r2023:.1f}%")


if __name__ == "__main__":
    main()
