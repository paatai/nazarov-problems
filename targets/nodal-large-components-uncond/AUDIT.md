Curated by Paata Ivanisvili

# AUDIT — target `nodal-large-components-uncond` (problem N091; 29 December 2026, PT)

**Subject.** Question 6.2 of Nazarov and Sodin (ICM 2010): the mean number of nodal components of the random spherical harmonic f_n whose diameter is about n^{−α}, 0 < α < 1. Before this target lower bounds were known only under a hypothesis on closed curves, or for arcs instead of components.

## Verdict

π₄(r): probability that a saddle with the value 0 has four arms to the distance r (unit 1/n; Palm law).
1. **Theorem A: VERIFIED** (hostile audit and blind reconstruction passed). (a) π₄(r) ≥ cr^{−C₂} for the random plane wave, r ≥ 1. (b) The same for f_n, n ≥ n₀, 1 ≤ r ≤ n^{c₂}. (c) For even n and every r > 0, π₄(r) ≥ 2/((n−1)(n+2)) (this sharp form is from the blind reconstruction; the constructor has n^{−2} for r < πN/2).
2. **Theorem B and Corollary: VERIFIED** (hostile audit and blind reconstruction passed). The proof uses the upper bound π₄(r) ≤ Cr^{−a} (Theorem 1 of `targets/nodal-variance-power`, VERIFIED on 30 December 2026, 00:34 PT). Statement: for small β > 0 and large n the mean number of nodal components with diameter between n^{−1+β} and n^{−1+C_*β} is at least n^{2−C_*β}. So for α < 1 close to 1 the mean number of components of diameter ≥ n^{−α} is at least n^{2−C_*(1−α)}. The analogue for the plane wave.

*Not claimed:* α far from 1; a single dyadic window; explicit constants. The label of N091 stays "partial".

## Checks

| Claim | Hostile audit, 23:18–23:28 | Older text, hostile audit 23:17–23:21 | Blind reconstruction, level 1, 23:24–23:44 |
|---|---|---|---|
| Theorem A (a), (b) | VALID WITH FIXES (credit, one sentence) | VALID, with additions | PROVED; different proof (rotation to an independent copy instead of the repair by a fixed function) |
| Theorem A (c) | VALID | VALID | PROVED, sharper constant; different topological argument (tree of nodal domains, invariant domain) |
| Theorem B, Corollary | VALID WITH FIXES, conditional on the upper bound | VALID, given the upper bound | PROVED, with the upper bound as quoted input; different count |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor.md` | d4f8253ce15fed7531123b4e337a0d5f | current text (23:40 PT) |
| `code/` | | four illustrations; no proof uses them |
| `blind_statements.md` | 5d4ab0fd… | statements for the blind reader |
| `audit_hostile.md` | 293d0bfdfd34e6833cf7c7e62dfab323 | hostile audit of the version 9925eb8ba5515a7a6fe15646a12acab9 |
| `blind_reconstruction.md`, `code_blind/` | 0a8976a6885b42f682c7d26e02912b13 | second complete proof, two programs |
| `older/first_bound_text.md`, `older/audit_hostile.md` | 059733691a803187dea3a8d06591c2b4, d06e5238… | older text and its audit; its blind reader had not started |

**Version.** The text was changed after the audit (23:28 → 23:40). The audited version is not in the exchange folder, so the changed lines are not listed here. The integrator read the current text completely: issue 2 of the audit is settled in 4.3 (ii), no error was found, and the results are those that were audited. The blind reconstruction does not depend on this text at all.

## Fixes of the audit

| Fix | Where |
|---|---|
| Issue 1 (non-degenerate zeros) | settled by Lemma 1.6 of the text |
| Issue 2 (conditioning values up to 2λ) | in the text, 4.3 (ii) |
| Issue 3 (credit to M. H. Freedman, Math. Res. Lett. 4 (1997), 889–894) | sheet N091, "Credit and checks"; paper, Sections 1.3 and 3.1; missing in the constructor's text |
| Issue 4 (dependence of Theorem B on the upper bound) | sheet N091, after (8); paper, (1.2) and the sentence after it; above |
| Older text, F1 (range of α) | sheet N091, first page and (8) |

## Paper

`paper/nodal-four-arms-projective/` (15 pp., 30 December 2026, DRAFT): Theorem 1.1 = Theorem A (c), Theorem 1.2 = Theorem A (a), (b), Theorem 1.3 = Theorem B, Corollary 1.4. From the blind reconstruction: the exact count (n−1)(n+2), the path from f to −f, the non-degeneracy for two points, and the crude estimates next to the saddle in Section 7. From the constructor: the loops on the projective plane, Sections 4 to 6, Lemmas 7.1 and 7.2. The value of C_* is larger than in the constructor's text (it is not explicit in any case). Details in STATUS.md of the paper.

## Known and new

Known: the fact on the projective plane, for percolation (Freedman); counting pivotal points along a path to an independent copy (for Gaussian fields Beliaev, Muirhead, Rivera). New as far as the auditors could see: a lower bound for the four-arm probability at the level 0 without a crossing estimate; the repair of one small critical value; Theorem B. Three short searches.
