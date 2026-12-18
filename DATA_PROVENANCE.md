# Source and calculation notes

Snapshot retrieved 18 December 2026 UTC. [Registry](data/sources.csv) records the source bytes and rights assumptions. Blank publication dates are unconfirmed. No original documents are distributed here. Financial and carbon values are issuer-reported, including any underlying estimates. All percentages, bridges, gaps and intensities displayed by the lab are derived except the EEA trend. No external estimate is blended into issuer data.

## Inspect or refresh

Download each source to data/raw under its registered filename using scripts/fetch.py or obtain the matching edition directly. Compare SHA-256. A changed EEA web page can block an exact rebuild even if only its navigation changed. Preserve the previous file privately. Compare the updated text and reporting boundaries, review rights, update the digest and retrieval date on a branch, rerun and inspect the JSON diff. Never auto-accept changed bytes. The bundled snapshot remains usable offline with a local server.

The cell map in [build.py](src/build.py) records sheet names and rows. CD means C for FY2025, D for FY2024. BC works similarly. Tables are in €m. Missing, ambiguous or nonnumeric required inputs stop the build. Optional ratios return null for missing or nonpositive denominators. A dash is never automatically zero. Look up full precision values in local output/observations.json and the source coordinates in output/RWE.xlsx.

## RWE diligence memo

- Revenue excludes electricity and gas tax. Total group income includes non-controlling interests. Net margin and operating cash margin divide these respective group measures by group sales. Changes use current / previous − 1. Subtract percentages for percentage points.
- Cash flow statement uses signed movements. CFO plus the signed intangible and PPE spend is a cash proxy. RWE’s own FCF is recorded separately. Trade working capital omits non-trade items, so it cannot substitute for the cash flow statement movement. Current ratio divides all current assets by current liabilities.
- The five core segment changes sum to the change in adjusted EBITDA. Separately, adjusted EBIT plus the issuer's EBIT adjustments reconciles to income before financial result and tax on PDF p.166. Derivative valuations and Phaseout Technologies warrant investigation. No independent one-off classification and no manufactured reported EBITDA. Depreciation and impairment share a line.
- Signed debt follows net-debt rows 10, 15 and 17–20, including hybrid treatment embedded in financial debt, pension balances, nuclear and dismantling provisions. Mining provisions are outside this measure. Do not separately add leases without checking note 23 and existing debt. Reverse the negative total only for the leverage ratio. The denominator is core adjusted EBITDA, making this a screening ratio with differing scopes.
- Group operating cash weakened while its ratio to sales rose. Use a normalized working capital schedule and maintenance spend evidence before translating that observation into a valuation.

## Emissions and evidence

RWE PDF 114 and Enel PDF 147 supply gross Scope 1, market and location Scope 2 separately, and Scope 3. Enel group revenue comes from PDF 34. RWE PDF 115 provides a second Scope 1 total. The FY2024 segment total exceeds the headline by 0.01 MtCO₂e. Preserve the exception. Enel’s 2024 comparative was recalculated for selected rows. RWE flags estimation changes for Scope 2. Compare like periods only. Both report calendar years and EUR. No FX translation. Scope 1 or Scope 1 plus market-based Scope 2 in Mt × 1,000,000 / €m sales gives tCO₂e per €m. The SQL lag is valid for this consecutive pair only.

## Simulations

[Browser formulas](docs/models.js) use hypothetical one-year €m base sales of 1,000 and cash costs of 700. They isolate incremental price exposure and ignore timing. Covered Mt after abatement less free million allowances, floored at zero, times unhedged share times shock €/t gives €m cost. Sales change includes recovery. EBITDA and EBIT change by sales change less cost growth in money and the shock cost. Cash proxy deducts extra capex. EEA’s opening paragraph is historical context only. No global Scope 1 is mapped into EU ETS. WACI uses complementary hypothetical weights, Scope 1 and market-based Scope 2. HHI sums squared weights. No EVIC-based output.

## Review log

Machine checks cover the signed identities, source fingerprint and PDF pre-finance subtotal. Assistant spot checks inspected the RWE key figures, PDF comparative tables and Enel revenue and emissions rows. Human financial review, Excel recalculation, licence clearance for any original extracts and legal applicability checks remain open.
