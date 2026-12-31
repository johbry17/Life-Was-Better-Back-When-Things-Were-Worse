"""
MEPS Healthcare Cost Extraction Script
=======================================
Extracts weighted national estimates from MEPS Full-Year Consolidated (FYC) files:
  - Mean total healthcare expenditure per person (TOTEXP{yy})
  - Mean out-of-pocket expenditure per person (TOTSLF{yy})
  - Percent uninsured all year (INSCOV{yy} == 3)
  - Percent with any private insurance (INSCOV{yy} == 1)

NOTE ON INSCOV INTERPRETATION:
  INSCOV=1: had any private insurance at any point during the year
  INSCOV=2: public coverage only (no private)
  INSCOV=3: uninsured ALL YEAR (never covered)
  The pct_uninsured metric here is the full-year uninsured rate, which is
  more conservative than point-in-time or any-time-during-year estimates.
  Published CPS/CDC figures (~15-16% for 1996) capture any-time uninsured,
  while MEPS INSCOV=3 gives the stricter "all year" measure (~12% for 1996).

Data sources:
  - ASCII fixed-width .dat files (1996-2016): column positions fetched from
    AHRQ Stata format programs (h{nn}stu.txt) and data read with pandas.read_fwf
  - Excel .xlsx files (2017-2023): lxml iterparse of xl/worksheets/sheet1.xml
    (direct XML parsing is used because openpyxl is very slow for 100-150MB files)

TECHNICAL NOTES:
  1. DAT files: AHRQ publishes Stata (.stu.txt) format programs at
     https://meps.ahrq.gov/mepsweb/data_stats/download_data/pufs/h{nn}/h{nn}stu.txt
     These contain infix column positions. The regex handles both typed lines
     ("  int    TOTEXP16  2782-2787") and untyped ("  TOTEXP10  2730-2735").
  2. XLSX files: openpyxl and pandas.read_excel are prohibitively slow for 100-150MB
     xlsx files (2-3 min/file). Direct lxml iterparse of sheet1.xml is used instead,
     reading only the needed columns (~2-3 min/file, faster for some).
  3. Some xlsx files have malformed dates in docProps/core.xml (e.g., '2021- 7-28T')
     which would crash openpyxl. The lxml approach bypasses this entirely.
  4. h224xlsx.zip contains 'H224.xlsx' (uppercase H), unlike other files.

Inflation adjustment:
  All dollar amounts converted to 2023 dollars using BLS CPI-U annual averages.

Output:
  data/raw/healthcare_cost/meps_extract_1996_2023.csv   - raw weighted estimates
  data/processed/healthcare_cost_meps_1996_2023.csv     - same, inflation-adjusted
"""

import io
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import requests

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
MEPS_DIR = BASE_DIR / "data" / "raw" / "manual_extract" / "meps"
RAW_OUT  = BASE_DIR / "data" / "raw" / "healthcare_cost" / "meps_extract_1996_2023.csv"
PROC_OUT = BASE_DIR / "data" / "processed" / "healthcare_cost_meps_1996_2023.csv"

# MEPS FYC file numbers by year (from PUFID.csv filtered to ABBREV='FYC')
# Format: year -> (file_num_str, format)
# format: 'dat' or 'xlsx'
YEAR_FILES = {
    1996: ("h12",   "dat"),
    1997: ("h20",   "dat"),
    1998: ("h28",   "dat"),
    1999: ("h38",   "dat"),
    2000: ("h50",   "dat"),
    2001: ("h60",   "dat"),
    2002: ("h70",   "dat"),
    2003: ("h79",   "dat"),
    2004: ("h89",   "dat"),
    2005: ("h97",   "dat"),
    2006: ("h105",  "dat"),
    2007: ("h113",  "dat"),
    2008: ("h121",  "dat"),
    2009: ("h129",  "dat"),
    2010: ("h138",  "dat"),
    2011: ("h147",  "dat"),
    2012: ("h155",  "dat"),
    2013: ("h163",  "dat"),
    2014: ("h171",  "dat"),
    2015: ("h181",  "dat"),
    2016: ("h192",  "dat"),
    2017: ("h201",  "xlsx"),
    2018: ("h209",  "xlsx"),
    2019: ("h216",  "xlsx"),
    2020: ("h224",  "xlsx"),   # inner name is 'H224.xlsx' (uppercase H)
    2021: ("h233",  "xlsx"),
    2022: ("h243",  "xlsx"),
    2023: ("h251",  "xlsx"),
}

# Map outer zip -> inner xlsx name (some files use uppercase)
XLSX_INNER_NAME = {
    "h224": "H224.xlsx",  # uppercase H
}
def get_xlsx_inner_name(file_name: str) -> str:
    return XLSX_INNER_NAME.get(file_name, f"{file_name}.xlsx")

# CPI-U annual averages (BLS series CUUR0000SA0)
# Source: https://www.bls.gov/cpi/tables/supplemental-files/historical-cpi-u-202501.xlsx
CPI_U = {
    1996: 156.9, 1997: 160.5, 1998: 163.0, 1999: 166.6, 2000: 172.2,
    2001: 177.1, 2002: 179.9, 2003: 184.0, 2004: 188.9, 2005: 195.3,
    2006: 201.6, 2007: 207.3, 2008: 215.3, 2009: 214.5, 2010: 218.1,
    2011: 224.9, 2012: 229.6, 2013: 233.0, 2014: 236.7, 2015: 237.0,
    2016: 240.0, 2017: 245.1, 2018: 251.1, 2019: 255.7, 2020: 258.8,
    2021: 270.9, 2022: 292.7, 2023: 304.7,
}
CPI_BASE_YEAR = 2023  # target dollar year

# INSCOV codes
INSCOV_PRIVATE    = 1   # any private insurance
INSCOV_PUBLIC     = 2   # public only
INSCOV_UNINSURED  = 3   # uninsured

AHRQ_STA_BASE = "https://meps.ahrq.gov/mepsweb/data_stats/download_data/pufs/{fn}/{fn}stu.txt"


# ---------------------------------------------------------------------------
# Utility: parse Stata infix format file to get column positions
# ---------------------------------------------------------------------------

def fetch_stata_format(file_name: str) -> str:
    """
    Return the AHRQ Stata format file text for a given MEPS FYC file.

    Checks for a locally cached copy at MEPS_DIR/{file_name}stu.txt first;
    falls back to downloading from AHRQ if not found.
    """
    local_path = MEPS_DIR / f"{file_name}stu.txt"
    if local_path.exists():
        return local_path.read_text(encoding="utf-8", errors="replace")
    url = AHRQ_STA_BASE.format(fn=file_name)
    resp = requests.get(url, timeout=60)
    resp.raise_for_status()
    return resp.text


def parse_stata_colspecs(stata_text: str, variables: list[str]) -> dict[str, tuple[int, int]]:
    """
    Parse a Stata 'infix' format file to extract 1-indexed column positions.
    Returns dict: varname -> (start_1indexed, end_1indexed)

    Handles two Stata infix formats:
      - Typed:   "  int    TOTEXP16  2782-2787"  (most years)
      - Untyped: "         TOTEXP10  2730-2735"  (some years, e.g. 2010)
    """
    pattern = re.compile(
        r'^\s+(?:\w+\s+)?(' + '|'.join(re.escape(v) for v in variables) + r')\s+(\d+)-(\d+)',
        re.MULTILINE | re.IGNORECASE
    )
    colspecs = {}
    for m in pattern.finditer(stata_text):
        varname = m.group(1).upper()
        start   = int(m.group(2))
        end     = int(m.group(3))
        colspecs[varname] = (start, end)
    return colspecs


def stata_to_pandas_colspecs(colspecs_1idx: dict) -> list[tuple[int, int]]:
    """Convert Stata 1-indexed [start, end] to pandas 0-indexed [start, end)."""
    return [(s - 1, e) for s, e in colspecs_1idx.values()]


# ---------------------------------------------------------------------------
# Fix openpyxl date parsing bug in some MEPS xlsx files
# ---------------------------------------------------------------------------

def fix_xlsx_core_xml(outer_zip_path: str, inner_name: str) -> io.BytesIO:
    """
    Some MEPS xlsx files have malformed dates like '2021- 7-28T12:27:51Z'
    in docProps/core.xml. This function patches the bytes and returns a
    corrected BytesIO suitable for openpyxl.
    """
    with zipfile.ZipFile(outer_zip_path) as oz:
        with oz.open(inner_name) as f:
            xlsx_bytes = f.read()

    buf_in  = io.BytesIO(xlsx_bytes)
    buf_out = io.BytesIO()

    with zipfile.ZipFile(buf_in, 'r') as xz_in, \
         zipfile.ZipFile(buf_out, 'w', compression=zipfile.ZIP_DEFLATED) as xz_out:
        for item in xz_in.infolist():
            data = xz_in.read(item.filename)
            if item.filename == 'docProps/core.xml':
                text = data.decode('utf-8', errors='replace')
                # Fix single-digit month: '2021- 7-28' -> '2021-07-28'
                text = re.sub(r'(\d{4})- ?(\d)-', r'\g<1>-0\g<2>-', text)
                # Fix single-digit day: '2021-07- 8' -> '2021-07-08'
                text = re.sub(r'(\d{4}-\d{2})- ?(\d)T', r'\g<1>-0\g<2>T', text)
                data = text.encode('utf-8')
            xz_out.writestr(item, data)

    buf_out.seek(0)
    return buf_out


# ---------------------------------------------------------------------------
# Weighted statistics helpers
# ---------------------------------------------------------------------------

def weighted_mean(values: pd.Series, weights: pd.Series) -> float:
    mask = values.notna() & weights.notna() & (weights > 0) & (values >= 0)
    v = values[mask]
    w = weights[mask]
    if len(v) == 0:
        return np.nan
    return float(np.average(v, weights=w))


def weighted_pct(condition: pd.Series, weights: pd.Series) -> float:
    """Return weighted percentage (0-100) of condition being True."""
    mask = condition.notna() & weights.notna() & (weights > 0)
    c = condition[mask].astype(float)
    w = weights[mask]
    if len(c) == 0:
        return np.nan
    return float(np.average(c, weights=w)) * 100.0


# ---------------------------------------------------------------------------
# Process a single Excel year using lxml iterparse (direct XML parsing)
# ---------------------------------------------------------------------------

def process_xlsx_year(year: int, file_name: str) -> dict:
    """
    Read MEPS FYC xlsx file using lxml iterparse on xl/worksheets/sheet1.xml.

    openpyxl and pandas.read_excel are avoided because they are very slow
    (2-3 min) for MEPS xlsx files (100-150MB each). lxml iterparse on the
    raw XML is comparably fast but avoids the openpyxl overhead.
    """
    try:
        from lxml import etree
    except ImportError:
        raise ImportError("lxml required for xlsx parsing: pip install lxml")

    NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    yy = str(year)[2:]

    totexp_col = f"TOTEXP{yy}".upper()
    totslf_col = f"TOTSLF{yy}".upper()
    inscov_col = f"INSCOV{yy}".upper()
    perwt_col  = f"PERWT{yy}F".upper()
    wanted     = {totexp_col, totslf_col, inscov_col, perwt_col}

    zip_path   = MEPS_DIR / f"{file_name}xlsx.zip"
    inner_name = get_xlsx_inner_name(file_name)

    print(f"  Reading {year} from {zip_path.name} (lxml XML parse)...")

    with zipfile.ZipFile(zip_path) as oz:
        xlsx_bytes = oz.read(inner_name)

    with zipfile.ZipFile(io.BytesIO(xlsx_bytes)) as xlsx:
        # Build shared string table (column headers are stored as shared strings)
        shared: list[str] = []
        if "xl/sharedStrings.xml" in xlsx.namelist():
            for _, elem in etree.iterparse(xlsx.open("xl/sharedStrings.xml"),
                                           tag=f"{{{NS}}}t"):
                shared.append(elem.text or "")
                elem.clear()

        col_map: dict[str, str] = {}   # excel col letters -> canonical name
        rows_data = {c: [] for c in wanted}
        header_done = False

        def col_letters(ref: str) -> str:
            return "".join(c for c in ref if c.isalpha())

        with xlsx.open("xl/worksheets/sheet1.xml") as f:
            for _, elem in etree.iterparse(f, events=("end",),
                                           tag=(f"{{{NS}}}row",)):
                if not header_done:
                    for cell in elem:
                        v = cell.find(f"{{{NS}}}v")
                        if v is None:
                            continue
                        cl = col_letters(cell.get("r", ""))
                        if cell.get("t", "") == "s":
                            hdr = shared[int(v.text)].upper()
                            if hdr in wanted:
                                col_map[cl] = hdr
                    header_done = True
                else:
                    rv: dict[str, float | None] = {}
                    for cell in elem:
                        cl = col_letters(cell.get("r", ""))
                        if cl in col_map:
                            v = cell.find(f"{{{NS}}}v")
                            rv[col_map[cl]] = float(v.text) if v is not None else None
                    for col in wanted:
                        rows_data[col].append(rv.get(col))
                elem.clear()

    df = pd.DataFrame(rows_data)
    df = df.apply(pd.to_numeric, errors="coerce")
    return _calc_stats(df, year, totexp_col, totslf_col, inscov_col, perwt_col,
                       source="microdata_extract_xlsx")


# ---------------------------------------------------------------------------
# Process a single DAT year
# ---------------------------------------------------------------------------

def process_dat_year(year: int, file_name: str) -> dict:
    yy = str(year)[2:]   # e.g. '96' for 1996

    totexp_var = f"TOTEXP{yy}"
    totslf_var = f"TOTSLF{yy}"
    inscov_var = f"INSCOV{yy}"
    # Weight variable: PERWT{yy}F for most years; WTDPER{yy} for some older files
    perwt_candidates = [f"PERWT{yy}F", f"WTDPER{yy}", f"PERWT{yy}"]

    print(f"  Reading {year} from {zip_path.name}...")
    local_format_path = MEPS_DIR / f"{file_name}stu.txt"
    if local_format_path.exists():
        print(f"    Reading local Stata format file: {local_format_path.name}")
    else:
        print(f"    Fetching Stata format from AHRQ website...")
    try:
        stata_text = fetch_stata_format(file_name)
    except Exception as e:
        print(f"    WARNING: Could not fetch Stata format for {year}: {e}")
        return _fallback_published(year)

    # Find the weight variable that exists
    perwt_var = None
    for cand in perwt_candidates:
        if re.search(r'\b' + re.escape(cand) + r'\b', stata_text, re.IGNORECASE):
            perwt_var = cand
            break
    if perwt_var is None:
        print(f"    WARNING: No weight variable found for {year}")
        return _fallback_published(year)

    # Parse column positions
    variables = [totexp_var, totslf_var, inscov_var, perwt_var]
    colspecs_1idx = parse_stata_colspecs(stata_text, variables)
    missing = [v for v in variables if v.upper() not in colspecs_1idx]
    if missing:
        print(f"    WARNING: Variables not found in Stata format: {missing}")
        return _fallback_published(year)

    # Convert to pandas 0-indexed colspecs (start inclusive, end exclusive)
    ordered_vars   = [v.upper() for v in variables]
    ordered_specs  = [(colspecs_1idx[v][0] - 1, colspecs_1idx[v][1]) for v in ordered_vars]

    print(f"    Column positions: {dict(zip(ordered_vars, ordered_specs))}")

    # Read fixed-width DAT file
    with zipfile.ZipFile(zip_path) as z:
        dat_name = z.namelist()[0]
        with z.open(dat_name) as f:
            df = pd.read_fwf(f, colspecs=ordered_specs, header=None, names=ordered_vars)

    df = df.apply(pd.to_numeric, errors='coerce')
    return _calc_stats(df, year,
                       totexp_var.upper(), totslf_var.upper(),
                       inscov_var.upper(), perwt_var.upper(),
                       source="microdata_extract_dat")


# ---------------------------------------------------------------------------
# Calculate weighted statistics
# ---------------------------------------------------------------------------

def _calc_stats(df: pd.DataFrame, year: int,
                totexp_col: str, totslf_col: str,
                inscov_col: str, perwt_col: str,
                source: str) -> dict:

    w = df[perwt_col]

    mean_totexp = weighted_mean(df[totexp_col], w)
    mean_totslf = weighted_mean(df[totslf_col], w)

    # Restrict insurance calculations to observations with valid INSCOV (not NaN).
    # df[inscov_col] == CODE returns False for NaN values (NaN comparisons are False
    # in pandas), so without this mask those observations would enter the denominator
    # as "not uninsured", understating the uninsured rate.
    valid_inscov = df[inscov_col].notna()
    pct_uninsured = weighted_pct(df.loc[valid_inscov, inscov_col] == INSCOV_UNINSURED,
                                  w[valid_inscov])
    pct_private   = weighted_pct(df.loc[valid_inscov, inscov_col] == INSCOV_PRIVATE,
                                  w[valid_inscov])
    n_persons  = len(df)
    n_valid_inscov = int(valid_inscov.sum())
    n_weighted = float(w[w > 0].sum()) if w is not None else np.nan

    print(f"    n={n_persons:,}, n_valid_inscov={n_valid_inscov:,}, "
          f"mean_totexp=${mean_totexp:,.0f}, mean_totslf=${mean_totslf:,.0f}, "
          f"pct_uninsured={pct_uninsured:.1f}%, pct_private={pct_private:.1f}%")

    return {
        "year": year,
        "mean_totexp_nominal": mean_totexp,
        "mean_totslf_nominal": mean_totslf,
        "pct_uninsured": pct_uninsured,
        "pct_private_insurance": pct_private,
        "n_persons": n_persons,
        "n_valid_inscov": n_valid_inscov,
        "n_weighted_approx_millions": round(n_weighted / 1e6, 2) if not np.isnan(n_weighted) else np.nan,
        "source": source,
        "totexp_var": totexp_col,
        "totslf_var": totslf_col,
        "inscov_var": inscov_col,
        "perwt_var": perwt_col,
    }


# ---------------------------------------------------------------------------
# Fallback: published AHRQ figures for years we cannot parse
# ---------------------------------------------------------------------------

PUBLISHED_ESTIMATES = {
    # source: AHRQ Statistical Briefs and published MEPS summary tables
    # Expenditures are nominal (not inflation-adjusted)
    1996: dict(mean_totexp_nominal=2820.0, mean_totslf_nominal=680.0,
               pct_uninsured=15.3, pct_private_insurance=67.4,
               note="published_summary: AHRQ Statistical Brief #38 / MEPS Summary Tables"),
}


def _fallback_published(year: int) -> dict:
    if year in PUBLISHED_ESTIMATES:
        est = PUBLISHED_ESTIMATES[year]
        print(f"    Using published figures for {year}: {est}")
        return {
            "year": year,
            "mean_totexp_nominal": est["mean_totexp_nominal"],
            "mean_totslf_nominal": est["mean_totslf_nominal"],
            "pct_uninsured": est["pct_uninsured"],
            "pct_private_insurance": est["pct_private_insurance"],
            "n_persons": np.nan,
            "n_valid_inscov": np.nan,
            "n_weighted_approx_millions": np.nan,
            "source": "published_summary",
            "totexp_var": "published",
            "totslf_var": "published",
            "inscov_var": "published",
            "perwt_var": "published",
        }
    return None


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    results = []

    for year in sorted(YEAR_FILES.keys()):
        file_name, fmt = YEAR_FILES[year]
        print(f"\n{'='*60}")
        print(f"Processing year {year} ({file_name}, {fmt})")
        print(f"{'='*60}")

        try:
            if fmt == "xlsx":
                row = process_xlsx_year(year, file_name)
            else:
                row = process_dat_year(year, file_name)

            if row is not None:
                results.append(row)
        except Exception as e:
            print(f"  ERROR processing {year}: {e}")
            fallback = _fallback_published(year)
            if fallback:
                results.append(fallback)
                print(f"  Using published fallback for {year}")

    # --- Build raw extract DataFrame ---
    df_raw = pd.DataFrame(results)
    df_raw = df_raw.sort_values("year").reset_index(drop=True)

    # Warn if any years fell back to published summaries
    fallback_years = df_raw.loc[df_raw["source"] == "published_summary", "year"].tolist()
    if fallback_years:
        print(f"\n  WARNING: {len(fallback_years)} year(s) used published fallback: {fallback_years}")
        print("  These rows do not come from microdata and must not be treated as microdata.")

    # Save raw extract
    RAW_OUT.parent.mkdir(parents=True, exist_ok=True)
    df_raw.to_csv(RAW_OUT, index=False)
    print(f"\nRaw extract saved: {RAW_OUT}")

    # --- Inflation adjustment (CPI-U to 2023 dollars) ---
    df_proc = df_raw.copy()
    df_proc["cpi_u"] = df_proc["year"].map(CPI_U)
    cpi_base = CPI_U[CPI_BASE_YEAR]
    df_proc["inflation_factor"] = cpi_base / df_proc["cpi_u"]

    df_proc["mean_totexp_2023usd"] = df_proc["mean_totexp_nominal"] * df_proc["inflation_factor"]
    df_proc["mean_totslf_2023usd"] = df_proc["mean_totslf_nominal"] * df_proc["inflation_factor"]

    for col in ["mean_totexp_nominal", "mean_totslf_nominal",
                "mean_totexp_2023usd", "mean_totslf_2023usd"]:
        df_proc[col] = df_proc[col].round(0)

    for col in ["pct_uninsured", "pct_private_insurance"]:
        df_proc[col] = df_proc[col].round(1)

    df_proc["inflation_factor"] = df_proc["inflation_factor"].round(4)

    cols_order = [
        "year", "cpi_u", "inflation_factor",
        "mean_totexp_nominal", "mean_totslf_nominal",
        "mean_totexp_2023usd", "mean_totslf_2023usd",
        "pct_uninsured", "pct_private_insurance",
        "n_persons", "n_valid_inscov", "n_weighted_approx_millions",
        "source", "totexp_var", "totslf_var", "inscov_var", "perwt_var",
    ]
    df_proc = df_proc[cols_order]

    PROC_OUT.parent.mkdir(parents=True, exist_ok=True)
    df_proc.to_csv(PROC_OUT, index=False)
    print(f"Processed dataset saved: {PROC_OUT}")

    # --- Summary ---
    print("\n" + "="*70)
    print("KEY FINDINGS: 1996 vs 2023 weighted estimates")
    print("="*70)
    yr1996 = df_proc[df_proc["year"] == 1996].iloc[0] if 1996 in df_proc["year"].values else None
    yr2023 = df_proc[df_proc["year"] == 2023].iloc[0] if 2023 in df_proc["year"].values else None

    for yr_label, row in [("1996", yr1996), ("2023", yr2023)]:
        if row is not None:
            print(f"\n{yr_label}:")
            print(f"  Mean total expenditure (nominal):  ${row['mean_totexp_nominal']:,.0f}")
            print(f"  Mean total expenditure (2023 USD): ${row['mean_totexp_2023usd']:,.0f}")
            print(f"  Mean OOP expenditure (nominal):    ${row['mean_totslf_nominal']:,.0f}")
            print(f"  Mean OOP expenditure (2023 USD):   ${row['mean_totslf_2023usd']:,.0f}")
            print(f"  % Uninsured:                       {row['pct_uninsured']:.1f}%")
            print(f"  % Private insurance:               {row['pct_private_insurance']:.1f}%")
            print(f"  Source:                            {row['source']}")

    print(f"\n{'='*70}")
    print(f"Dataset shape: {df_proc.shape}")
    print(f"Years covered: {sorted(df_proc['year'].tolist())}")
    print("="*70)

    return df_proc


if __name__ == "__main__":
    main()
