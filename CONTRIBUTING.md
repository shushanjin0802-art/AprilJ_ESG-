# Private intake and public review

1. Keep the submitted originals outside the checkout. Record version, date, hash and author privately. Identify the latest genuine model and compare revisions before interpreting differences.
2. Run `python scripts/inspect_workbook.py /path/to/copy.xlsx` on a trusted local copy. The inventory reads formulas and caches without saving. It does not evaluate formulas or certify safety. Check hidden sheets, notes, names, linked workbooks, stale caches and hardcoded overrides separately.
3. Map each statement to the official edition, sign, currency, period and boundary. Recalculate on a disposable copy with links disabled. Explain every discrepancy. Separate April’s original commentary, subsequent human edits and AI drafts.
4. Review the Coca-Cola assignment for authorship and publication rights before any excerpt. Keep new ESG work separate. CVs are background only. Remove contact details, metadata, applications and confidential content. Never commit originals.
5. Inspect the staged diff and generated files, run the README checks, then request review through a dedicated branch and PR.
