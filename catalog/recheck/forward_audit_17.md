Curated by Paata Ivanisvili

# Forward audit 17: N140, N143, N146, N148, N152, N155, N163

Started 15:26 PT, 22 December 2026. @STATE@

"Own work": none of the seven problems. The printed source was read for N143, N146, N148, N152, N155 and N163 (arXiv versions, passage of the question and its surroundings). The source of N140 (journal only) was not available to me; its quotation was compared with the text by the first hostile audit. Exact old and new texts for all changes: `/tmp/coord/forward/17.md` (every old text occurs once; the new sheet texts were compiled in copies: no error, no overfull line).

| problem | verdict | question fully answered? | audit / blind files (`targets/…`) | own attack | text changes |
|---|---|---|---|---|---|
| N140 | **KEEP** | yes, for every Bessel system and all `a_j` | `hinf-large/`: `audit_hostile.md`, `audit_hostile_B.md`; `blind_reconstruction.md`, `blind_reconstruction_B.md` (both level 1) | a priori estimate behind the power 2 read; test `β = 1` | none |
| N143 | **KEEP, TEXT** | yes, under the two normalizations that are named; the source fixes none | `bang-degree/`: `audit_hostile_A.md`; `blind_reconstruction_A.md` (level 1, claims B8, B9) | both formulas and both asymptotics derived again | credit for the upper bound; one contradictory sentence |
| N146 | **KEEP, TEXT** | yes, for logarithmic potentials; the literal text allows more | `mini-observations/`: `audit_hostile.md`, `audit_hostile_N146.md`, `audit_hostile_N146_S.md`; `blind_reconstruction.md`, `…_N146.md`, `…_N146_S.md` (level 1) | 34995 random tests, extremal family with 700 digits | the restriction to potentials must be explained |
| N148 | **DOUBT** (label, not theorems) | first request yes; second request ("sharp form") only for regular sequences | `beurling-constructive/`, `beurling-sharp/`: `audit_hostile_A.md`, `blind_reconstruction_A.md` in both (level 1) | proofs of Theorems 1 and 2 read line by line: correct | variant A or B, see below |
| N152 | **KEEP** | yes, both questions, all `2 ≤ p < ∞`, `m, n ≥ 2` | `respectable-interior/`: `audit_hostile.md`; `blind_reconstruction.md` (level 1) | invariance, decoupling and the case `p = 2` checked | none |
| N155 | **KEEP** | yes; for `p ≠ 1` with the corrected right-hand side | `bernstein-extremal-structure/`: `audit_hostile_A.md`; `blind_reconstruction_A.md` (level 1) | own program for seven values of `p` | none |
| N163 | **KEEP** | yes, every supercritical pair | `schwartz-interpolation/`: `audit_hostile_1.md`, `audit_hostile_2.md`; `blind_reconstruction_L2.md` (level 2; level 1 was inconclusive, and this is said everywhere) | main chain of the proof read | none |

In no case was the main theorem changed after the checks.

## N140
- The definition of "large" (every positive `a_j` with `Σa_j² = 1`, every Bessel system with a lower bound for the norms) is covered completely, with the disc algebra in addition.
- Read: the estimate that gives the power `β^{-2}` (weak-`L²` tails of the minimizers). The orthogonality `⟨g,H⟩ = ⟨f,H⟩`, the bound for `‖1−O‖₂` and the final quadratic inequality are correct.
- The better constant 7.70 is outside the verified record; the sheet says so.
- *Optional remark:* for `ψ_0 = β`, `ψ_1 = βz`, `a_0² = 2/3`, `a_1² = 1/3` one needs `‖F‖_∞ ≥ (2/√3)/β`, because `|F̂(1)| ≤ M−|F̂(0)|²/M`. So 1.144 can be replaced by 1.1547. The printed bound is correct.

## N143
- Quotation correct. The next two sentences of the source (operations, changes of variable) are N144 and N145.
- (1) follows from V. A. Markov's inequality in three lines; `Λ = 2 arcsinh(√r)·d + O(log d)` and the exponent `e^e` are confirmed. (2) follows from `Σ_{b<j≤N} 1/j` and is correct.
- The upper bound in (2) is what the source asks for in the analytic case. It is known: J. Martin (2022), formula (5.21), read by me: `𝔫 ≤ (1−log t)e^{Ar}`. The sheet gives the credit, `our_status` does not. So the label rests on (1) and on the lower bound in (2). After N148 this is the weakest "solved" of my list.
- The sheet says "This is why the problem is not counted as open or solved". This contradicts the label; only the literature status is meant.

## N146
- The quotation omits the first sentence of the source: a generalization "for the logarithmic potentials of probability measures". This sentence justifies the reading of the sheet.
- Read literally, the text allows a harmonic summand. Then only the trivial bound `|E|` holds (`u = Re p`, `p` a polynomial close to a step function). The paper of the project says this, the sheet does not. One sentence is missing.
- Attack: 34995 random potentials with up to six atoms, no violation of item (5). For the extremal family the quotient `|{u ≤ −cδ}|/(|E|^c log^{-2(1−c)}(1/|E|))` stays between 0.6 and 1.3 for `m` from 0.1 to 0.003 and `c = 0.2, 0.5, 0.8`: the order is right.

## N148
- *Reason for the doubt.* The source asks for a constructive proof (done, for all sequences) and for the quantitative version "in a sharp form". By the sheet itself, two-sided bounds for irregular sequences and small level sets are not claimed, and the rate in Theorem 4 is not claimed to be sharp. Very lacunary sequences are the subject of the source paper (its Theorem A), and for regular sequences the upper bound was known in substance. With the README definition of "partial" ("the question itself is still open") the second request is open. The hostile audit says: with a strict reading PARTLY SOLVED.
- *Remedy (variant A, recommended).* `beurling-sharp/audit_hostile_A.md`, Section 6, contains a better rate (S1) and an example (S2) for very lacunary sequences, not on the sheet because they had one check only. I checked both: valid (Appendix). With them the quantitative form is two-sided for regular sequences and, as iterated exponentials of the same height, for very lacunary ones. Then "solved in the stated sense" can be defended. There is no blind reconstruction of S1, S2, and this must be said.
- *Otherwise (variant B):* `partial`.
- *In both cases:* the short title shows no restriction, and "in the natural normalization" in `our_status` hides the unit of length `h = min(1, εs/(4N))`; without it the inequality is false (for `|{|f| ≤ e^{-s}}|` much larger than `h`).

## N152
- Both questions of the closing remark are answered: weird functions are dense, and `diag(z̄, 0)` is not an interior point.
- Checked: `V_r` preserves `H^p` and the norms of Hankel operators, because `1/p+1/q = 1/2`; for `p = 2` (`q = ∞`) too. The cross terms vanish because Hankel operators with symbols in `L^p`, `p < ∞`, are compact. The strict inequality for the weird summand survives in the limit.
- The existence of a weird function for every `p` is Theorem 5.4 of the source, which I read; the extension by zeros keeps both sides.

## N155
- The source prints `x` on the right of (7.6) and (7.7), but `λ^p` in (7.5). For `p = 1` the printed conjecture is proved. For `p ≠ 1` the printed equation is impossible (imaginary part of (7.1) on the axis), and the sheet, `our_status` and the README say this at the first place. The corrected equation is forced, not chosen.
- Own program (best polynomials of degree 32 in 60 digits; `p = 0.3, 1, 1.9, 2.1, 3, 5, 7.5`): `v` increases from 0 to `π` in all cases, and the first alternation points are as claimed.
- The explicit solution, which the source wanted but did not conjecture, is listed as open.

## N163
- The question (one sentence of the source, p. 8) is answered for all supercritical pairs, with functions that do not depend on `s`; Conjecture 4.5 of Cassese and Ramos was read and is the statement that is proved.
- Read: the frame bound for convex weights (Lemma A), the phase-space cut-off (Lemma B), the two-level estimate and the step to property (DN). No gap found; all constants depend on the weight only through its growth exponent.

## Appendix: second reading of S1 and S2 (N148)
Notation and Theorem 2 as on the sheet; `m = |L_ℓ(f)|`, `m′ = |L_{ℓ′}(f)|`.
- **S1** (`log(1/m′) ≥ (β/(24e))·min(n′/n, 1/m)` under the hypotheses of Theorem 4, `c ≤ 1/(64e)`): **VALID.** With `s = max(ℓ, 8en′m)`: `8en′m ≤ βn′/8 ≤ ℓ′/8`, so `5 ≤ s ≤ ℓ′/8 ≤ n′/4` and `h = s/(4n′) ∈ [2em, 1/16]`. Hence `m ≤ h/4`, `2m/h ≤ 1/e`, `m′ ≤ 2he^{-p} ≤ e^{-p}`, and `p ≥ ℓ′/(3s)` because `s ≥ 5`, `ℓ′ ≥ 8s` (smallest quotient 1.04). Finally `ℓ′/s ≥ min(βn′/(2n), β/(8em))`.
- **S2** (the example): **VALID.** Lemma T: the Fejér kernel with `K(0) = 1` of degree `M = ⌈5/ρ⌉ ≤ 6/ρ` satisfies `1−K ≤ M²x²/2` and `K ≤ π²/25 < 1/2` for `|x| ≥ ρ`; Hoeffding's inequality with deviation `d+1/2` gives `1−T ≤ e^{-d/2}`; `T ≤ 2^{4d−1}(1−K)^d ≤ (17|x|/ρ)^{2d}`; the degree is at most `24d/ρ`. Product: `d_{j+1} ≥ 3βn_j−1 ≥ 2βn_j+4`; `|f_{j+1}−f_j| ≤ e^{-βn_j−2}` on the whole circle; the sum of the errors is at most `0.14e^{-βn_j}`; `F(π) ≥ 0.99`; `d_j ≥ ρ_{j−1}n_j/96`, hence the factor 68. All inequalities were also confirmed numerically for `j ≤ 2` and four pairs `(β, n_1)`.
- *Own remark, one reader only, not for the sheet before somebody else has checked it.* (R1) If `ℓ ≥ βn`, `R = n′/n` and `16Rm ≤ β`, then Theorem 2 with `s = ℓ` gives `log(1/m′) ≥ (βR/6)·log(β/(8Rm))`. (R2) If in S2 with two factors `d_1` is any integer in `[1, n/48]`, then `m ≤ Cρ_1` (because `T_1 ≥ (cx²)^{d_1}`) and `log(1/m′) ≤ C(β/m+log(1/m))`. So for fixed `β` the rate in Theorem A of the source is known up to a constant factor if `n′/n ≤ m^{-1+η}` (R1 and `f = cos^{2k}(x/2)`) and if `n′/n ≥ C/m` (S1 and R2); in between the two bounds differ by at most a factor of order `log(1/m)`. If this is confirmed, the item "sharp rate in Theorem 4" under "What remains" is settled up to this factor.
