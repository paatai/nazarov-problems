Curated by Paata Ivanisvili

# Forward audit 17: N140, N143, N146, N148, N152, N155, N163

Started 15:26 PT, 22 December 2026. First version 15:44 PT, final version 15:46 PT. The doubt on N148 was sent to the coordinator at 15:37 PT.

"Own work": none of the seven problems. The printed source was read for N143, N146, N148, N152, N155 and N163 (arXiv versions, passage of the question and its surroundings). The source of N140 (journal only) was not available to me; its quotation was compared with the text by the first hostile audit. Exact old and new texts for all changes: `/tmp/coord/forward/17.md` (every old text occurs once; the new sheet texts were compiled in copies: no error, no overfull line).

| problem | verdict | question fully answered? | audit / blind files (`targets/…`) | own attack | text changes |
|---|---|---|---|---|---|
| N140 | **KEEP** | yes, for every Bessel system and all `a_j` | `hinf-large/`: `audit_hostile.md`, `audit_hostile_B.md`; `blind_reconstruction.md`, `blind_reconstruction_B.md` (both level 1) | a priori estimate behind the power 2 read; lower bound (7) derived again; test `β = 1` | none |
| N143 | **KEEP, TEXT** | yes, under the two normalizations that are named; the source fixes none | `bang-degree/`: `audit_hostile_A.md`; `blind_reconstruction_A.md` (level 1, claims B8, B9) | both formulas and both asymptotics derived again | credit for the upper bound; one contradictory sentence |
| N146 | **KEEP, TEXT** | yes, for logarithmic potentials; the literal text allows more | `mini-observations/`: `audit_hostile.md`, `audit_hostile_N146.md`, `audit_hostile_N146_S.md`; `blind_reconstruction.md`, `…_N146.md`, `…_N146_S.md` (level 1) | 34995 random tests, extremal family with 700 digits | the restriction to potentials must be explained |
| N148 | **DOUBT** (label, not theorems) | first request yes; second request ("sharp form") for regular sequences, and for all sequences only among bounds that depend on `S(Λ)` alone | `beurling-constructive/`, `beurling-sharp/`: `audit_hostile_A.md`, `blind_reconstruction_A.md` in both (level 1) | all proofs (Theorems 1–4) read: correct | variant A or B, see below |
| N152 | **KEEP** | yes, both questions, all `2 ≤ p < ∞`, `m, n ≥ 2` | `respectable-interior/`: `audit_hostile.md`; `blind_reconstruction.md` (level 1) | invariance, decoupling and the case `p = 2` checked | none |
| N155 | **KEEP** | yes; for `p ≠ 1` with the corrected right-hand side | `bernstein-extremal-structure/`: `audit_hostile_A.md`; `blind_reconstruction_A.md` (level 1) | own program for seven values of `p` | none |
| N163 | **KEEP** | yes, every supercritical pair | `schwartz-interpolation/`: `audit_hostile_1.md`, `audit_hostile_2.md`; `blind_reconstruction_L2.md` (level 2; level 1 was inconclusive, and this is said everywhere) | main chain of the proof read | none |

The main theorems were not changed after the checks. One addition was made later, with the same proof: N143 (2) for every compact `G` that contains the neighbourhood.

## N140
- The definition of "large" (every positive `a_j` with `Σa_j² = 1`, every Bessel system with a lower bound for the norms) is covered completely, with the disc algebra in addition.
- Read: the estimate that gives the power `β^{-2}` (weak-`L²` tails of the minimizers). The orthogonality `⟨g,H⟩ = ⟨f,H⟩`, the bound for `‖1−O‖₂` and the final quadratic inequality are correct.
- The lower bound (7) was derived again: `n = ⌊3/(2β²)⌋` equally spaced directions in the plane form a tight frame, some direction is within `π/(2n)` of the orthogonal one, so `‖F‖_∞ ≥ √2·n/π`. Correct. The better upper constant 7.70 is outside the verified record; the sheet says so.
- *Optional remark:* for `ψ_0 = β`, `ψ_1 = βz`, `a_0² = 2/3`, `a_1² = 1/3` one needs `‖F‖_∞ ≥ (2/√3)/β`, because `|F̂(1)| ≤ M−|F̂(0)|²/M`. So 1.144 can be replaced by 1.1547. The printed bound is correct.

## N143
- Quotation correct. The next two sentences of the source (operations, changes of variable) are N144 and N145.
- (1) follows from V. A. Markov's inequality in three lines; `Λ = 2 arcsinh(√r)·d + O(log d)` and the exponent `e^e` are confirmed. (2) follows from `Σ_{b<j≤N} 1/j` and is correct.
- The upper bound in (2) is what the source asks for in the analytic case. It is known: J. Martin (2022), formula (5.21), read by me: `𝔫 ≤ (1−log t)e^{Ar}`. The sheet and the field `status_refs` give the credit, `our_status` does not. So the label rests on (1) and on the lower bound in (2). After N148 this is the weakest "solved" of my list.
- The sheet says "This is why the problem is not counted as open or solved". This contradicts the label; only the literature status is meant.

## N146
- The quotation omits the first sentence of the source: a generalization "for the logarithmic potentials of probability measures". This sentence justifies the reading of the sheet.
- Read literally, the text allows a harmonic summand. Then only the trivial bound `|E|` holds (`u = Re p`, `p` a polynomial close to a step function). The paper of the project says this, the sheet does not. One sentence is missing.
- Attack: 34995 random potentials with up to six atoms, no violation of item (5). For the extremal family the quotient `|{u ≤ −cδ}|/(|E|^c log^{-2(1−c)}(1/|E|))` stays between 0.6 and 1.3 for `m` from 0.1 to 0.003 and `c = 0.2, 0.5, 0.8`: the order is right.

## N148
- *Reason for the doubt.* The source asks for a constructive proof (done, for all sequences) and for the quantitative version "in a sharp form". By the sheet itself, two-sided bounds for irregular sequences and small level sets are not claimed, and the rate in Theorem 4 is not claimed to be sharp. Very lacunary sequences are the subject of the source paper (its Theorem A), and for regular sequences the upper bound was known in substance. With the README definition of "partial" ("the question itself is still open") the second request is open. The hostile audit says: with a strict reading PARTLY SOLVED.
- *Remedy (variant A, recommended).* `beurling-sharp/audit_hostile_A.md`, Section 6, contains a better rate (S1) and an example (S2) for very lacunary sequences, not on the sheet because they had one check only. I checked both: valid (Appendix). With them the quantitative form is two-sided for regular sequences and, as iterated exponentials of the same height, for very lacunary ones. Then "solved in the stated sense" can be defended. There is no blind reconstruction of S1, S2, and this must be said.
- *Otherwise (variant B):* `partial`. Addition R in the Appendix would settle most of the "sharp rate in Theorem 4"; it needs a second reader (half a page).
- *In both cases:* the short title shows no restriction, and "in the natural normalization" in `our_status` hides the unit of length `h = min(1, εs/(4N))`; without it the inequality is false (for `|{|f| ≤ e^{-s}}|` much larger than `h`).

## N152
- Both questions of the closing remark are answered: weird functions are dense, and `diag(z̄, 0)` is not an interior point.
- Checked: `V_r` preserves `H^p` and the norms of Hankel operators, because `1/p+1/q = 1/2`; for `p = 2` (`q = ∞`) too. The cross terms vanish because Hankel operators with symbols in `L^p`, `p < ∞`, are compact. The strict inequality for the weird summand survives in the limit.
- The existence of a weird function for every `p` is Theorem 5.4 of the source, which I read; the extension by zeros keeps both sides.

## N155
- The source prints `x` on the right of (7.6) and (7.7), but `λ^p` in (7.5). For `p = 1` the printed conjecture is proved. For `p ≠ 1` the printed equation is impossible (imaginary part of (7.1) on the axis), and the sheet, `our_status` and the README say this at the first place. The corrected equation is forced, not chosen.
- Own program (best polynomials of degree 32 in 60 digits; `p = 0.3, 1, 1.9, 2.1, 3, 5, 7.5`): `v` increases from 0 to `π` in all cases, and the first alternation points lie in the intervals `[(j−1)π, jπ]` with increasing gaps.
- The explicit solution, which the source wanted but did not conjecture, is listed as open.

## N163
- The question (one sentence of the source, p. 8) is answered for all supercritical pairs, with functions that do not depend on `s`; Conjecture 4.5 of Cassese and Ramos was read and is the statement that is proved.
- Read: the frame bound for convex weights (Lemma A), the phase-space cut-off (Lemma B), the two-level estimate and the step to property (DN). No gap found; all constants depend on the weight only through its growth exponent.

## Appendix: second reading of S1 and S2 (N148)
Notation and Theorem 2 as on the sheet; `m = |L_ℓ(f)|`, `m′ = |L_{ℓ′}(f)|`.
- **S1** (`log(1/m′) ≥ (β/(24e))·min(n′/n, 1/m)` under the hypotheses of Theorem 4, `c ≤ 1/(64e)`): **VALID.** With `s = max(ℓ, 8en′m)`: `8en′m ≤ βn′/8 ≤ ℓ′/8`, so `5 ≤ s ≤ ℓ′/8 ≤ n′/4` and `h = s/(4n′) ∈ [2em, 1/16]`. Hence `m ≤ h/4`, `2m/h ≤ 1/e`, `m′ ≤ 2he^{-p} ≤ e^{-p}`, and `p ≥ ℓ′/(3s)` because `s ≥ 5`, `ℓ′ ≥ 8s` (smallest quotient 1.04). Finally `ℓ′/s ≥ min(βn′/(2n), β/(8em))`.
- **S2** (the example): **VALID.** Lemma T: the Fejér kernel with `K(0) = 1` of degree `M = ⌈5/ρ⌉ ≤ 6/ρ` satisfies `1−K ≤ M²x²/2` and `K ≤ π²/25 < 1/2` for `|x| ≥ ρ`; Hoeffding's inequality with deviation `d+1/2` gives `1−T ≤ e^{-d/2}`; `T ≤ 2^{4d−1}(1−K)^d ≤ (17|x|/ρ)^{2d}`; the degree is at most `24d/ρ`. Product: `d_{j+1} ≥ 3βn_j−1 ≥ 2βn_j+4`; `|f_{j+1}−f_j| ≤ e^{-βn_j−2}` on the whole circle; the sum of the errors is at most `0.14e^{-βn_j}`; `F(π) ≥ 0.99`; `d_j ≥ ρ_{j−1}n_j/96`, hence the factor 68. All inequalities were also confirmed numerically for `j ≤ 2` and four pairs `(β, n_1)`.

**Own addition R (author: this audit; one reader only, so not for the sheet before somebody else has checked it).** It shows that the rate for two very different degrees is sharp up to constants, except in a small window. Let `ℓ ≥ βn`, `R = n′/n`.
- **R1.** Under the hypotheses of Theorem 4, if `16Rm ≤ β`, then `log(1/m′) ≥ (βR/6)·log(β/(8Rm))`. *Proof.* Theorem 2 with `s = ℓ`, `Λ = ℓ′`, `N = n′`, `ε = 1`: `h = ℓ/(4n′) ≤ 1/16`, `2m/h = 8n′m/ℓ ≤ 8Rm/β ≤ 1/2`, `p ≥ ℓ′/(3ℓ) ≥ βR/6`, `2h < 1`. ∎
- **R2.** There is an absolute `C`: let `0 < β ≤ 1`, `βn ≥ 5`, `1 ≤ d ≤ n/48`, `ρ = (1/17)exp(−(βn+2)/(2d))`, `n′ ≥ max(2n, 144βn/ρ)`. There is an even `f ∈ 𝒯_{n′}` with `‖f‖ = 1`, `E_n(f) ≤ e^{-βn}`, such that for `ℓ = βn`, `ℓ′ = βn′`: `2ρ ≤ m ≤ Cρ` and `log(1/m′) ≤ C(β/m+log(1/m)+1)`.
  *Proof.* `f = T_1T_2/‖T_1T_2‖` with the functions of Lemma T for `(1, d)` and `(ρ, d_2)`, `d_2 = ⌊ρn′/48⌋ ≥ 3βn−1 ≥ 2βn+4`. The degree is at most `n/2+n′/2`. `T_1(π) = 1` and `T_2(π) ≥ 1−e^{-7}`, so the norm is at least 0.999. `|T_1T_2−T_1| ≤ e^{-βn−2}` everywhere, as in S2; so `E_n(f) ≤ e^{-βn}`, and `m ≥ 2ρ`. For `|x| ≤ ρ_2 = (ρ/17)exp(−(βn′+2)/(2d_2))` we have `f ≤ e^{-βn′}`, and `(βn′+2)/(2d_2) ≤ 68β/ρ`; so `log(1/m′) ≤ log(17/(2ρ))+68β/ρ`. *Upper bound for `m`:* the kernel of degree 5 satisfies `q = 1−K ≥ cx²` on `[−π,π]`, `c ≤ 1/(4π²)`. If `q ≤ 1/4`, then `T_1 ≥ C(4d−1,d)q^d(1−q)^{3d−1} ≥ (3·27/64)^d q^d ≥ q^d`; `T_1` increases with `q`; so `T_1 ≥ (cx²)^d` always. For `|x| ≥ ρ`, `T_2 ≥ 0.99`; so `f(x) ≤ e^{-βn}` implies `(cx²)^d ≤ 1.02e^{-βn}`, that is `|x| ≤ C′e^{-βn/(2d)} ≤ 17eC′ρ`. ∎ (Numerical check for four cases: `m/ρ` between 8 and 16, `log(1/m′)/(β/m+log(1/m))` between 87 and 361.)
- *Consequence for fixed `β` and `η ∈ (0,1)`, `m` small.* If `R ≤ m^{-1+η}`, the smallest possible `log(1/m′)` has the exact order `R·log(1/m)` (R1; example `cos^{2k}(x/2)`). If `R ≥ C/m`, it has the exact order `1/m` (S1; R2). In between S1 and the example `cos^{2k}(x/2)` differ by at most a factor of order `log(1/m)`. So the "sharp rate in Theorem 4", the first item under "What remains", would be settled up to this factor. This would be the best support for the label.
