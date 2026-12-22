Curated by Paata Ivanisvili

# Paper audit 1 — `paper/energy-chain/main_v2.tex` (N235), draft 1 of version 2

Tuesday 22 December 2026, started 06:16 PT. First version of this report: 06:45 PT. The report of the other auditor was not opened.
Audited file: `main_v2.tex`, md5 328c1e6c087fa19c20bbf808199a7f37 (894 lines, 16 pages), the same at the start and at the end.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 6. The proof of Theorem 1 is complete and correct as printed. So are the proofs of Corollary 2, Proposition 3 and Lemma 2.2. The paper claims nothing beyond its theorems; it says clearly, in five places, that the value 100 is not proved.

Fixes: `code_audit1_v2/fixes.diff` (`patch -p1` in `paper/energy-chain`; md5 4fcb6f369cc3ddeb4479a424c9090e4d). A patched copy compiled three times without warnings, undefined references or overfull boxes, 16 pages.
Optional addition, needs a second check: `code_audit1_v2/optional.diff` (to be applied after `fixes.diff`; 17 pages). See the last section.

