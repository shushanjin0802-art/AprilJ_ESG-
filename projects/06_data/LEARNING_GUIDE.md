# Study guide · Data & Methodology

**Start here** — Python · SQLite · Data validation · Source control. A revised source or a silent unit change can affect every downstream decision.

## Work the calculation on paper

A company-year key should occur once per table. Change = current value − previous value. LAG needs a year continuity check before extending to irregular series.

## Follow the implementation

After [setup](../../README.md), run `python src/build.py` from the root and open the [module](README.md). build validates hashes. statements parses Excel. peers joins the tables. The JSON writer exposes selected calculations only. Use the source selector to check lineage. Never silently refresh a hash.

## Try these exercises

1. Verify a SHA-256 digest
2. Break a test anchor
3. Explain a missing lag
4. Attempt a duplicate insert in a scratch database
5. Compare notebook output to the website

## Interview practice

Can a reader trace a chart back to a specific filing and repeat the calculation? Which assumption or source boundary could change your answer?

Explain in your own words after reproducing the result. A starting point in English is “The two-company join produced one observation per issuer and period. The source checks detect a changed snapshot. They cannot establish that management’s original estimates are accurate.” Then give one specific caveat. Fixed English layouts, EUR and calendar years only. Missing anchors block the build. Live web pages may change. Raw files stay outside version control.
