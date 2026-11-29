"""
Acquire all data sources for Life Was Better project.

Runs all individual acquisition scripts in order.
Safe to re-run: existing files are skipped.

Usage:
  python scripts/acquisition/acquire_all.py

Environment:
  CENSUS_API_KEY  — required for ACS state-level data (B19013, B25070, B25091, B15003)
  Copy .env.example to .env and add your key (free from api.census.gov/data/key_signup.html)
"""

import subprocess, sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "acquire_income.py",
    "acquire_health.py",
    "acquire_safety.py",
    "acquire_education.py",
    "acquire_wellbeing.py",
    "acquire_geography.py",
]


def main():
    print("=" * 60)
    print("Acquiring ALL data sources")
    print("=" * 60)
    for script in SCRIPTS:
        path = SCRIPTS_DIR / script
        print(f"\n{'=' * 60}")
        print(f"Running: {script}")
        print("=" * 60)
        result = subprocess.run([sys.executable, str(path)], check=False)
        if result.returncode != 0:
            print(f"  WARNING: {script} exited with code {result.returncode}")

    print("\n" + "=" * 60)
    print("All acquisition scripts complete.")
    print("Run processing scripts next:")
    print("  python scripts/processing/process_all.py")


if __name__ == "__main__":
    main()
