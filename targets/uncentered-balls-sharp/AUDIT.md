Curated by Paata Ivanisvili

# AUDIT — target `uncentered-balls-sharp` (N029, question (a) for Euclidean balls; 22 December 2026, PT)

## Verdict (22 December 2026, 01:55 PT): VERIFIED

For the uncentered maximal operator M over Euclidean balls, every n ≥ 1, 1 < p < ∞:
∫_{Mf>t} f ≤ t·|{Mf > t}|, and inf‖Mf‖_p^p/‖f‖_p^p = p/(p−1), inf_E |{M1_E>t}|/|E| = 1/t. The key is an exact formula: every open set of finite measure is a fractional disjoint union of balls that touch its complement.
N029 stays **partial**: question (a) is answered completely for λ = 1 and balls (ellipsoids) only.

## Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | audited e0cdf71e28cef33aaa24694a3c6dd682 (01:07 PT); now 24ea05c8ec74cbc49b695107ca884afd (errata appended) | constructor A |
| `constructor_A2.md` | audited 7eb73422a369abc922113f2908ff5b3a; then a section on credits (01:42 PT); now c45882d06b14d9e7219d17d7ef1ba8e5 (errata appended) | constructor A, addendum |
| `audit_hostile_A.md` | 826e66b26ff3d46192ab22023669c5f1 | hostile audit A, frozen 01:36 PT |
| `blind_statements_A.md` | ba297578b3f38eb54a80fbc2f7af3b37 | statements for the blind reader |
| `blind_reconstruction_A.md` | 38370c24ffc346e43ee2f6b65c3b75a5 | blind reconstruction A, level 1, final 01:47 PT |
| `addendum_B.md` | 9e72fe7a81ba9f0a7a19ba752caaf5bb | the recorder; short proof (verified) and three additions (**not checked by a second reader**) |

`code_A/`, `code_audit_A/`, `code_blind_A/`, `code_record/`: numerical evidence only; no proof depends on it.

## Checks

- **Hostile audit A** (01:36 PT): all statements VALID (Lemmas 1, 2, Theorems 1–3, A2.1, A2.2, Corollary A2.3), no gap; fixes F1–F6 in scope, credits and wording. It contains another proof of the level set inequality (Section 3).
- **Blind reconstruction A** (level 1: complete own proofs from the statements alone; 01:47 PT): Theorems 1, 2, 3(a), (b), (c) VALID, no correction of the statements. The proof of the main step is different: with d the distance to the complement, the measure is written down explicitly, dm = (1/n)((n−1)da − dΔd). A second proof is close to the constructor's (finite complements, reflections). Disclosure by the reader: one command listed the file names of this folder; no other file was opened.
- **Recorder** (= auditor A): read the blind reconstruction line by line after freezing the audit, including its additions 5.1 and 7; everything is correct. The explicit measure is the limit of the constructor's measures. Independent numerical test of the explicit formula: `code_record/check_formula.py`.

## Where each statement of item (ix) of the sheet is proved

| Statement on the sheet | Proofs |
|---|---|
| Exact formula, m = (1/n)Δ½(\|a\|²−d²) | sheet (complete; short form of Section 2 of the blind reconstruction, by the recorder); `blind_reconstruction_A.md`, Sections 2 and 6; existence of m: `constructor_A.md`, §§3, 4, 6 |
| ∫_{Mf>t} f ≤ t·\|{Mf>t}\| | sheet; blind, Section 3; constructor, §5; audit, Section 3.1 |
| Lower bounds p/(p−1) and 1/t | sheet; blind, Section 4; constructor, §7 |
| Upper bounds for every symmetric convex body K | idea on the sheet; complete: blind, Section 5, and constructor, §7 (two different proofs) |
| Neither infimum is attained | blind, Section 7 (addition of the blind reader); second reader: the recorder |
| 1/((p−1)B(n)) ≤ c_K(n,p)−1 ≤ 1/(p−1) | source, Theorem 1, and the upper bound |

## Fixes required by the audit

F1 (scope "λ = 1, balls"; two consequences for the order in n), F3 (credits), F4 (no statement on the medial axis for general U), F5 (the conjecture c_ball(n,p) → ∞ deleted from item (iv) and from the index text), F6 (remarks 3, 4 of §8 not on the sheet): applied to the sheet; F1–F4 also as errata at the end of `constructor_A.md` and `constructor_A2.md`.

## Known and new

Known: n = 1 (Lerner, J. Anal. Math. 112 (2010): lower bound; sharpness: N024 of this collection); all n with the Besicovitch constant (source); parallelepipeds (source, Corollary 1; sharpness: N024); functions with many scales for dyadic maximal operators (Melas, Nikolidakis, Stavropoulos 2013); a conditional statement of Pan and Dong (Theorem 3.6). New as far as we can tell: the exact formula, the level set inequality and the sharp constants for n ≥ 2.

## Verified by the hostile audit only (not on the sheet)

Theorem A2.1 (weak type (1,1) with constant one for the averages over the largest balls in U), Theorem A2.2 and Corollary A2.3 (gain c/((n log(n+1))²p) for every body, λ = 1, p ≥ 3).

## Not checked by a second reader (not on the sheet)

`addendum_B.md`: (1) for balls and every λ ∈ (0,1], ∫_{M_λf>t} f ≤ λ^{−1}t|{M_λf>t}|, so λp/(p−1) ≤ inf‖M_λf‖_p^p/‖f‖_p^p ≤ p/(p−1) for every n (the constructor's remark has λⁿ); the order 1/λ is optimal among constants independent of n. (2) For smooth strictly convex norms the level set inequality with the constant C(K) (asymmetry of the duality map), for ℓ_q^n bounded independently of n and close to 1 for q close to 2. (3) For n = 1, and for parallelepipeds in every dimension, the infimum p/(p−1) is not attained (this is Problem 6.1 of `paper/maximal-lower-bound`, N024; n = 1 is also a case of Section 7 of the blind reconstruction).
Section 5.1 of the blind reconstruction (sharpness for parallelepipeds) is a second proof of a result of N024.

## Open (N029 after this pass)

λ = 1: the sharp constant for cubes, n ≥ 2 (whether it is (p/(p−1))^{1/p}), and for other bodies that are not ellipsoids; the order of c_K(n,p)−1 as p → ∞ with constants independent of n. λ < 1: sharp constants; cubes and other bodies with flat caps for fixed λ and large p. Question (b): see the target `almost-centered-lambda`.

## Sentences in earlier papers that are now outdated (not changed)

`paper/uncentered-maximal-dimension/main.tex` (md5 ac9d610c…): lines 223, 225–227 (conjecture on balls: false), 1266–1269, 1301 (item 2). `paper/maximal-lower-bound/main.tex` (md5 a0eaa2dd…): line 568 (Problem 6.2: for balls the constant is p/(p−1)) and, after a check of `addendum_B.md`, Section 4, line 564 (Problem 6.1).

Recorded on the sheet N029 at 01:57 PT. Earlier passes: `targets/uncentered-maximal-dimension/AUDIT.md`.
