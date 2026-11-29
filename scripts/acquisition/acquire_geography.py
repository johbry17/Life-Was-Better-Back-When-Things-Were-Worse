"""
Acquire geographic reference data for Life Was Better project.

Sources:
  - Census TIGER/Line 2024 state boundaries (shapefile, ~10MB zip)
    Includes: 50 states + DC + territories
    CRS: GCS NAD83 (EPSG:4269)
    Fields: STATEFP (FIPS), STUSPS (abbreviation), NAME (full name), ALAND, AWATER

Additional reference data (documented for future extension):
  - TIGER/Line 2024 counties: https://www2.census.gov/geo/tiger/TIGER2024/COUNTY/tl_2024_us_county.zip (~75MB)
  - Census region/division crosswalk: available from Census Bureau
  - Urban/rural classification: Census RUCA codes or USDA rural-urban continuum codes

Coordinate reference system note:
  - State boundaries are provided as GCS NAD83 (geographic, not projected).
  - For area calculations or distance-based analyses, project to a suitable
    equal-area projection such as EPSG:9311 (US National Atlas Equal Area).
  - State boundaries have not changed since the mid-20th century; 2024 TIGER
    boundaries are appropriate for all historical comparisons in this project.

Usage:
  python scripts/acquisition/acquire_geography.py
"""

import sys, requests
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from utilities.utils import download, ACQUISITION_DATE

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "geography"
RAW.mkdir(parents=True, exist_ok=True)

TIGER_BASE = "https://www2.census.gov/geo/tiger/TIGER2024"


def main():
    print("=" * 60)
    print("Acquiring GEOGRAPHY data")
    print("=" * 60)
    session = requests.Session()

    download(
        f"{TIGER_BASE}/STATE/tl_2024_us_state.zip",
        RAW / "tl_2024_us_state.zip",
        "Census TIGER/Line 2024 state boundaries (GCS NAD83, shapefile)",
        session=session,
    )

    print("\nTo convert to GeoPackage for GeoPandas use:")
    print("  python scripts/processing/process_geography.py")
    print("\nDone.")


if __name__ == "__main__":
    main()
