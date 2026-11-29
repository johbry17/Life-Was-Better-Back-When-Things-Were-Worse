"""
Process all preliminary standardized datasets for Life Was Better project.

Runs all processing scripts in order. Safe to re-run.

Usage:
  python scripts/processing/process_all.py
"""

import subprocess, sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    ("extract_gss_happiness.py", "Extract GSS happiness and social trust (~2 min)"),
    ("process_geography.py", "Convert TIGER/Line shapefile to GeoPackage"),
    ("process_life_expectancy.py", "Build national and state life expectancy CSVs"),
    ("process_acs.py", "Process ACS income, housing, education into clean tables"),
]


def main():
    print("=" * 60)
    print("Processing all datasets")
    print("=" * 60)
    for script, description in SCRIPTS:
        path = SCRIPTS_DIR / script
        if not path.exists():
            print(f"\n  SKIP (not found): {script} — {description}")
            continue
        print(f"\n--- {description} ---")
        result = subprocess.run([sys.executable, str(path)], check=False)
        if result.returncode != 0:
            print(f"  WARNING: {script} exited with code {result.returncode}")

    print("\n" + "=" * 60)
    print("Processing complete. Check data/processed/ for outputs.")


if __name__ == "__main__":
    main()
