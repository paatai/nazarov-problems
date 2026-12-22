Curated by Paata Ivanisvili

# Hostile audit A3: N210, part 3 (saturated case in the plane, every p above the critical value)

22 December 2026. First version 11:45 PT (tests still running). Audited: `constructor_A_part3.md`, md5 d37a75f825cb8996bda0bbcc7fd25eaa. Read for it: `blind_statements_A3.md` (named in the task), parts 1 and 2, `AUDIT.md`, the sheet N210. No other blind file was opened.

## Verdicts (first version)

| Claim | Verdict |
|---|---|
| E: (Sat) for site percolation on Z^2, every p in (p_c,1) | VALID (no gap found; F1-F4 are small corrections of the text) |
| E': the conjecture in the plane for every finite law with P(max) != p_c^site(Z^2) | VALID (part 1, E, and the reduction, which I derived again) |
| H: Lemma 3.1 (linking), Lemma 3.2 (access) | VALID WITH FIXES (F2, F3) |
| Lemma 2.1, Lemma 4.1, Lemmas 5.1, 5.2, 6.1, Section 7 | VALID (F1 in Lemma 2.1) |

The result is for all n >= n_0 with delta > 0 and n_0 depending only on the law of w_0, exactly as in the problem.

## Fixes found so far

- **F1 (Lemma 2.1, Step 4, (2.3)).** For a chord of Ext J the sites that change sides are those of R and of A, not those of gamma. Replace |R| + 7w^2 by (r+1)^2 in both cases (all these sites lie in the closure of R); the rest does not change.
- **F2 ((3.1) in Lemma 3.1).** T(gamma_v) must count only the sites in E (y_v can be an open site of J). "y_v is not a port" is false for outer pairs: y_v can be a port of an inner pair of the same group. True and sufficient: y_v is not an end of a top pair.
- **F3 (Lemma 3.2).** The boundary curve of V can pass through a site more than once, also through x. Take for zeta a simple closed curve around Omega that is contained in this boundary. Then x is counted once, and the proof is correct.
- **F4 ((E2)).** Kesten's Proposition 5.8 is about edges. The version for sites on the lattice with diagonals follows from exponential decay and the van den Berg-Kesten inequality, as in Lemma 3.5 of part 1.
