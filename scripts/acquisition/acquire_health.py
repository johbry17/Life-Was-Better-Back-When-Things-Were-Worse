"""
Acquire health (life expectancy) data for Life Was Better project.

Sources:
  - CDC Socrata: NCHS Death Rates and Life Expectancy at Birth, 1900-2018 (national)
  - NCHS HUS 2020-21 LExpMort.xlsx: Life expectancy time series 1900-2019 (national)
  - NVSR 74-06 Table01/02/03: National life tables by sex, 2023
  - NVSR 74-02 Table01/02/03: National life tables by sex, 2022
  - NVSR 74-12 [ST]1.xlsx: State total-population life tables, 2022 (all 50 states + DC)
  - NCHS HUS 2020-21 IMMort.xlsx: Infant mortality time series (bonus extension indicator)

For state life expectancy 1995/1996 (not available as NCHS digital files):
  - Use CDC WONDER mortality database: https://wonder.cdc.gov/
  - Query: Compressed Mortality File (CMF) 1979-2004, age-specific death rates by state
  - Life tables can then be constructed from age-specific death rates

Usage:
  python scripts/acquisition/acquire_health.py
"""

import sys, requests
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, ACQUISITION_DATE

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "health"
RAW.mkdir(parents=True, exist_ok=True)

HUS_BASE = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/Health_US/hus20-21tables/"
NVSR_BASE = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/"

STATES_51 = [
    "AK","AL","AR","AZ","CA","CO","CT","DC","DE","FL","GA","HI","IA","ID","IL","IN",
    "KS","KY","LA","MA","MD","ME","MI","MN","MO","MS","MT","NC","ND","NE","NH","NJ",
    "NM","NV","NY","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VA","VT","WA","WI","WV","WY",
]


def main():
    print("=" * 60)
    print("Acquiring HEALTH data")
    print("=" * 60)
    session = requests.Session()

    # National historical life expectancy time series
    print("\n--- CDC Socrata: national LE 1900-2018 ---")
    download(
        "https://data.cdc.gov/api/views/w9j2-ggv5/rows.csv?accessType=DOWNLOAD",
        RAW / "cdc_life_expectancy_national_1900_2018.csv",
        "CDC NCHS: Death rates and life expectancy at birth by race/sex, 1900-2018",
        session=session,
    )

    print("\n--- HUS 2020-21 tables ---")
    download(f"{HUS_BASE}LExpMort.xlsx", RAW / "hus2021_LExpMort.xlsx",
             "NCHS Health US 2020-21: Life expectancy and mortality by sex/race, 1900-2019",
             session=session)
    download(f"{HUS_BASE}IMMort.xlsx", RAW / "hus2021_IMMort.xlsx",
             "NCHS Health US 2020-21: Infant mortality by race, historical",
             session=session)

    print("\n--- NVSR 74-06: national life tables 2023 ---")
    for tbl in ["Table01", "Table02", "Table03"]:
        # Table01=total, Table02=male, Table03=female
        label_map = {"Table01": "total population", "Table02": "males", "Table03": "females"}
        download(f"{NVSR_BASE}74-06/{tbl}.xlsx",
                 RAW / f"nvsr74_06_{tbl}_LE_national_2023.xlsx",
                 f"NVSR 74-06 {tbl}: Complete life table {label_map[tbl]}, 2023",
                 session=session)

    print("\n--- NVSR 74-02: national life tables 2022 ---")
    for tbl in ["Table01", "Table02", "Table03"]:
        download(f"{NVSR_BASE}74-02/{tbl}.xlsx",
                 RAW / f"nvsr74_02_{tbl}_LE_national_2022.xlsx",
                 f"NVSR 74-02 {tbl}: Complete life table, 2022",
                 session=session)

    print("\n--- NVSR 74-12: state life tables 2022 (total population) ---")
    state_dir = RAW / "nvsr74_12_state_LE_2022"
    state_dir.mkdir(exist_ok=True)
    for st in STATES_51:
        download(f"{NVSR_BASE}74-12/{st}1.xlsx",
                 state_dir / f"{st}1.xlsx",
                 f"NVSR 74-12 {st}: State life table total population, 2022",
                 session=session)

    print("\nDone.")


if __name__ == "__main__":
    main()
