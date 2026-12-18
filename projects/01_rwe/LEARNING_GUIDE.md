# Study guide · Financial Due Diligence

**Start here** — Excel modelling · Statement reconciliation · Python. A buyer needs to separate trading performance from changes in valuation and the cost of building new capacity.

## Work the calculation on paper

Group margin = group income / net sales. Trade working capital = inventories + trade receivables − trade payables. An increase can absorb cash. Separate the stock from reported working capital cash flow.

## Follow the implementation

After [setup](../../README.md), run `python src/build.py` from the root and open the [module](README.md). statements reads two columns in reverse year order. validate rebuilds signed totals. model writes the input map and formulas. Change the metric in the RWE chart.

## Try these exercises

1. Trace income-statement C17 to the PDF
2. Rebuild the debt bridge with signed rows
3. Decompose the EBITDA movement
4. Explain the CFO margin change in percentage points
5. Compare the fixed-spend cash proxy with issuer FCF

## Interview practice

Which businesses drove the fall in adjusted EBITDA, and did cash generation move in step? Which assumption or source boundary could change your answer?

Explain in your own words after reproducing the result. A starting point in English is “Flexible Generation was the largest drag on adjusted EBITDA. Onshore Wind/Solar offset part of it. Operating cash fell faster than core adjusted EBITDA, while operating cash per euro of group sales rose as sales fell even faster.” Then give one specific caveat. Adjusted results cover core business. The group subtotal before financial result and tax includes other effects. The bridge does not establish recurring EBITDA. April’s workbook and normalization judgments await review.
