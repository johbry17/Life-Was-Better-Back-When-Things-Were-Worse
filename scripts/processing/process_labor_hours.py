"""
Process BLS working hours data (FRED series) and OECD average annual hours.

Sources:
  data/raw/labor/AWHNONAG.csv        -- BLS/FRED: avg weekly hours, production &
                                        nonsupervisory employees, total private
                                        (not seasonally adjusted, monthly, 1964–)
  data/raw/labor/CEU0500000007.csv   -- BLS/FRED: avg weekly hours, all employees,
                                        total private (seasonally adjusted, 1964–)
  data/raw/labor/oecd_avg_annual_hours_worked_1988_2024.csv
                                     -- OECD avg annual hours actually worked per worker
                                        (10 countries, 1988–2024)

Outputs:
  data/processed/working_hours_national_1964_2026.csv
      year, avg_weekly_hours_nonsupervisory, avg_weekly_hours_all_employees,
      oecd_annual_hours_usa

  data/processed/working_hours_oecd_2023.csv
      country, annual_hours_2023
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW  = ROOT / "data" / "raw" / "labor"
OUT  = ROOT / "data" / "processed"

COUNTRY_NAMES = {
    "FRA": "France",
    "DEU": "Germany",
    "ITA": "Italy",
    "NLD": "Netherlands",
    "SWE": "Sweden",
    "GBR": "United Kingdom",
    "USA": "United States",
    "CAN": "Canada",
    "JPN": "Japan",
    "KOR": "South Korea",
}


def main():
    # --- BLS monthly series → annual averages ---
    awn = pd.read_csv(RAW / "AWHNONAG.csv", parse_dates=["observation_date"])
    awn["year"] = awn.observation_date.dt.year
    awn_ann = awn.groupby("year")["AWHNONAG"].mean().round(2).reset_index()
    awn_ann.columns = ["year", "avg_weekly_hours_nonsupervisory"]

    ceu = pd.read_csv(RAW / "CEU0500000007.csv", parse_dates=["observation_date"])
    ceu["year"] = ceu.observation_date.dt.year
    ceu_ann = ceu.groupby("year")["CEU0500000007"].mean().round(2).reset_index()
    ceu_ann.columns = ["year", "avg_weekly_hours_all_employees"]

    # --- OECD US annual hours ---
    oecd_file = next(RAW.glob("oecd*.csv"))
    oecd = pd.read_csv(oecd_file)
    oecd["country"] = oecd["REF_AREA"].map(COUNTRY_NAMES)
    oecd_us = (
        oecd[oecd.REF_AREA == "USA"][["TIME_PERIOD", "OBS_VALUE"]]
        .rename(columns={"TIME_PERIOD": "year", "OBS_VALUE": "oecd_annual_hours_usa"})
    )

    # --- Merge national series ---
    national = (
        awn_ann
        .merge(ceu_ann, on="year", how="outer")
        .merge(oecd_us, on="year", how="outer")
        .sort_values("year")
    )
    national.to_csv(OUT / "working_hours_national_1964_2026.csv", index=False)
    print(f"National series: {len(national)} rows")

    # --- OECD cross-country snapshot for most recent year with US data ---
    latest_us_year = oecd_us.dropna().year.max()
    oecd_snapshot = (
        oecd[oecd.TIME_PERIOD == latest_us_year][["country", "OBS_VALUE"]]
        .dropna(subset=["country"])
        .rename(columns={"OBS_VALUE": "annual_hours_2023"})
        .sort_values("annual_hours_2023", ascending=False)
        .reset_index(drop=True)
    )
    oecd_snapshot.to_csv(OUT / "working_hours_oecd_2023.csv", index=False)
    print(f"OECD snapshot ({latest_us_year}): {len(oecd_snapshot)} countries")
    print(oecd_snapshot.to_string())

    # Key comparison
    us = awn_ann[awn_ann.year == 1996].avg_weekly_hours_nonsupervisory.values[0]
    us2 = awn_ann[awn_ann.year == 2024].avg_weekly_hours_nonsupervisory.values[0]
    print(f"\nAWHNONAG: 1996={us:.2f} hrs/wk -> 2024={us2:.2f} hrs/wk")
    us_oecd = float(oecd_us[oecd_us.year == 1996].oecd_annual_hours_usa.values[0])
    us_oecd2 = float(oecd_us[oecd_us.year == 2023].oecd_annual_hours_usa.values[0])
    print(f"OECD US: 1996={us_oecd:.0f} hrs/yr -> 2023={us_oecd2:.0f} hrs/yr")


if __name__ == "__main__":
    main()
