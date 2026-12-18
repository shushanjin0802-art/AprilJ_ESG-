# Study guide · ESG & Carbon Analytics

**Start here** — GHG accounting · SQL joins · Comparability assessment. Falling revenue can increase a carbon ratio even when a company emits less. This matters when comparing transition performance across different business mixes.

## Work the calculation on paper

Direct intensity = Scope 1 Mt × 1,000,000 / €m sales. Add market-based Scope 2 once for the combined intensity. Never add both Scope 2 alternatives.

## Follow the implementation

After [setup](../../README.md), run `python src/build.py` from the root and open the [module](README.md). page isolates a PDF page. pair locates a unique line, reverses year order and rejects missing values. peers loads SQLite and joins on company plus fiscal year. Change the scope selector.

## Try these exercises

1. Locate Enel’s recalculation note
2. Trace both Scope 2 methods
3. Recalculate one intensity in Excel
4. Hold revenue constant to isolate the numerator
5. Design a generator versus grid peer filter

## Interview practice

Can direct emissions fall while carbon intensity rises? Which assumption or source boundary could change your answer?

Explain in your own words after reproducing the result. A starting point in English is “Both issuers reported lower direct emissions in FY2025. RWE’s direct emissions per euro rose as its revenue contracted. Enel’s fell.” Then give one specific caveat. Two years only. Enel recalculated selected 2024 emissions and includes operational control beyond consolidation. RWE uses sales excluding energy taxes. Enel uses group revenue. This is a screening comparison, not a sector ranking. See the RWE discrepancy in Reporting.
