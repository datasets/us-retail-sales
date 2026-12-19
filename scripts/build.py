"""Build US monthly retail and food services sales by kind of business since 1992 from the Census Bureau's Monthly
Retail Trade Survey, https://www.census.gov/retail/mrts/www/mrtssales92-present.xlsx (one sheet per year, each with a
NOT ADJUSTED block and a seasonally ADJUSTED block). Millions of dollars, not adjusted for price changes.
'(S)' (suppressed) and '(NA)' become blanks; months marked '(p)' are preliminary.

Writes data/retail-sales.csv (long). Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import datetime
import io
import re
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.census.gov/retail/mrts/www/mrtssales92-present.xlsx"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
# The adjusted and unadjusted blocks spell a few names differently; use one spelling
SPELLING = {"Electronic shopping and mail order houses": "Electronic shopping and mail-order houses",
            "Beer, wine, and liquor stores": "Beer, wine and liquor stores",
            "Miscellaneous stores retailers": "Miscellaneous store retailers"}
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def month_col(label):
    m = re.fullmatch(r"([A-Z][a-z]{2})\.?\s+(\d{4})\s*(\(p\))?", str(label or "").strip())
    return (f"{m.group(2)}-{MONTHS[m.group(1)]:02d}", bool(m.group(3))) if m else None


def main():
    raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read()
    wb = openpyxl.load_workbook(io.BytesIO(raw), data_only=True)
    out, seen = [], set()
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hi = next(i for i, r in enumerate(rows) if r and any(month_col(c) for c in r))
        cols = {j: month_col(c) for j, c in enumerate(rows[hi]) if month_col(c)}
        assert cols, ws.title
        block = None
        for r in rows[hi + 1:]:
            name = re.sub(r"\s*\(\d+\)$", "", " ".join(str(r[1] or "").split()))  # drop footnote markers like "(1)"
            name = SPELLING.get(name, name)
            if name == "GAFO":
                name = "GAFO (general merchandise, apparel, furniture and other)"
            if name.startswith("NOT ADJUSTED"):
                block = "no"
                continue
            if name.startswith("ADJUSTED"):
                block = "yes"
                continue
            if not block or not name or str(r[0] or "").startswith(("(", "Note", "Source")):
                continue
            if not any(isinstance(r[j], (int, float)) or str(r[j]).strip() in ("(S)", "(NA)") for j in cols):
                continue
            code = " ".join(str(r[0] or "").split())
            for j, (month, prelim) in cols.items():
                v = r[j]
                val = f"{v:g}" if isinstance(v, (int, float)) else ""
                series = code or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
                key = (month, block, series)
                assert key not in seen, key
                seen.add(key)
                out.append([month, block, series, code, name, val, "yes" if prelim else "no"])
    out.sort(key=lambda x: (x[0], x[1], x[2]))
    months = sorted({x[0] for x in out})
    assert months[0] == "1992-01" and len(out) > 40000, (months[0], len(out))
    with open(ROOT / "data" / "retail-sales.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "seasonally_adjusted", "series", "naics_code", "kind_of_business", "sales_usd_m", "preliminary"])
        w.writerows(out)
    print(f"{len(out)} rows, {months[0]} to {months[-1]}")


if __name__ == "__main__":
    main()
