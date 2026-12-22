Curated by Paata Ivanisvili

# STATUS: `paper/ball-chords-brightness`

**Title:** Convex bodies with constant projections and constant sections or chords through a point
**Pages:** 15
**Target:** `targets/ball-chords-brightness/` (problem N110, side results; Question 13 of the survey of Ryabogin, Yaskin and Zvavitch)
**Status: draft 1, before the paper audits** (22 December 2026, 08:27 PT)

**md5**
- `main.tex`: c1174dfedaac8f312f9aaa8522ca4f62
- `main.pdf`: 42d6f1c718e9039e4d7e5b01390bbb06
- sources: `constructor_A.md` 5474f02ba8b419a8f3e02fb14b0c1e31; `constructor_A2.md` ebd00511b03651d5325271b089ac713a; `audit_hostile_A.md` dac294223c23d23f0d2942563a0d56ee; `audit_hostile_A2.md` 05b71d3a5ecf536cac85baf94a8238cd; `blind_reconstruction_A.md` 8fdb196e439df8b8b5c491aed50ef4f2

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## State of the results at the time of this draft

| Paper | Source | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1.1 (chords, R^3) | A, Theorem 1; proof as in A2, Section 6 | VALID (both proofs) | VALID (Claim 1) |
| Theorem 1.2 for d = 3 | A, Theorem 2; proof as in A2, Sections 2 to 5 | VALID (both proofs) | VALID (Claim 2) |
| Theorem 1.2 for d = 4, 5, 6, and case (b) | A2, Theorem 2' | VALID | not available yet (`blind_statements_A2.md`, Claims 5 and 6) |
| Theorem 1.4 (sections of dimension k near a ball) | A, Theorem 4, local part | VALID | VALID (Claim 4, local part) |
| Theorem 1.5 (infinitesimal version) | A, Proposition 3 | VALID | VALID (Claim 3) |

If the blind reconstruction of A2 fails, Theorem 1.2 has to be reduced to d = 3 and case (b); Sections 2 to 5 stay correct for n = 2.

## Deviations from the reports

1. The proofs of Theorems 1.1 and 1.2 are those of `constructor_A2.md` (no interval arithmetic). The older proof in `constructor_A.md`, Sections 5 to 7.2, is not used.
2. Lemma 6.2 is (5.4) of `constructor_A.md` for p = 1 with a shorter derivation (variable y = 1 - t^(-1/2) instead of w).
3. Lemma 3.1 treats level sets for all n at once; for n = 2 it contains Lemma 4 of `constructor_A.md`.
4. **Not in the reports, with complete proofs in the text, to be checked by the paper audits:** Remark 7.1 (Theorem 1.4 also for k = (d-1)/2, d odd) and the remark at the end of Section 8 (even functions; also noted in the blind reconstruction).
5. Section 9 contains one numerical statement, called numerical: for d >= 7 the two bounds do not contradict each other without the extra hypothesis, for d = 7 by a small margin (confirmed in `audit_hostile_A2.md`, Section 3, item 6).
6. Credits: the second half of Corollary 1.3 is attributed to Makai and Martini (fix F1 of the audit). Petty and Crotty 1970, Theorem 4 (constant width and an equichordal point) was added after reading the paper.

## What a referee should check first

1. Lemma 5.1 (reduction to vanishing gradient): the tangent plane, the cancellation of the constant terms in Z, the identity for M, and the use of (4.2).
2. Lemma 2.1 (c), (d) and the choice of the point in Lemma 4.1 (statements that hold almost everywhere).
3. Lemma 5.2, Case 1 (equality at k = 1/3) and the numbers in Case 2; the table after (5.7) for n = 5.
4. Section 6.3: facts (i) to (iv) and the table. `code/table_chords.py` prints the table, `code/constants.py` all other constants.
5. Remark 7.1.
6. The quotations from the survey were compared with the authors' file (home page of V. Yaskin). Not checked: the text of Gardner's book and of Bonnesen and Fenchel, p. 51 (cited as in the survey of Alfonseca, Nazarov, Ryabogin and Yaskin); pages of Nakajima 1926 and Talenti 1976 are from secondary sources.
