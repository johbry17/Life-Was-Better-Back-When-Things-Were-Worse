"""
Process CMS National Health Expenditure Accounts (NHE25) data.

Source: Centers for Medicare & Medicaid Services, NHE25_Summary.xlsx
Extracted from: data/raw/healthcare_cost/nhe25_summary/NHE25_Summary.xlsx

Outputs:
  data/processed/national_healthcare_expenditure_1960_2025.csv

Variables:
  year                    -- Calendar year
  nhe_total_billions      -- Total NHE, nominal $ billions
  nhe_percap_nominal      -- NHE per capita, nominal dollars
  nhe_pct_gdp             -- NHE as % of GDP
  us_pop_millions         -- US resident population, millions
  cpi_u                   -- CPI-U annual average (BLS, 1982-84=100)
  nhe_percap_2023dollars  -- NHE per capita, real 2023 dollars (CPI-U deflated)
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SRC  = ROOT / "data" / "raw" / "healthcare_cost" / "nhe25_summary" / "NHE25_Summary.xlsx"
OUT  = ROOT / "data" / "processed" / "national_healthcare_expenditure_1960_2025.csv"


# CPI-U annual averages (BLS, 1982-84=100), 1960–2025
# Source: BLS Historical CPI-U, Series CUUR0000SA0
CPI_U = {
    1960: 29.6,  1961: 29.9,  1962: 30.2,  1963: 30.6,  1964: 31.0,
    1965: 31.5,  1966: 32.5,  1967: 33.4,  1968: 34.8,  1969: 36.7,
    1970: 38.8,  1971: 40.5,  1972: 41.8,  1973: 44.4,  1974: 49.3,
    1975: 53.8,  1976: 56.9,  1977: 60.6,  1978: 65.2,  1979: 72.6,
    1980: 82.4,  1981: 90.9,  1982: 96.5,  1983: 99.6,  1984: 103.9,
    1985: 107.6, 1986: 109.6, 1987: 113.6, 1988: 118.3, 1989: 124.0,
    1990: 130.7, 1991: 136.2, 1992: 140.3, 1993: 144.5, 1994: 148.2,
    1995: 152.4, 1996: 156.9, 1997: 160.5, 1998: 163.0, 1999: 166.6,
    2000: 172.2, 2001: 177.1, 2002: 179.9, 2003: 184.0, 2004: 188.9,
    2005: 195.3, 2006: 201.6, 2007: 207.3, 2008: 215.3, 2009: 214.5,
    2010: 218.1, 2011: 224.9, 2012: 229.6, 2013: 233.0, 2014: 236.7,
    2015: 237.0, 2016: 240.0, 2017: 245.1, 2018: 251.1, 2019: 255.7,
    2020: 258.8, 2021: 270.9, 2022: 292.7, 2023: 304.7, 2024: 313.6,
    2025: 319.1,  # approximate
}
BASE_CPI = CPI_U[2023]


def main():
    xl = pd.ExcelFile(SRC)
    df = pd.read_excel(xl, sheet_name="NHE25", header=None)

    year_row = df.iloc[1, 1:].tolist()
    years = [int(y) for y in year_row if not pd.isna(y)]

    def row(i):
        return df.iloc[i, 1:].tolist()[:len(years)]

    result = pd.DataFrame({
        "year":               years,
        "nhe_total_billions": row(2),
        "nhe_percap_nominal": row(24),
        "nhe_pct_gdp":        row(30),
        "us_pop_millions":    row(8),
    })

    result["cpi_u"] = result["year"].map(CPI_U)
    result["nhe_percap_2023dollars"] = (
        result["nhe_percap_nominal"] * (BASE_CPI / result["cpi_u"])
    ).round(0)

    result.to_csv(OUT, index=False)
    print(f"Saved {len(result)} rows to {OUT.name}")

    r96 = result.loc[result.year == 1996]
    r23 = result.loc[result.year == 2023]
    print(f"1996: ${float(r96.nhe_percap_nominal.values[0]):,.0f} nominal | "
          f"${float(r96.nhe_percap_2023dollars.values[0]):,.0f} (2023$) | "
          f"{float(r96.nhe_pct_gdp.values[0]):.1f}% of GDP")
    print(f"2023: ${float(r23.nhe_percap_nominal.values[0]):,.0f} nominal | "
          f"${float(r23.nhe_percap_2023dollars.values[0]):,.0f} (2023$) | "
          f"{float(r23.nhe_pct_gdp.values[0]):.1f}% of GDP")


if __name__ == "__main__":
    main()
