Curated by Paata Ivanisvili

# AUDIT — target `gradient-curve-tail-3` (problem N064; follow-up of `gradient-curve-tail` and `gradient-curve-tail-2`; December 2026, PT)

**Claim.** Let ℓ_z be the length of the gradient curve of U = log|f| − ½|z|² from z to its sink, f the Gaussian entire function, and Λ(R) = −log P{ℓ_z > R}. There are absolute constants c > 0, R_0 with P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for R ≥ R_0. With the verified lower bound of the second pass (Theorem D of `paper/gradient-curve-tail`), cR^{3/2}/log R ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for large R. So **Λ(R) = R^{3/2+o(1)}**: the exponent in Question 12.2 of Nazarov–Sodin–Volberg is settled.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 1dfdc7d27dfaa38f14a80239880e469a (48510a7597ab4a25eed994b6c0889e96 before the errata; this is the audited version) | statement and proof |
| `audit_hostile_A.md` | da0c6454194c290f29d2c485c542c694 | hostile audit |
| `blind_reconstruction_A.md` | 1324b93fd9fab9d062e2cfe7db307999 | blind reconstruction, level 1 |
| `code_A/`, `code_audit_A/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (21 December 2026, 22:54–23:10 PT): VALID, no mathematical fix. Every lemma recomputed; the file did not change between the reading and the verdict.
- **Blind reconstruction A** (level 1; on file 23:06 PT, 21 December 2026): VALID, own complete proof of the same bound. The reader had not opened the constructor's or the auditor's files. He had proved the exponent 3/2 with the weaker factor (log R)^{−5/2} before he received this statement (`../gradient-curve-tail-2/blind_reconstruction_A.md`, Part II; hostile audit C there: VALID).
- *Third reading.* The recorder (who is the hostile auditor) read the blind reconstruction after his own verdict and checked its new parts (Lemma 3, Section 4, Proposition 4): no error found.

**The two proofs are different.** Common: the travel time (Cauchy–Schwarz, exact law of τ_z) and the counting of connected sets of cells.
| | constructor | blind reader |
|---|---|---|
| length in a unit disc | ≤ C(n + log R): exact logarithmic poles plus a polynomial of degree C log R; points of minimal gradient on level lines; Crofton, Bézout | ≤ C(n + 1)(log R)² per dyadic size of ∇U: thin strips {‖∇U‖ ≤ δ} because ΔU = −2; decomposition into discs on which (f′/f)′ is almost constant |
| clusters of zeros | smoothed potential V with ‖∇V‖² ≤ 4(b − V): a cluster makes a region of comparable area deep | covering argument, Gaussian estimate for many Taylor coefficients at separated centres |

## Fixes
T1 (credit: D'Acunto–Kurdyka, Ann. Polon. Math. 127 (2021), 13–50), T2 (one more word in Case 2b), T3 (time in the header): in `constructor_A.md`, "Errata after the audit"; T1 also on the sheet.

## Known / new
- *Known:* P{τ_z > t} = e^{−2t}; the length and area estimate (Nazarov–Sodin–Volberg 2007, Section 8); the method of D'Acunto–Kurdyka; small-ball estimates for Taylor coefficients.
- *New as far as we can tell:* the theorem, both local length bounds, the use of the smoothed potential. No bound for the tail of ℓ_z was found in the literature (searches of 6 and 21 December 2026).

## Status word and what stays open
The sheet stays **partial**. Question 12.2 asks for the order of decay; the source states its own results of this kind up to constants in the exponent. Settled: the exponent 3/2. Open: the power of log R in Λ(R), which lies between −1 and ¼.

Recorded on the sheet N064, 21 December 2026. No interim record was made of the bounds with R^{4/3} (`gradient-curve-tail-2`).

## Outdated sentences in an earlier paper (not changed)
`paper/gradient-curve-tail/main.tex` (version 2): line 140 ("We do not know its order, and Question 12.2 remains open") and Section "The remaining gap", from line 1022 (line 1028: "What is missing is a superlinear lower bound"; line 1034: the order R^{3/2+o(1)} is called heuristic).
