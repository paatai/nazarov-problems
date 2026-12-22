Curated by Paata Ivanisvili

# Hostile audit A: averaged wave operators, second pass (N013)

Audited: `constructor_A.md`, md5 cf789aa6bf67470e4f9640b16f43627b (05:54 PT, 22 December 2026), and `supplement_B3.md`, md5 f7c6dbb23d817f5ea8924e38cbeea96d (06:10 PT). Read: the sheet, `blind_statements_A.md`, `SKETCH.md`, `MAIN_READY.txt`, the outputs in `code_A/`. No other `blind_*` file was opened. Report begun 05:57 PT; first version 06:30 PT. My code: `code_audit_A/`.

Notation as in the target: $D_N=W_N^--W_N^+$, (c) is the condition $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A: (a) ⟺ (b) ⟺ (c) ⟺ (d) | **VALID** |
| Corollary A′ (two operators) | **VALID** |
| Corollary A″ (i), (ii) (examples of both kinds) | **VALID** |
| Theorem B (past → I, future → 0, some rank $q\in\{3,4,5\}$ and every $r\ge q$) | **VALID** |
| Remark 6.2 (every rank $r\ge5$ in Theorem A) | **VALID** |
| Section 11.4 (rank two, model case) | **VALID**; known (Bessonov) |
| **Supplement: Theorem B₃ (every rank $r\ge3$, same measure)** | **VALID**, see Section 4 |

No proof needs a change. There are two small text corrections (Section 6). Both open items (a) and (b) of the sheet are settled: (a) negatively, with an exact criterion for finite rank; (b) positively, with the optimal rank.
