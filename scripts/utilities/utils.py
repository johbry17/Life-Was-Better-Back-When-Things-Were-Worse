"""
Shared utilities for the Life Was Better project.
"""

import hashlib
import os
import requests
import subprocess
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
METADATA_DIR = BASE_DIR / "data" / "metadata"

HEADERS = {"User-Agent": "Mozilla/5.0 (Life Was Better research project)"}

ACQUISITION_DATE = datetime.now().strftime("%Y-%m-%d")


def download(url: str, dest: Path, label: str = "", session: requests.Session = None) -> dict:
    """
    Download a file if it does not already exist. Returns a manifest entry dict.
    Uses requests by default; pass session to reuse a session.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        md5 = _md5(dest)
        print(f"  SKIP (exists): {dest.name}")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": dest.stat().st_size, "md5": md5,
                "date": ACQUISITION_DATE, "status": "existing"}

    s = session or requests.Session()
    s.headers.update(HEADERS)
    try:
        r = s.get(url, timeout=120, stream=True)
        r.raise_for_status()
        md5 = hashlib.md5()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(65536):
                f.write(chunk)
                md5.update(chunk)
        checksum = md5.hexdigest()
        size = dest.stat().st_size
        print(f"  OK  {size:>12,} bytes | {dest.name} | md5:{checksum[:8]}")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": size, "md5": checksum,
                "date": ACQUISITION_DATE, "status": "downloaded"}
    except Exception as e:
        print(f"  FAIL: {dest.name}: {e}")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": 0, "md5": "FAILED",
                "date": ACQUISITION_DATE, "status": f"failed: {e}"}


def download_curl(url: str, dest: Path, label: str = "") -> dict:
    """
    Download using system curl. Used for sites that block Python requests (e.g., fbi.gov).
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        md5 = _md5(dest)
        print(f"  SKIP (exists): {dest.name}")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": dest.stat().st_size, "md5": md5,
                "date": ACQUISITION_DATE, "status": "existing"}
    try:
        result = subprocess.run(
            ["curl", "-L", "-A", "Mozilla/5.0", "-o", str(dest), url, "--max-time", "120"],
            capture_output=True, text=True
        )
        if result.returncode != 0 or not dest.exists() or dest.stat().st_size < 1000:
            raise RuntimeError(f"curl failed: {result.stderr[:200]}")
        md5 = _md5(dest)
        size = dest.stat().st_size
        print(f"  OK  {size:>12,} bytes | {dest.name} (via curl)")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": size, "md5": md5,
                "date": ACQUISITION_DATE, "status": "downloaded"}
    except Exception as e:
        print(f"  FAIL: {dest.name}: {e}")
        return {"label": label, "url": url, "file": str(dest),
                "size_bytes": 0, "md5": "FAILED",
                "date": ACQUISITION_DATE, "status": f"failed: {e}"}


def _md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()
