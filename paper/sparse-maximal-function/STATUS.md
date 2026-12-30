Curated by Paata Ivanisvili

# STATUS: paper/sparse-maximal-function

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.1, 30 December 2026, 04:12 PT).

"An L^1 estimate of the bilinear maximal function by a bilinear singular integral on the line". 28 pages, 20 references. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14): the case n = 1 of the third point of the list "What remains open" on the sheet. Record: `targets/sparse-maximal-function/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 00299f44428239606a569623c82d3804 |
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 2 minor, 2 cosmetic), md5 946d1a0751f8b38ca1ceae651d2440fb |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 4 minor), md5 c3d746a00eda67813ef2fc79c47bacc1 |
| audited version | 1.0, md5 c4416490c5317d54d8d26a8e4ad4b3fc |
| source of the proofs | `targets/sparse-maximal-function/constructor_M.md`, md5 9a835f21b2fe4922e8bd0cbf22165cea |
| hostile audit | `audit_hostile_M.md`, md5 f88b545c6d76f8684086dc4ef076b742: all claims VALID |
| blind reconstruction | `blind_reconstruction_M.md`, md5 2d07c0a33475ebd83e3500f25a397d20: Theorem 1 and Corollary 2 PROVED at level 2, the exact inequality of Section 2 PROVED at level 1 |

**Checks.** Both paper auditors derived every statement and every proof again. This includes the proofs that the hostile auditor had not seen: (S1), Step 2; Lemma 4, "For j > n_0"; the use of sup_{y>0} f_y g_y; Remark 4. Both checked the identity (2.6) numerically (`code_audit1/`, `code_audit2/`). The stopping time part (Sections 4 to 8) was checked by reading only.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, one overfull box of 2.3 pt. The numbers of all statements and equations are those of version 1.0.

## Fixes (merged by the first paper auditor)

"1-3" is issue 3 of audit 1; "o" marks an optional item.

| Fix | Place |
|---|---|
| 1-1 = 2-2: infinite loss for two weights only for n >= 2 (text of audit 1) | Section 1.3 |
| 1-2 = 2-7, 2-o1: the inequality is false for real functions, too (example of audit 1; "already if only f changes its sign" from audit 2) | Remark 1 |
| 1-3: "random grid" in place of "random dyadic grid" | abstract, keywords |
| 1-4: kappa_Q in the list of letters | Section 1.6 |
| 2-1: Corollary 2.3 of Grafakos and Torres (Indiana), before "Corollary 1"; the journal was opened again for the merge | Section 1.5, (Q2) |
| 2-3: "bounded and carries no weight" | Section 1.2, after Corollary 2 |
| 2-4: why n >= m, so that I was tested in the present period | Section 7.4, (beta) |
| 1-o2 = 2-o2: finitely many triangles in Green's formula | (S1), Step 2 |
| 2-o3: c_1 <= 2^{-4} | Section 1.7, item (3) |
| 2-o4: lower bound for the left side, in place of "monotone convergence" (constants cL in place of L/4, L/2, since L is known up to a factor only) | Section 8.3 |
| 1-o3: pointer to Remark 4 | Section 8.3, end |

**Not applied** (optional items only): 1-o1, the remark that R^(1) alone is not enough (its proof is in the report [ML], not in an audit; the sheet has the sentence); 2-o5, the number "Proposition 6" of Grafakos and Torres (Adv. Math.) could be compared with the authors' preprint only, not with the journal; 2-o6, a theorem number for Kakaroumpas and Nieraeth, because it is the number of the arXiv version.

## Sources

Opened during the paper audits: Lerner and Nazarov (both auditors); Stein 1969 (auditor 1); Grafakos and Torres, Indiana (auditor 2, merger); Coifman and Meyer 1978, Conde-Alonso and Rey, Kakaroumpas and Nieraeth, Li and Sun, Li and Wick, Dalenc and Petermichl (auditor 2). For the other quoted theorems see the table in `AUDIT.md`. Nobody has opened: Coifman, Meyer and Stein, Theorem 1; the books of Conway, Doob and Garnett; Zygmund 1929.

## Older records

Version 1.0, 30 December 2026, 03:21 PT (md5 c4416490c5317d54d8d26a8e4ad4b3fc): draft for the paper audits. Version 0.9 (md5 86f66bfc7690b045697dfa6e1aac5d0d): written before the blind reconstruction, not published. Proofs taken over from the blind reconstruction in version 1.0: (S1), Step 2, and Lemma 4, "For j > n_0".
