"""Build from a reviewed snapshot only. Run from repository root."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

YEARS = [2024, 2025]
# Positive expenses in the income statement are subtracted in the reconciliation.
CELLS = {
    "income-statement": ("CD", dict(revenue=9, other=10, materials=11, staff=12,
        depreciation_impairment=13, expenses=14, associates=15, investments=16,
        pre_finance=17, financial_income=18, finance_cost=19, pretax=20, tax=21, income=22)),
    "balance-sheet": ("CD", dict(noncurrent=15, inventory=17, receivables=19,
        cash=23, current=25, assets=26, equity=32, long_liabilities=39, payables=43, short_liabilities=47)),
    "cash-flow-statement": ("CD", dict(wc_flow=13, cfo=14, fixed_spend=16,
        investing=23, financing=30, fx=32, opening=34, closing=35)),
    "key-figures": ("CD", dict(adj_ebitda=9, adj_ebit=10, capex=15, fcf=19, debt_signed=25)),
    "non-operating-result": ("BC", dict(ebit_adjustments=7, derivative=10, phaseout=11, residual=12)),
    "net-debt": ("BC", dict(financial_assets=10, financial_debt=15, pensions=17,
        plan_surplus=18, nuclear=19, dismantling=20)),
    "adjusted-ebitda": ("BC", dict(offshore=7, onshore=8, flexible=9, trading=10, consolidation=11))
}


def check(condition, name):
    if not condition:
        raise ValueError(name)


def ratio(a, b):
    return None if a is None or b is None or b <= 0 else a / b


def validate(x):
    def total(keys):
        return sum(x[k] for k in keys.split())

    check(total("revenue other associates investments") -
          total("materials staff depreciation_impairment expenses") == x["pre_finance"], "profit")
    check(x["pre_finance"] + x["financial_income"] - x["finance_cost"] == x["pretax"], "PBT")
    check(x["pretax"] + x["tax"] == x["income"], "tax")
    check(total("noncurrent current") == x["assets"] ==
          total("equity long_liabilities short_liabilities"), "balance")
    check(total("opening cfo investing financing fx") == x["closing"] == x["cash"], "cash")
    check(total("adj_ebit ebit_adjustments") == x["pre_finance"], "EBIT bridge")
    check(total("offshore onshore flexible trading consolidation") == x["adj_ebitda"], "segments")
    check(total("financial_assets financial_debt pensions plan_surplus nuclear dismantling")
          == x["debt_signed"], "debt bridge")
    check(x["revenue"] > 0 and x["fixed_spend"] <= 0, "signs")


def statements(path):
    book = load_workbook(path, data_only=True)
    records = []
    for year in YEARS:
        x = {}
        for sheet, (cols, fields) in CELLS.items():
            col = cols[2025-year]
            check(str(year) in str(book[sheet][col+"6"].value), sheet)
            for name, row in fields.items():
                value = book[sheet][f"{col}{row}"].value
                check(type(value) in (float, int), name)
                x[name] = value
        validate(x)
        records.append(x)
    return records


def page(path, n):
    raw = subprocess.check_output(["pdftotext", "-layout", "-f", str(n), "-l", str(n), str(path), "-"])
    return [" ".join(line.split()) for line in raw.decode().splitlines()]


def pair(lines, anchor, offset=0):
    hits = [line[len(anchor):] for line in lines if line.startswith(anchor)]
    check(len(hits) == 1, anchor)
    tokens = hits[0].split()[offset:offset+2]
    check(len(tokens) == 2, anchor)
    values = [float(t.replace(",", "")) for t in reversed(tokens)]
    check(all(0 <= v < float("inf") for v in values), anchor)
    return values


def peers(files, records):
    r = page(files["R"], 114)
    e = page(files["E"], 147)
    rwe = [pair(r, a, 1) for a in ["Gross Scope 1 GHG emissions",
           "Gross market-based Scope 2 GHG emissions", "Gross location-based Scope 2 GHG emissions",
           "Total gross indirect (Scope 3) GHG emissions"]]
    alternate = pair(page(files["R"], 115), "Total RWE Group Scope 1 emissions CO2e")
    enel = [pair(e, "Total gross "+a+" MtCO2eq") for a in ["Scope 1 GHG emissions(1)",
            "Scope 2 GHG emissions - market based", "Scope 2 GHG emissions - location based",
            "Scope 3 GHG emissions(1)"]]
    revenues = pair(page(files["E"], 34), "Revenue (millions of euro)")
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE carbon(company TEXT, year INTEGER, scope1 REAL, market REAL,
            location REAL, scope3 REAL, PRIMARY KEY(company,year));
        CREATE TABLE finance(company TEXT, year INTEGER, revenue REAL CHECK(revenue>0),
            PRIMARY KEY(company,year));""")
    for company, series, sales in [("RWE", rwe, [x["revenue"] for x in records]), ("Enel", enel, revenues)]:
        for i, year in enumerate(YEARS):
            db.execute("INSERT INTO carbon VALUES(?,?,?,?,?,?)", (company, year, *(a[i] for a in series)))
            db.execute("INSERT INTO finance VALUES(?,?,?)", (company, year, sales[i]))
    rows = [dict(row) for row in db.execute(Path("sql/intensity.sql").read_text())]
    db.close()
    check(len(rows) == 4, "incomplete join")
    return rows, [round(b-a, 3) for a, b in zip(rwe[0], alternate)]


def model(records, path):
    wb = Workbook()
    sheet = wb.active
    sheet.title = "RWE"
    sheet.append(["Issuer inputs • EUR m", *YEARS, "Source X • FY25 / FY24"])
    refs = {}
    for name, (cols, fields) in CELLS.items():
        for key, row in fields.items():
            sheet.append([key, *(x[key] for x in records), f"{name} {cols[0]}{row} / {cols[1]}{row}"])
            refs[key] = sheet.max_row
    for label, expr in {
        "Trade working capital": "{inventory}+{receivables}-{payables}",
        "Current ratio": 'IF({short_liabilities}>0,{current}/{short_liabilities},"N/A")',
        "Group net margin": 'IF({revenue}>0,{income}/{revenue},"N/A")',
        "Debt / adjusted EBITDA": 'IF({adj_ebitda}>0,-{debt_signed}/{adj_ebitda},"N/A")',
        "CFO after fixed spend": "{cfo}+{fixed_spend}",
        "EBIT bridge gap": "{adj_ebit}+{ebit_adjustments}-{pre_finance}",
        "Balance gap": "{assets}-{equity}-{long_liabilities}-{short_liabilities}",
        "Cash gap": "{opening}+{cfo}+{investing}+{financing}+{fx}-{closing}"
    }.items():
        sheet.append([label, *["="+expr.format(**{k:f"{col}{v}" for k,v in refs.items()}) for col in "BC"]])
    sheet.freeze_panes = "B2"
    for col, width in zip("ABCD", [34, 18, 18, 52]):
        sheet.column_dimensions[col].width = width
    for cell in sheet[1]:
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = PatternFill("solid", fgColor="114636")
    wb.save(path)


def build():
    sources = list(csv.DictReader(Path("data/sources.csv").read_text().splitlines()))
    files = {}
    for row in sources:
        path = Path("data/raw") / row["file_name"]
        check(hashlib.sha256(path.read_bytes()).hexdigest() == row["checksum"], str(path))
        files[row["source_id"]] = path
    records = statements(files["X"])
    check(pair(page(files["R"], 166), "Income before financial result and tax") ==
          [x["pre_finance"] for x in records], "PDF check")
    rows, gaps = peers(files, records)
    metrics = {}
    for label, num, den in [("Group net margin · %","income","revenue"),
                            ("Operating cash / sales · %","cfo","revenue"),
                            ("Current ratio · ×","current","short_liabilities"),
                            ("Net debt / adjusted EBITDA · ×","debt_signed","adj_ebitda")]:
        factor = -1 if num == "debt_signed" else 100 if "%" in label else 1
        metrics[label] = [ratio(factor*x[num], x[den]) for x in records]
    ets = re.search(r"Emissions from stationary installations fell by (\d+)% between 2005 and 2025",
                    files["A"].read_text())
    check(ets, "EEA evidence")
    out = Path("output")
    out.mkdir(exist_ok=True)
    model(records, out/"RWE.xlsx")
    (out/"observations.json").write_text(json.dumps(dict(rwe=records, peers=rows), indent=2))
    changes = {k:records[1][k]-records[0][k] for k in CELLS["adjusted-ebitda"][1]}
    return dict(years=YEARS, metrics=metrics, bridge=changes,
                peers=[{k:r[k] for k in ("year","company","direct","combined","delta")} for r in rows],
                gaps=gaps, ets_change=-int(ets[1]), sources=sources,
                growth={k:100*(ratio(records[1][k],records[0][k])-1) for k in ("revenue","adj_ebitda","cfo")})


if __name__ == "__main__":
    Path("docs/research.json").write_text(json.dumps(build(), indent=2, allow_nan=False)+"\n")
