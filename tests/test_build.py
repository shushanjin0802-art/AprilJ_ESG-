import json
from pathlib import Path
import pytest
from openpyxl import load_workbook
from src.build import build, ratio, validate, statements, pair, CELLS

public = json.loads(Path("docs/research.json").read_text())
raw = pytest.mark.skipif(not Path("data/raw/rwe-Tables.xlsx").exists(), reason="source snapshot absent")


@pytest.mark.parametrize("a,b,result", [(3,4,.75),(None,2,None),(1,None,None),(1,0,None),(1,-1,None),(0,1,0)])
def test_ratio(a,b,result):
    assert ratio(a,b) == result


def test_public():
    rows = public["peers"]
    assert len(set((r["company"],r["year"]) for r in rows)) == len(rows) == 4
    assert all(r["combined"] >= r["direct"] > 0 for r in rows)
    assert all(r["delta"] is None for r in rows if r["year"]==2024)
    assert public["gaps"] == [.01,0]
    assert len({r["source_id"] for r in public["sources"]}) == 4
    assert all(r["source_url"].startswith("https://") and len(r["checksum"])==64 for r in public["sources"])
    for i,c in enumerate(json.loads(Path("docs/cases.json").read_text()),1):
        assert Path(f"projects/0{i}_{c['id']}/LEARNING_GUIDE.md").is_file()


def test_extraction():
    assert pair(["Total 1,000 800"],"Total") == [800,1000]
    for lines in [[], ["Total — 5"], ["Total 5 4"]*2]:
        with pytest.raises(ValueError):
            pair(lines,"Total")


@raw
def test_rebuild():
    assert build() == public
    values = json.loads(Path("output/observations.json").read_text())
    a,b = values["rwe"]
    assert sum(public["bridge"].values()) == b["adj_ebitda"]-a["adj_ebitda"]
    assert public["growth"]["cfo"] == pytest.approx((b["cfo"]-a["cfo"])*100/a["cfo"])
    margin = public["metrics"]["Operating cash / sales · %"]
    assert margin[1]-margin[0] == pytest.approx(.77475,abs=.001)
    for r in values["peers"]:
        assert r["combined"] == pytest.approx((r["scope1"]+r["market"])*1e6/r["revenue"])
    sheet = load_workbook("output/RWE.xlsx").active
    assert sum(c.data_type=="f" for row in sheet for c in row) == 16
    for i, record in enumerate([a,b],2):
        for row in range(2,2+sum(len(v) for _,v in CELLS.values())):
            assert sheet.cell(row,i).value == record[sheet.cell(row,1).value]


@raw
@pytest.mark.parametrize("key",["income","equity","investing","adj_ebit","debt_signed","flexible","materials"])
def test_breaks(key):
    x=statements("data/raw/rwe-Tables.xlsx")[0]
    x[key]+=1
    with pytest.raises(ValueError):
        validate(x)
