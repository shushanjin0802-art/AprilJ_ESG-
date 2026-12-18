# Study guide · Climate Risk Lab

**Start here** — Scenario design · Operating leverage · Sensitivity analysis. An installation may have free allowances and contracted protection. Group emissions cannot establish its net compliance exposure.

## Work the calculation on paper

Covered shortage = max(0, volume × (1 − abatement) − free). Cost = shortage × shock × unhedged share. Sales change = base growth + recovered cost. EBITDA change = sales change − operating cost increase − cost. Subtract extra capex for the cash proxy.

## Follow the implementation

After [setup](../../README.md), run `python src/build.py` from the root and open the [module](README.md). build reads only EEA context. In docs/models.js stress converts percentages to fractions. Move one slider at a time and record the annual change. Avoid charging hedged tonnes twice.

## Try these exercises

1. Set the shock to zero
2. Cover volume with allowances
3. Test full pass-through
4. Double extra capex
5. Explain why EBIT and EBITDA changes match

## Interview practice

How much of a carbon price shock reaches operating earnings? Which assumption or source boundary could change your answer?

Explain in your own words after reproducing the result. A starting point in English is “The EEA reports a decline in stationary emissions over the period. Its regional series provides context only. All controls below describe a hypothetical business.” Then give one specific caveat. No actual hedge books, EUA history or issuer exposure. Ignore taxes, working capital, allowance sales and timing. This is an incremental sensitivity, not a forecast or an NGFS pathway.
