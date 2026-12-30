Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7N` (N213, heat smoothing conjecture of Mendel and Naor, real functions, exponents p > 2: what weights cannot do; 30 December 2026, PT)

**Question.** Can the conjecture for p > 2 be proved with the sufficient inequality (D) of the sheet, item (vii)(a), or with a weight for |f|² whose degree is at most a multiple of the energy k of |f|^{p/2}, if only the size of |f| and of k is used?

## Verdict (30 December 2026, 06:43 PT): VERIFIED (valid with fixes, all applied). Negative results on methods. The conjecture for p > 2 is neither proved nor refuted; N213 stays **partial**

The texts were written in `targets/heat-smoothing-7/`. That folder holds the record of another result (item (ix)); so the texts and reports are kept here, in a folder of their own.

## Claims and checks

| Claim | Hostile audit | Blind reconstruction | Integrator (third reader) | Sheet |
|---|---|---|---|---|
| **N1.** For every p > 2 inequality (D) is false, with any constant C (`constructor_N.md`, Sections 3–5) | VALID WITH FIX (one missing reason) | PROVED, level 1 | read, constants computed again | (vii)(a) |
| **N2.** 1 < q < 2: for all c > 0, C < ∞ there are n and V ≥ 0 on the cube, k > 0, with \|E VW\| ≤ c‖V‖_q‖W‖_{q′} for all real W of degree ≤ Ck (`constructor_N.md`, Section 6) | VALID | PROVED, level 1 | read | (xi)(b) |
| **N5.** 1 < q < ∞: for all c > 0, C < ∞ there are n and a smooth V > 0 on ℝⁿ with E V\|ψ\|² ≤ c‖V‖_q‖\|ψ\|²‖_{q′} for all Hilbert space valued polynomials ψ of degree ≤ Ck; the same on the cube (`constructor_N2.md`, Sections 3–8) | VALID | PROVED, level 1, by another proof (Gauss space and cube) | read | (xi)(a) |
| **Lemma S.** In Gauss space such weights for all tail functions would imply (G) for this p (`constructor_N2.md`, Section 12) | found and proved by the hostile auditor | **not given to the blind reader** | proof derived again; remark on polynomials added | (xi), marked there as not proved independently |

p = 2q. N1 and N2 use the theorem of Heilman and Ivanisvili (arXiv:2612.36345v1, Theorem 1.1; preprint). The auditor and the integrator compared its statement with what is used; the blind reader took it as given. N5 uses no external theorem. Lemma S uses Theorem 1.2 of Chen, Chewi, Lu and Zhang (arXiv:2609.32851v1, preprint; statement compared, proof not checked).

For 1 < q < 2 the cube part of N5 also follows from N2 (blind reader).

## Fixes (numbers of `audit_hostile_N.md`, Section 4; all old strings were replaced by script, each occurred once)

| No. | Content | Where |
|---|---|---|
| 1 | N1: R is not constant, so E RΔR > 0 (the missing reason) | `constructor_N.md`, Section 5, Conclusion |
| 2, 3, 7, 9, 10 | titles and sentences on what is excluded: only weights of degree O(k), only for general functions | titles; `constructor_N.md`, Section 7; `constructor_N2.md`, Sections 1 and 9 |
| 4 | (4.1) for r > 1 and real a > b | `constructor_N.md`, Section 4 |
| 5, 6 | proposed text for the sheet: (D) is no longer named as sufficient; "preprints" | `constructor_N.md`, Section 10; sheet |
| 8 | the implication "weights give the full rate" had no proof: Lemma S | `constructor_N2.md`, Sections 1 and 12 |
| 11 | cube: also ‖V_N‖_q → ‖V‖_q | `constructor_N2.md`, Section 8 |

No statement of a theorem was changed. By the integrator: headers, file names in references, one sentence in Section 7 of `constructor_N.md` (N5 covers p ≥ 4 for sums of squares), the remark after Lemma S.

## What is not excluded, and what is open
- Weights for V = |f|² when f is a tail function of a level much larger than k. In Gauss space their existence would imply (G). Open. *(Added on 30 December 2026: (G) is proved since by another method, see `targets/heat-smoothing-7W/AUDIT.md`; whether such weights exist is still open.)*
- Weights of larger degree; they would give a weaker rate.
- The inequality E HΔH + 𝔇_{2/p}(|H|) ≥ d·E H² (true), items (vii)(b)–(e), certificates as in (viii)(b).
- Lemma S on the cube: the Bernstein inequality that it needs is not known to us.
- The conjecture and (G) for every p > 2.

## Consequence for an older record
`targets/heat-smoothing-p-above-2/AUDIT.md` (22 December 2026) lists this inequality, there called (ED) or (ED_s), as open for every s in (0,1). With s = 2/p, N1 shows that it is false for every s in (0,1).

## Credits and literature
The construction rests on Heilman and Ivanisvili (counterexamples for exponents below 2; passage from a torus to Gauss space and back). New as far as we can tell: N1, N2, N5 and Lemma S. The auditor and the constructor made only a short comparison with the literature.

## Files
| File | md5 |
|---|---|
| `constructor_N.md` (audited version: f7928b057ec7ac9102f5ba5f8a0162f4) | a255ab5527bca9a7dfe0740813aa48bc |
| `constructor_N2.md` (audited version: 8dec9cc9b29f036b0674b61ac2ddc10a) | 63616e1de262887170e88559648db359 |
| `audit_hostile_N.md` (06:06–06:20 PT) | 02ffccae862de74f695b20deb9d86c60 |
| `blind_reconstruction_N.md` (06:18–06:25 PT) | 4464d5f3fff562e95ae0cb2360718a48 |
| `blind_statements_N.md` | 83a6c83378d14a0488060007237c77e1 |
| `blind_statements_N2.md` | 4079d84957c6a6606348e50fbeffdfc6 |
| `code_A/`, `code_audit_N/` | small numerical tests; no proof uses them; not run again by the integrator |

All checks were made by automated readers, not by human referees.

## Recorded

30 December 2026, 07:32 PT. Published in commit a7633db24 (07:31 PT). Entered: `problems.yaml` (N213, `our_status`; its target stays `heat-smoothing-7Q`), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`. N213 stays **partial**, literature status PARTIALLY SOLVED; no count changed.
