# Data & Methodology

In development · 18 December 2026 · Research infrastructure · Lineage

## Can a reader trace a chart back to a specific filing and repeat the calculation?

A revised source or a silent unit change can affect every downstream decision.

## Approach

Check SHA-256 before reading. Extract known cells and page anchors, validate identities, join on company and year, then export derived values. Inspect an input below.

## Initial observation

The two-company join produced one observation per issuer and period. The source checks detect a changed snapshot. They cannot establish that management’s original estimates are accurate. Reconcile periods and units before adding a company. Rebuild and compare the output after any source revision.

## Limits

Fixed English layouts, EUR and calendar years only. Missing anchors block the build. Live web pages may change. Raw files stay outside version control.

[Sources](../../data/sources.csv) · Registry IDs R, X, E, A · [Method and definitions](../../DATA_PROVENANCE.md) · [Practice](LEARNING_GUIDE.md)

Run `python -m http.server 8000 -d docs` from the repository root and visit http://localhost:8000/#data. AI-assisted draft and automated results pending April’s review.
