"""
Process World Happiness Report data for the United States.

Source: WHR 2026 (World Happiness Report), Figure 2.1 data file
  WHR26_Data_Figure_2.1.xlsx
  URL: https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx
  Coverage: 2011-2025, annual, 150+ countries

The life evaluation score is based on the Cantril ladder (0-10 scale),
using a 3-year rolling average. The rank reflects position among all
countries in the dataset for that year.

Output: data/processed/world_happiness_us_2011_2025.csv
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
RAW = ROOT / "data" / "raw" / "wellbeing" / "WHR26_Data_Figure_2.1.xlsx"
PROC = ROOT / "data" / "processed"


def main() -> None:
    print("Processing World Happiness Report US data...")

    df = pd.read_excel(RAW, sheet_name=0)
    us = df[df["Country name"] == "United States"].copy()

    us = us[["Year", "Rank", "Life evaluation (3-year average)",
             "Lower whisker", "Upper whisker"]].copy()
    us.columns = ["year", "rank", "life_evaluation", "ci_lower", "ci_upper"]
    us["year"] = us["year"].astype(int)
    us = us.sort_values("year").reset_index(drop=True)

    print(f"  Years: {us['year'].min()}-{us['year'].max()}")
    print(f"  2011 score: {us.loc[us['year']==2011,'life_evaluation'].values[0]:.2f} (rank #{int(us.loc[us['year']==2011,'rank'].values[0])})")
    print(f"  2025 score: {us.loc[us['year']==2025,'life_evaluation'].values[0]:.2f} (rank #{int(us.loc[us['year']==2025,'rank'].values[0])})")

    out = PROC / "world_happiness_us_2011_2025.csv"
    us.to_csv(out, index=False)
    print(f"  Saved: {out.name} ({len(us)} rows)")


if __name__ == "__main__":
    main()
