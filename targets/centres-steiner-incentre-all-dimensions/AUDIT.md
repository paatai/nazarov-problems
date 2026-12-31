Curated by Paata Ivanisvili

# AUDIT: target `centres-steiner-incentre-all-dimensions` (problem N121, every dimension d ≥ 3; 30 December 2026, times PT)

**Subject.** The Steiner point s and an incentre i of a convex body K ⊂ ℝ^d, relative to the circumradius R and to the diameter. For m ≥ 2 let 𝓔_m and 𝓔′_m be the best constants in |s−x| ≤ 𝓔_m R and |s−x| ≤ 𝓔′_m diam K for all convex bodies in ℝ^m and all points x ∈ K (explicit maxima of functions of one variable, sheet N121, Theorem G(a)).

## Claim and verdicts

| Claim | Statement | Hostile audit (`audit_hostile.md`) | Blind reconstruction (`blind_reconstruction.md`) |
|---|---|---|---|
| Theorem 5 | for every d ≥ 3, every convex body K ⊂ ℝ^d and every incentre: \|s−i\| < 𝓔_{d−1} R and \|s−i\| < 𝓔′_{d−1} diam K; both constants are best possible | VALID (04:05 PT). Two justifications of one line have to be added (d ≥ 1002), three cosmetic remarks: `ERRATA.md` | PROVED, level 1 (03:43 PT), by hand for all d ≥ 8 |

For 3 ≤ d ≤ 7 this is Theorem 3(b) of `../centres-all-dimensions/constructor_A.md`, and the constants are best possible for all d ≥ 3 by Theorem 3(a) there (both checked twice, `../centres-all-dimensions/AUDIT.md`). New here: d ≥ 8.

## The two proofs

- *Constructor (`constructor_A.md`, Section 5).* The body is projected along all contact normals of the inscribed ball at once, and the losses are averaged. For 8 ≤ d ≤ 1001 the last inequality is verified in ball arithmetic (`code/thm5_check.py`), for d ≥ 1002 it is proved by hand. The auditor repeated the whole computation with an own program and another library (all 8 ≤ d ≤ 105 for condition (5.4), all 100 ≤ d ≤ 1001 for (5.8), 14 minutes; smallest slack 0.0467), and tested the steps on 178 random bodies.
- *Blind reader (`blind_reconstruction.md`).* Steinhagen's slab, symmetrization about its middle plane, and a Lagrange multiplier for the extremal problem in dimension d−1. The loss is at most ½γ_d S_d r (γ_d mean width of a unit segment, S_d Steinhagen's constant), and ½γ_d S_d → √(2/π) < 1. Only about 20 comparisons of explicit numbers are needed.

The paper `paper/centres-two-distances` (Theorem 1, Section 2) uses the second proof, because it is shorter and needs no computer. The integrator derived every step again: the multiplier lemma (its proof was in another report, `../centres-all-dimensions/thm34_blind_reconstruction.md`; it is complete in the paper now), the location of the maxima, the slab lemma, the version of Steinhagen's theorem with the position of the incentre, the differences 𝓔_d−𝓔_{d−1}, and all numbers (new program `paper/centres-two-distances/code/numbers.py`, called `section2_numbers.py` since version 1.0 of the paper; ball arithmetic: all true).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 98236fe787e3c3e0dee80ed09ffac719 | the audited text (03:27 PT). Section 5 is the new result; Sections 1 to 4 are the text of the target `centres-all-dimensions` and were audited there |
| `ERRATA.md` | 2fea4d98ffc6422db39dbf821e6627f0 | corrections required by the audit |
| `code/` | | `thm5_check.py` (proof, 8 ≤ d ≤ 1001), `thm5_tail.py` (constants for d ≥ 1002), `out_thm5.txt` (output), `thm5_test.py`, `thm5_explore.py` (tests only) |
| `audit_hostile.md` | eac776aeb9591b8485b5f86196813224 | hostile audit; programs in `code_audit/` |
| `blind_statements.md` | 76ed485ac7b68e43255cfbe24d57261e | input of the blind reader |
| `blind_reconstruction.md` | c926fc11d8ed141abf26203eb0c4cc66 | blind reconstruction; programs in `code_blind/` |

## Where it is used

Sheet N121, version 3: Theorem G(b), (c) and Table 2 (row s(K), i: complete for all four sizes in every dimension). In version 2 of the sheet G(b) was a two-sided bound and G(c) the exact result for 3 ≤ d ≤ 7.

## What is not claimed

Nothing on bodies with equality: the suprema are not attained; they are approached by flat bodies. No statement on other pairs of centres.

## Credits

S. Durocher and D. Kirkpatrick 2006 (𝓔₂ and the optimal bodies in the plane), S. Durocher 2006 (lower bound 𝓔₃, conjecture in dimension three), P. Steinhagen 1922, P. McMullen 1984 (the same pair relative to the mean width). The auditor found no earlier result on s and i relative to R or the diameter (six searches on 30 December 2026).

## Recorded

30 December 2026, 04:58 PT. Published in commit 9614eba4a (04:54 PT). Entered: `problems.yaml` (N121; its target stays `centres-all-dimensions`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**; no count changed.
