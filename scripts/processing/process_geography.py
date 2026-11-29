"""
Process TIGER/Line state boundaries into working formats.

Reads the Census TIGER/Line 2024 state shapefile and produces:
  - data/processed/states_2024.gpkg  (GeoPackage, GCS NAD83)
  - data/reference/state_fips_reference.csv  (FIPS/abbreviation/name crosswalk)
"""

import geopandas as gpd
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
RAW_GEO = BASE / "data" / "raw" / "geography"
PROC = BASE / "data" / "processed"
REF = BASE / "data" / "reference"
PROC.mkdir(exist_ok=True)
REF.mkdir(exist_ok=True)


def main():
    zip_path = RAW_GEO / "tl_2024_us_state.zip"
    if not zip_path.exists():
        raise FileNotFoundError(f"Download geography first: {zip_path}")

    print("Reading TIGER/Line 2024 state boundaries...")
    gdf = gpd.read_file(f"zip://{zip_path}")
    print(f"  Total features: {len(gdf)}")

    # Restrict to 50 states + DC (FIPS 01-56, excluding 60/66/69/72/74/78 territories)
    states = gdf[gdf["STATEFP"].astype(int) <= 56].copy().sort_values("STUSPS").reset_index(drop=True)
    print(f"  States + DC: {len(states)}")

    # GeoPackage
    gpkg_path = PROC / "states_2024.gpkg"
    states.to_file(gpkg_path, driver="GPKG")
    print(f"  Saved: {gpkg_path} ({gpkg_path.stat().st_size / 1024:.0f} KB)")

    # Reference CSV
    ref = states[["STATEFP", "STUSPS", "NAME"]].copy()
    ref.columns = ["state_fips", "state_abbr", "state_name"]
    ref_path = REF / "state_fips_reference.csv"
    ref.to_csv(ref_path, index=False)
    print(f"  Saved: {ref_path}")
    print("\nCRS:", states.crs)


if __name__ == "__main__":
    main()
