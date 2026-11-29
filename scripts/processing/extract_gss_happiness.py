"""
Extract GSS happiness data from the cumulative Stata zip.

Reads HAPPY, YEAR, WTSSALL, WTSSPS from gss7224_r3a.dta inside the zip
without fully extracting the 598MB .dta file to disk.

Output: data/processed/gss_happiness_national_1972_2024.csv
"""

import pandas as pd
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
RAW = BASE / "data" / "raw" / "wellbeing"
PROC = BASE / "data" / "processed"
PROC.mkdir(exist_ok=True)

NEEDED_COLS = ["year", "happy", "wtssall", "wtssps"]


def compute_happiness(df: pd.DataFrame, weight_col: str) -> pd.DataFrame:
    df_valid = df[
        df["happy"].isin([1.0, 2.0, 3.0])
        & df[weight_col].notna()
        & (df[weight_col] > 0)
    ].copy()

    def _pcts(grp):
        w = grp[weight_col].values
        h = grp["happy"].values
        tw = float(w.sum())
        if tw == 0:
            return pd.Series({"n": int(len(grp)), "pct_very_happy": None,
                               "pct_pretty_happy": None, "pct_not_too_happy": None, "pct_happy": None})
        vh = float(((h == 1) * w).sum()) / tw * 100
        ph = float(((h == 2) * w).sum()) / tw * 100
        nh = float(((h == 3) * w).sum()) / tw * 100
        return pd.Series({"n": int(len(grp)), "pct_very_happy": round(vh, 1),
                          "pct_pretty_happy": round(ph, 1), "pct_not_too_happy": round(nh, 1),
                          "pct_happy": round(vh + ph, 1)})

    return df_valid.groupby("year").apply(_pcts, include_groups=False).reset_index()


def main():
    zip_path = RAW / "GSS_stata.zip"
    if not zip_path.exists():
        raise FileNotFoundError(f"Download GSS first: {zip_path}")

    print("Reading GSS from zip (this may take 1-2 minutes)...")
    with zipfile.ZipFile(zip_path) as z:
        with z.open("GSS_stata/gss7224_r3a.dta") as f:
            df = pd.read_stata(f, columns=NEEDED_COLS, convert_categoricals=False)

    for col in NEEDED_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # 1972-2018: use wtssall
    pre2021 = df[df["year"] <= 2018].copy()
    summary_pre = compute_happiness(pre2021, "wtssall")
    summary_pre["weight_var"] = "wtssall"

    # 2021-2024: use wtssps (panel cross-section weight)
    post2020 = df[df["year"] >= 2021].copy()
    summary_post = compute_happiness(post2020, "wtssps")
    summary_post["weight_var"] = "wtssps"

    combined = pd.concat([summary_pre, summary_post], ignore_index=True).sort_values("year")

    out = PROC / "gss_happiness_national_1972_2024.csv"
    combined.to_csv(out, index=False)
    print(f"Saved: {out} ({len(combined)} rows, years {combined.year.min()}-{combined.year.max()})")

    print("\nKey comparison years:")
    for yr in [1996, 2000, 2010, 2018, 2022, 2024]:
        row = combined[combined["year"] == yr]
        if len(row):
            r = row.iloc[0]
            print(f"  {yr}: {r.pct_happy:.1f}% happy (n={r.n:,.0f}, weight={r.weight_var})")


if __name__ == "__main__":
    main()
