Curated by Paata Ivanisvili

# Programs of paper audit 1 and of the merge

| file | content |
|---|---|
| `merged_fixes.py`, `section10.tex` | make version 1.2 of `main.tex` from version 1.1 (`python3 merged_fixes.py old.tex new.tex`) |
| `merged_fixes_sheet.py` | the changes on the sheet N129 |
| `constants.py` | the printed numbers |
| `lemmas.py`, `attack.py`, `logmeans.py` | Lemmas 3.2, 6.1, 6.2; Theorems 1.1, 1.2, 1.3; Proposition 1.4 |
| `simple_proof.py` | the shorter proof O2 of audit 1 (not used in the paper) |
| `green_polarization.py`, `exact_lp.py` | Section 10: Lemma 10.4, Theorem 10.1 |
| `remez_short.py`, `remez_long.py`, `truncated.py` | first experiments on (9.1) |

Outputs: `*_output.txt`. The note `exact_constants.tex` that audit 1 mentions is now Section 10 of the paper. All tests are floating point calculations, not proofs.
