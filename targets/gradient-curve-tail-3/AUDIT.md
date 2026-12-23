Curated by Paata Ivanisvili

# AUDIT — target `gradient-curve-tail-3` (problem N064: length of the gradient curve to the sink; December 2026, PT)

**Status: SOLVED.** Question 12.2 of Nazarov–Sodin–Volberg, "Find the order of decay of the tails P{ℓ_z > R} as R → ∞", is answered as printed.

**Claim.** f is the Gaussian entire function, U = log|f| − ½|z|², ℓ_z the length of the gradient curve of U from z to its sink, φ(R) = R^{3/2}(log(R+1))^{1/4}. There are absolute constants C, c > 0 with ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)} for all R ≥ 1. New is the upper bound P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) for R ≥ R_0. The lower bound is Theorem D of `paper/gradient-curve-tail` (exp(−26R^{3/2}(log R)^{1/4}), R ≥ 5·10^{11}).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A_sharp.md` | 06b0ced5cd685e0f07f0d6d10b3f906c (56709cb0397b53fc9f67c06cf9056f55 before the errata; this is the audited version) | first proof of the upper bound |
| `constructor_A.md` | bed636c5d45917800ca5bbdae63d96ca | weaker bound; its lemmas are used by the first proof |
| `exact_order_B.md` | 451f73d581b0ae6a60275b39f67a4652 | second proof of the upper bound |
| `blind_reconstruction_A.md` | 1324b93fd9fab9d062e2cfe7db307999 | weaker bound; its lemmas are used by the second proof |
| `audit_hostile_A_sharp.md` | 536396791921269a54dd8cf90fa3272c | hostile audit of the first proof |
| `audit_hostile_B_exact_order.md` | e536e125410e470d7a7f639a2fc32171 | hostile audit of the second proof |
| `cross_check_of_A_sharp.md` | 9b7b6692aa4cbbad76386e871c0a4615 | first proof, checked by the author of the second |
| `cross_check_of_B.md` | e0ab9ce94b7f29a744c04e2ae36454c4 | second proof, checked by the author of the first |
| `audit_hostile_A.md` | da0c6454194c290f29d2c485c542c694 | hostile audit of `constructor_A.md` (21 December) |
| `code_A/`, `code_audit_A/`, `code_cross_check_B/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit of the first proof** (22 December 2026, 00:38 PT; addendum 00:41 PT): VALID, five fixes of wording.
- **Hostile audit of the second proof** (22 December 2026, 00:39 PT; addendum 00:41 PT): VALID, five fixes of wording. One of them (W1) the auditor had missed; it was found by the cross-check.
- **Cross-checks** (files of 22 December 2026, 00:31 and 00:39 PT): each author read the other proof after his own was frozen: VALID in both directions, no mathematical fix. The auditor opened these two files only after his own verdicts were on file.
- **Lower bound.** Theorem D passed two paper audits; the auditor read its complete proof and recomputed the main steps (`audit_hostile_A_sharp.md`, Section 5, with the list of what was not recomputed).

**In place of a blind reconstruction.** The second proof was not written from a given statement. Its author found the sharp bound himself, after his blind reconstruction of the weaker bound; he had read the introduction and Theorem D of the paper, but no file of the constructor or of the auditor. His file was saved at 00:10:31 PT, the constructor's at 00:12:22 PT. So the proofs are independent of each other. Both authors knew the lower bound, and with it the order to be expected.

**The two proofs** share the exponential law of the travel time, the Cauchy–Schwarz inequality, the approximation of f′/f by a rational function of degree O(log R) in discs of radius √log R, and Fatou's theorem on attracting cycles (in the first proof through the theorem of Khavinson and Neumann). The other steps are different; see the table in `audit_hostile_B_exact_order.md`, Section 3.

## Fixes
- First proof: F1 (domain of the centres in Lemmas 2, 8, 9), F2 (reference in Lemma 11), F3 (reduction to regular r), F4 (all lemmas of `constructor_A.md` are used), F5 (projection theorem for z ≠ 0). All in "Errata after the audit" at the end of `constructor_A_sharp.md`.
- Second proof: W1–W5, listed in `audit_hostile_B_exact_order.md`, Section 5. The file itself is unchanged. W1 concerns Lemma 1 of `blind_reconstruction_A.md`: the corner of the path must be chosen inside the disc.
- `constructor_A.md` has another md5 than in the record of 21 December (1dfdc7d2…), because the file was saved once more at 23:10 PT. A comparison with the audited version (48510a75…) shows two differences only: the time in the header and the appended errata. The mathematical text is the audited one.

## Known / new
- *Known:* P{τ_z > t} = e^{−2t}; the length and area estimate (Nazarov–Sodin–Volberg 2007, Section 8); at most 5n−5 solutions of conj(r(z)) = z and at most 2n−2 attracting ones for a rational function r of degree n > 1 (Khavinson–Neumann 2006, after Khavinson–Świątek 2003); small-ball estimates for Taylor coefficients.
- *New as far as we can tell:* the theorem; the packing inequality (area plus number of zeros near a slow gradient curve ≥ c·length·√log R); the use of complex dynamics for gradient curves; the flux argument for multiple passes. No result on ℓ_z was found in the literature (searches of 6, 21 and 22 December 2026).

## Not determined (and not asked in the source)
Whether −log P{ℓ_z > R}/(R^{3/2}(log R)^{1/4}) has a limit, and its value; explicit constants in the upper bound.

Recorded on the sheet N064, 22 December 2026, 00:45 PT.

## Outdated sentences in the paper (not changed)
`paper/gradient-curve-tail/main.tex` (version 2.1): line 70 (abstract: "so that −log P = R^{3/2+o(1)}"), line 141 (introduction, the same), line 1035 ("These two bounds do not determine the power of log R"), line 1041 (the order R^{3/2+o(1)}; "We prove neither the packing statement …"), line 1043 ("whether the factor (log R)^{1/4} in Theorem D is needed; the bound in the note does not answer this": it is needed). For the paper the author of the first proof recommends the second proof (shorter, weaker tools; `cross_check_of_B.md`, Sections 3 and 5).

## Earlier result of this target (21 December 2026)
P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for R ≥ R_0, so −log P{ℓ_z > R} = R^{3/2+o(1)}. Two different proofs: `constructor_A.md` (hostile audit VALID, 21 December, 23:10 PT; errata T1–T3) and `blind_reconstruction_A.md` (level 1, 23:06 PT). It is contained in the theorem above. Its local length estimate (length ≤ C(n + log R) in a unit disc with n zeros nearby) stays on the sheet as item (v).
