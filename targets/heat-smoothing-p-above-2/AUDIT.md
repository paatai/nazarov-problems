Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-p-above-2` (N213, heat smoothing conjecture of Mendel and Naor, real functions, exponents p > 2; 22 December 2026, PT)

**Question.** Is there for every p > 2 a constant c > 0 with ‖e^{−tΔ}f‖_p ≤ e^{−cdt}‖f‖_p for all n ≥ d ≥ 1, t ≥ 0 and all real f on {−1,1}^n whose Walsh spectrum lies in {|S| ≥ d}? This is form (C1) on the sheet. For each fixed p it is equivalent to the conjecture.

## Verdict (22 December 2026, 04:17 PT): VERIFIED (valid with fixes, all applied). The conjecture is not settled; N213 stays **partial**, literature status PARTIALLY SOLVED

**Note of 30 December 2026.** Inequality (ED), and (ED_s) for every s ∈ (0,1), is false: see Theorem N1 in `targets/heat-smoothing-7N/AUDIT.md`. Where this record calls it open, it gives the state of 22 December 2026. The statements that are proved here are not affected.

N is the operator Δ of the sheet, 2 < p < ∞, H = sgn(f)|f|^{p/2}, 𝔇_s(R) = Σ_{j<n} dist(R, R^s𝒫_j)² for R ≥ 0, and f is a tail function of level d.

- **Theorem E.** E HNH + 𝔇_{2/p}(|H|) ≥ d·E H². So the conjecture for p follows from one inequality for nonnegative functions, (ED): 𝔇_{2/p}(R) ≤ C·E RNR. (ED) is open.
- **Theorem F.** If |f| is a product ∏u_i(x_i), with arbitrary signs of f, then ‖Nf‖_p ≥ (2(p−1)/(p²−2p+2))·d‖f‖_p. If |f| is a product on every leaf of a decision tree of depth D < d, the same holds with d−D.
- **Theorem A.** The conjecture for p is equivalent to an approximation property: sgn(g)|g|^{2−2/p}, deg g ≤ k, ‖g‖_2 ≤ 1, is within η in L^{p′} of a function of degree ≤ C(η)k. The single value η = ¼ is enough.
- **Theorem C.** The tail spaces of level d are not K-closed in (L², L^∞) uniformly in d: 1+2Λ_d ≥ ½e^{(d−1)/64}.
- **Theorems B, D, Proposition G:** a bound for |f| that is flat on the leaves of a tree; (ED) ⟹ (ML_p) ⟹ conjecture; a lower bound for the exponential type.

**Why "partial".** No p > 2 is settled. Theorem F concerns a special class, and it is a bound for Nf, not a decay for all t. Theorems E, A and D are reductions; Theorem C closes one route.

## Files

| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | cb1ba6763e1a3de1908dad1b553edf84 | 03:27 |
| `constructor_A.md` (now, with "Errata after the audit") | 67f6cabf5e413b1fa0e32b07c2f3b4f7 | 04:13 |
| `audit_hostile_A.md` | a5e724c87ad0d092cc57ff0cd1bdeccf | 04:06 |
| `blind_statements_A.md` | 7e0578f3fa0f7744c6edfba36da5b980 | 03:23 |
| `blind_reconstruction_A.md` | 1bb2737d876f9bf57afb4016b05382ed | 03:43 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks

1. **Hostile audit A** (03:31–04:06 PT). Theorems A–F, Proposition G and the equivalence of (HS_p) with (C1), with the same constant and for all t ≥ 0: VALID. No gap in a proof. The proposed sheet text: VALID WITH FIXES F1–F3 (wording).
2. **Blind reconstruction A** (level 1, statements only; all proofs on file 03:39, final 03:43 PT). Theorems A–F and Proposition G: VALID, no correction. The proofs of E, A and D follow the same lines as the constructor's; E has essentially one proof. The proof of Theorem C is different: a Chebyshev polynomial in Σx_j, a linear functional on 𝒫_{d−1} and the limit n → ∞, instead of a product of three-term sums. Theorems F, B and Proposition G are proved in stronger forms.
3. **Third reading** (04:07–04:16 PT) by the recorder, who is the author of the hostile audit and opened the blind report only after the audit was final. All proofs of the blind report were checked line by line; no error and no overstatement. Test `code_audit_A/third_reading.py`: the inequality behind the stronger Theorem F and the stronger Theorem B for 436 random tails with random trees; the numbers in the proof of Theorem C.

## Fixes

| Fix | From | Applied |
|---|---|---|
| F1: "the conjecture cannot be proved by exact real interpolation" does not follow from Theorem C | audit | errata E1; sheet, (vii)(d) |
| F2: Theorem F is a statement on f itself; no decay for all t follows | audit | errata E2; sheet, (vii)(b) |
| F3: what was tested numerically for (ED), and C ≥ 1−2/p is necessary by [Cor26, Theorem 5] | audit | errata E3; sheet, (vii)(a) |
| k in (ML_p) is a real number | audit (optional) | errata E4; not on the sheet |
| stronger forms of Theorems F and B and of Proposition G | blind | errata E5; F on the sheet, (vii)(b) |
| {−1,0,1}-valued functions: (C1) is known for every d [HMO, Theorem 1.3] | audit | sheet, "Previous results" (it was missing there) |

## What was checked twice and what once

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem E with its consequence | VALID | VALID | (vii)(a), with proof |
| (ED_s) for products, C = (1−s)² | VALID | VALID | (vii)(a), (b), with proof |
| Theorem F, factor (1−3δ/2)d, δ < 2/3 | VALID | VALID | contained in (vii)(b) |
| Theorem F, factor d−D for every D < d | not in the audited text; checked line by line and by computer in the third reading | proved | (vii)(b), with proof |
| Theorem A | VALID | VALID, explicit constants | (vii)(c), main ideas |
| Theorem C | VALID | VALID, different proof | (vii)(d), main ideas |
| Theorem B; its stronger form | VALID; third reading | VALID; proved | no |
| Theorem D | VALID | VALID | no |
| Proposition G; its stronger form | VALID; third reading | VALID; proved | no |
| (ED_{2/p}) is false in general for C < 1−2/p | audit, F3; it rests on [Cor26, Theorem 5], an unrefereed statement whose proof was read once by this project | not covered | (vii)(a) |
| Bounded Λ_d would give (C2) with c = 2/p | recorder, see below | not covered | (vii)(d) |
| Numbers for (ED) with C = 1 | audit (own programs) | not covered | (vii)(a), marked as numerical |

*Bounded Λ_d would give (C2).* Let f ∈ T_d and u = e^{−tN}f ∈ T_d. Then K(s,u;L²,L^∞) ≤ K(s,u;T_d∩L²,T_d∩L^∞) ≤ e^{−dt}K(se^{dt},f;T_d∩L²,T_d∩L^∞) ≤ Λ_d e^{−dt}K(se^{dt},f;L²,L^∞). In the norm of (L²,L^∞)_{θ,p} = L^p, 1−θ = 2/p, the substitution s ↦ se^{dt} gives the factor Λ_d e^{−(1−θ)dt} = Λ_d e^{−2dt/p}.

## Numerical evidence (not proofs)

- (ED_s) with C = 1: the ratio 𝔇_s(R)/E RNR stayed below 1 in all tests (local searches over all R for n ≤ 6 and over all symmetric R for n ≤ 16; maximum over one family of symmetric R for n ≤ 160). In this family the maximum increases with n: 0.952 for s = 0.1 and 0.733 for s = ½ at n = 160. It may tend to 1. For n = 160 double precision gives false values up to 4.8; the values here were computed with 120 and 200 digits.
- Theorem F: no violation. In the examples with one leaf the quotient E|f|^{p−2}f·Nf/E|f|^p was never below d, in the audit and in the blind report. For trees of depth 1 it can be below d: 1.732 for d = 2, n = 4, p = 16 (`code_audit_A/signs_tree.py`; one example recomputed with 50 digits). This is still above d−D = 1.

## Known, new, open

- **Known:** (C1) up to a factor (log d)² (Cortooms, preprint, December 2026); the case d = 1 with the constant 2(p−1)/(p²−2p+2), and {−1,0,1}-valued functions for every d (Heilman, Mossel, Oleszkiewicz); the approximation property implies the conjecture (in substance the argument of Cortooms). Tensor products of d functions of mean 0 follow from the case d = 1.
- **New as far as we can tell** (seven arXiv listings and the sources named in the audit, 22 December 2026): Theorems E, F, C, D; Theorem B for nontrivial trees; the conjecture implies the approximation property. All proofs are elementary.
- **Open:** the conjecture for every p > 2; (ED_s) for every s ∈ (0,1), with any constant C; (ML_p). Also not known: whether interpolation on tails fails at a fixed exponent, and whether the constant in Theorem F for one leaf can be 1.

## Recorded

Sheet N213, item (vii), "Previous results", "Still open", "Credits"; openness file; progress log; index entry: 22 December 2026, 04:17 PT. The paper `paper/heat-smoothing-real` (version 2.1) does not contain these results; none of its statements is outdated by them.
