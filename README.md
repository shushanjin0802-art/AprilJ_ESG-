# April Jin — Sustainable Finance & ESG Research Lab

**Finance & Sustainability Analyst | Financial Due Diligence | ESG Analytics | Climate Risk**

How does a change in energy markets show up in earnings, carbon intensity and investment decisions? This independent learning portfolio connects issuer filings to reproducible financial checks and interactive scenarios.

April Jin (Shushan Jin) holds a BSc in Accounting & Finance from Bayes Business School, an MSc in Management and the CFA Institute Sustainable Investing Certificate. She is developing Excel modelling through the RWE case and building skills in Python, SQL, Power Query and Power BI.

## Research index

All six studies are **in development**. The first release is a working framework. No study has received final personal sign-off.

| Study | Available now | Next evidence or review |
|---|---|---|
| [01 · RWE financial due diligence](projects/01_rwe) | FY2024–25 statement checks, segment bridge and local Excel model | Reconcile April’s own model, normalization, capital returns and scenarios |
| [02 · European energy](projects/02_carbon) | RWE and Enel carbon intensity with financial denominators | Expand years, social and governance coverage and check business mix |
| [03 · Climate risk](projects/03_risk) | EEA trend and nine hypothetical controls | Installation records and allowance history |
| [04 · Investment](projects/04_portfolio) | Two-company WACI and concentration | Confirm EVIC and attribution standard |
| [05 · Reporting](projects/05_reporting) | One ESRS E1-6 evidence comparison | Confirm applicability, materiality, digital tags and legal versions |
| [06 · Data](projects/06_data) | Hash checks, extraction, SQL join, website export | Generalise beyond fixed layouts |

**Start with** [the RWE notebook](notebooks/rwe.ipynb), [open-source shortlist](OPEN_SOURCE.md), [learning path](learning) and [roadmap](ROADMAP.md).

## Run locally

Serve the checked-in site with `python -m http.server 8000 --bind 127.0.0.1 -d docs` and open http://127.0.0.1:8000/. The static website reads two local JSON files. No API key is needed.

For a rebuild, use Python 3.12, Poppler's pdftotext and Node.js. From the repository root on Linux or macOS run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/fetch.py
python src/build.py
python scripts/notebook.py
python -m pytest -q
node tests/models.js
```

[Source registry](data/sources.csv) entries identify RWE, Enel and EEA originals. A changed download is blocked. See [provenance and recovery](DATA_PROVENANCE.md). The rebuild creates local output/RWE.xlsx, observations.json and an executed notebook. Open the workbook in a spreadsheet application to calculate formulas. Raw inputs and these private outputs stay outside Git. Public CI runs snapshot and scenario tests only. Full reconciliation tests require the local sources. Optional browser tests use Playwright 1.62.0 with system Chromium on Linux via `python tests/browser.py`.

## Ownership and limitations

April supplied the professional context and study direction. Codex assisted with source discovery, original implementation, test execution and provisional interpretations. The displayed calculations come from code. April’s private files have not been integrated or verified. The technical stack illustrates study methods, without claiming independent mastery, employment or client work.

Preserve missing data and distinguish issuer disclosures from calculations and scenarios. See [third-party notices](THIRD_PARTY_NOTICES.md) and [rights](LICENSE). No investment advice, audit opinion or legal determination.

## Publication

After review, update the study links in docs/app.js from the development branch to main before retiring the branch. Merge through a reviewed PR. A repository administrator can then select **Settings → Pages → Deploy from a branch → main → /docs → Save**. Check the Pages build and load all routes under the project path before adding a live link.

Original repository heading preserved below.

# AprilJ_ESG
