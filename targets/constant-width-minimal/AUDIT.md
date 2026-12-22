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
