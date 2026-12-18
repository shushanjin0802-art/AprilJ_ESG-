# Study guide · Sustainable Investment Lab

**Start here** — Portfolio weights · Carbon intensity · Concentration. Portfolio carbon indicators can improve through reallocation without any change at the underlying plants.

## Work the calculation on paper

WACI = sum of weight × issuer intensity. HHI = sum of squared decimal weights. Financed emissions need a different attribution factor and compatible emissions boundary.

## Follow the implementation

After [setup](../../README.md), run `python src/build.py` from the root and open the [module](README.md). peers computes issuer intensities. portfolio in docs/models.js derives the second weight and checks coverage. Use the slider to vary RWE. Do not divide by ordinary EV.

## Try these exercises

1. Rebuild equal weights
2. Compare both endpoints
3. Calculate concentration at 70/30
4. List missing EVIC components
5. Explain why reweighting need not lower physical emissions

## Interview practice

What changes when the same two issuers receive different portfolio weights? Which assumption or source boundary could change your answer?

Explain in your own words after reproducing the result. A starting point in English is “At the selected fiscal year, increasing the RWE weight raises weighted average carbon intensity. Concentration is lowest at equal weights.” Then give one specific caveat. Hypothetical holdings for education only. Both companies operate in energy. Missing EVIC and holding amounts prevent financed-emissions attribution. No PCAF conformity claim or investment advice.
