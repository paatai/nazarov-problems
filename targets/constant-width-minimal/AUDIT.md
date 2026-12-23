Curated by Paata Ivanisvili

# AUDIT — target `constant-width-minimal` (N122; 22 December 2026, PT)

Problem: N122, the Blaschke–Lebesgue problem in dimensions n ≥ 3; here only the high-dimensional part. r_n is the smallest effective radius of a body of constant width 2 in Rⁿ.

## Claims
1. r_{kn} ≤ (8n)^{1/n} r_n for all n, k ≥ 1; the limit r_∞ = lim r_n exists; r_∞ ≤ (8n)^{1/n} r_n.
2. r_∞ ≥ 14√2/25 = 0.7919… > √3 − 1.
3. On the sphere the limit of σ_n(w) exists for every width w ∈ (0,π).
4. r_∞ = inf_n inf_K (n/(2πe))^{1/2} inf_{t>0} (∫ exp(t(4 − F_K²)))^{1/n}.

## Files
| file | md5 |
|---|---|
| `constructor_A.md`, version audited (03:18 PT) | 6171a1211f8afe644d5ad52917021be9 |
| `constructor_A.md`, now, with Section 12 (errata) | ec766a659fc88cff0b49b00bbb185f2e |
| `blind_statements_A.md` | fc6892efe72d44c8ce29aa08f2d057f9 |
| `audit_hostile_A.md` | 6b0b34ff2150b19a04eb38a378386fd9 |
| `blind_reconstruction_A.md` | 62a1eb7bf01e9b7bda90ee1d397a5414 |

Computations (`code_A/`, `code_audit_A/`, `code_blind_A/`) are evidence only. No proof uses them.

## Verdict (04:01 PT): VERIFIED
- **Hostile audit A** (03:21–03:58 PT; before the blind report was opened): claims 1–4 **VALID**, no fix in any proof. The bound for the volume of an unknown completion comes from the set of all points at distance ≤ 2 from the product set. The step from the dimensions kn to all N does not use monotonicity. Claim 2 holds for every body and all large n, so it bounds the lower limit without claim 1. The class of spherical bodies agrees with the definition of the source (checked at Lassak 2020, Theorem 2, and Han–Wu 2021, Theorem 1; a direct proof is in the audit).
- **Blind reconstruction A** (level 1; 03:21–03:57 PT): claims 1–4 **VALID** with own complete proofs. Claims 1 and 4 by the same product idea with a better factor (6n^{1/4} for finite k, 3 in the limit k → ∞). Claim 3 with the Brunn–Minkowski inequality in truncated cones instead of Gaussian measure. Claim 2 by a different proof (averages in Gauss space), with 0.7959 in place of 0.7919.
- The recorder read Section 4 of the blind report line by line and found no gap. The constant on the sheet stays 14√2/25.

## Changes after the audit
Errata 1–5 in Section 12 of `constructor_A.md`: one number in a remark (0.7985 instead of 0.7989), positivity of the limit on the sphere (known), credits. No statement changed.

## Known and new
- Known: Schramm (1988), r_n ≥ √(3+2/(n+1)) − 1; his Problem 2, "Show that lim r_n exists and compute it". Arman, Bondarenko, Nazarov, Prymak, Radchenko (2025): limsup r_n ≤ 0.89071…. Hall, Prymak, Sujsuntinukul (arXiv:2606.30960v2, August 2026): 0 < liminf σ_n(w) ≤ limsup σ_n(w) < 1; "existence of the limit … is not known, which is also the case for the Euclidean situation".
- Known since 14 December 2026 (unrefereed preprint, not checked here): D. Radchenko, Hexagon 2612.02091v1, the case w = π/2 of claim 3 with the exact minimum 2^{−N}.
- New as far as we can tell: claims 1, 2, 4, and claim 3 for w ≠ π/2. Searches: Section 7 of the audit, Section 7 of the blind report, Section 9 of `constructor_A.md`.

## Open
The value of r_∞; whether r_n is decreasing (Schramm's Problem 1); the minimum and the minimizers for every fixed n ≥ 4.

## Not used
Remark 5 of Section 6 of the blind report is a lead for w > π/2 (at w = 2π/3 the value 0.829). It is not proved, and it is weaker than what two unrefereed notes claim for spherical polars: A. R. Pullagurla, Zenodo 24733815 (2 December 2026), 1/1.204 = 0.8305…, and a note curated by A. Prymak (6 October 2026, marked "not verified"), base 1.1664 for Borsuk's problem.

Recorded on the sheet N122 (partial) at 04:01 PT.

---

# Second result: symmetric bodies (22 December 2026, PT)

## Claims (Theorem 5)
M_n and U_n are the bodies of Arman, Bondarenko, Nazarov, Prymak, Radchenko (2025) and of Arman, Bondarenko, Prymak, Radchenko (2025); r_0 = 0.89071…. G is the group of the permutations of the coordinates inside k given blocks.
- (a) For every G-invariant body K ⊂ Rⁿ of constant width 2, the largest product of the gaps between neighbouring coordinates (in every block) is at least that of M_n. Every n, every G.
- (b) If k_n (log n)/n → 0, then Vol K ≥ e^{−o(n)} Vol M_n, uniformly in K. So r_0 is the exact rate in this class.
- (c) The same rate r_0 for bodies with the symmetries of a regular simplex.

## Files
| file | md5 |
|---|---|
| `constructor_A_symmetric.md`, version read by the auditor (04:02 PT) | 1b48024574c14996c36fb5b28410dbd9 |
| `constructor_A_symmetric.md`, version of 04:05 PT (two lines without mathematics changed) | b3c0be1e170db1d49ec039e90f866b55 |
| `constructor_A_symmetric.md`, now, with Section 11 (additions) | 7cd7ed99cd0b3a5d758d3442913024ce |
| `blind_statements_A_symmetric.md` | 6a0a03b31769a6e64ba6649408f62775 |
| `audit_hostile_A_symmetric.md` | 8de82b86da4e92534e660e57f293aa71 |
| `blind_reconstruction_A_symmetric.md`, version of 04:14 PT with all proofs | 9eb5bac2f0bb8b94d89b6122d4247a77 |
| `blind_reconstruction_A_symmetric.md`, final version, 04:19 PT; with numerical checks, remarks and a literature section (Theorem 5 not found in print) | d90a6f00ba95fcbbb0edf64cc91330c3 |

## Verdict (04:16 PT): VERIFIED
- **Hostile audit** (04:04–04:15 PT; verdict saved before the blind report was opened): (a), (b), (c) and Lemma 7 **VALID**, no fix in any proof. Points examined: the comparison point Q need not lie in K, only its distance to one point of K matters; ties in the order of the antipodal point; odd blocks; uniformity in K of the error in the passage from gaps to volume; the passage from the hyperplane to R^{n+1}. Numerical tests agree (`code_audit_A/check_sym_*.py`).
- **Blind reconstruction** (level 1; 04:04–04:14 PT): (a), (b), (c) **VALID** with own complete proofs. (a) by a dual argument (concave sequence of the reciprocal gaps, support function at one vector, rearrangement); (b), (c) with the convex hull of one orbit. The recorder read these proofs step by step and found no gap.

## Known and new
- Known: the bodies M_n, U_n and the upper bound; Question 1.3 of the second paper ("Is U_n the minimizer of the volume among all bodies of constant width in Eⁿ having symmetries of a regular simplex?"). Unrefereed texts of 2026: yes for n = 3 (Hexagon 2612.02994), no for every fixed n ≥ 4 (Hexagon 2610.00650).
- New as far as we can tell: Theorem 5. Searches: Section 6 of the audit.

## Open
Whether bodies without such symmetries can have a rate below r_0 (only r_∞ ≥ 0.7919… is known); minimizers in a fixed dimension.

Recorded on the sheet N122 (partial) at 04:16 PT.
