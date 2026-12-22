Curated by Paata Ivanisvili

# Hostile audit of the sharp bound for N064 (constructor's proof, target `gradient-curve-tail-3`)

Audited file: `constructor_A_sharp.md`, md5 56709cb0397b53fc9f67c06cf9056f55 (checked before and after the reading). Read completely, every step recomputed; then a second pass through all lemmas with the questions of Section 3. Also read: `constructor_A.md` (quoted as [A]), the source [NSV] (arXiv v3; Section 12.2, Theorems 1.2–1.5), D. Khavinson, G. Neumann, arXiv:math/0401188v2 (complete), the proof of Theorem D in `paper/gradient-curve-tail/main.tex` (complete), Beurling's projection theorem in two sets of lecture notes that follow Garnett–Marshall. The second proof (`exact_order_B.md`) has its own report. The two `cross_check_*` files were not opened before this verdict. Script and output: `code_audit_A/sharp_check.py`, `sharp_check.log`.

## 1. Verdict
| Claim | Verdict |
|---|---|
| Lemma 1 (good event), Lemma 2 (length in a disc of radius t) | VALID (F1: domain of the centres) |
| Lemmas 3–7 (slow part: harmonic measure, zero-free discs, regularity, ridge, single passes) | VALID |
| Lemma 8 (number of passes, by the theorem of Khavinson and Neumann) | VALID |
| Lemmas 9, 10 (length in discs of radius ≤ √log R and larger) | VALID |
| Lemmas 11–13 (cost of a deep region of variable depth; comparison of U and V) | VALID |
| **Theorem 1:** P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}), R ≥ R_0 | **VALID** |
| **Corollary 2:** Λ(R) = −log P{ℓ_z > R} is of exact order R^{3/2}(log R)^{1/4} | **VALID** (lower bound for the probability: Theorem D of the paper, see Section 5) |
| Novelty | NEW AS FAR AS I CAN TELL |

**Overall: VALID. No mathematical gap; two fixes of wording.**

**Is the question answered as printed?** Yes, completely: Question 12.2 reads "Find the order of decay of the tails P{ℓ_z > R} as R → ∞", and Corollary 2 gives ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)}, φ(R) = R^{3/2}(log(R+1))^{1/4}, which is the form in which the source states its own Theorems 1.3 and 1.5.

## 2. Fixes
- **F1 (domain).** Lemma 2 is stated for centres w ∈ D(0,R²+2), and "A bound for L", Lemmas 8 and 9 for centres in D(0,R²+1). They are used for centres in D(0,2R²): in Lemma 10 (third line), in Lemma 13 (centres at zeros) and in the iteration of Lemma 9 (centres up to 2s from z_0). State them for D(0,3R²). The proofs do not change: they use only (E3) and (E4), which hold on D(0,R³), and |w| ≤ R³.
- **F2 (reference).** The proof of Lemma 11 quotes a lemma of another target. Quote (F5) of [A] instead, which gives the same density bound (2/π)^{n'}.

## 3. The points I was asked to attack
**Uniformity in discs of radius √log R.** In Lemma 8, Step 1, everything is written in the variable υ = ζ/s on the fixed disc |υ| ≤ K+1, K absolute. There |g(sυ)| ≤ exp(2ℒ+¾(K+1)²ℒ) ≤ e^R, and log|g| ≥ −R³ at some |υ_1| ≤ 1. So |k'/k| ≤ CR³ on |υ| ≤ K/2, for every centre and every s ∈ [ℒ^{−40},ℒ^{1/2}]. The remainder CR³(4/K)^{N_h} is ≤ CR^{−21} because N_h ≥ 24ℒ/log(K/4). The size of f in the disc (a power of R with a huge exponent) does not enter the degree. Correct.

**Degree of the rational approximation.** Poles: n ≤ κ_3ℒ ≤ ℒ/400. Polynomial part of r_0: N_h ≤ ℒ/400+1. The perturbation c_*h has degree q ∈ {m,2m}, m = ⌈ℒ/200⌉ > N_h, so the polynomial part of r has degree exactly q and deg r ≤ n+2m ≤ 3m. The passes are counted in units of m, and the bound 5·3m−5 is of the same order: this is why no logarithm is lost. Correct.

**Theorem of Khavinson and Neumann.** Checked in the source: for relatively prime p, q and n = max(deg p, deg q) > 1, #{z ∈ ℂ : conj(r(z)) = z} ≤ 5n−5. There is no condition at infinity, and poles at infinity are allowed (their case 2); this is needed here. The solutions found in Lemma 8 come from a winding number ±1 on disjoint sets, so they are also stable under small changes of r, and the reduction to regular r is harmless.

**The boundary estimates of Lemma 8, Step 3.** Recomputed: e^{iα}(L(z)−z̄) = i(1+|L'|)y+O(2ε_1)+O(R^{0.003}y²) at z = x+ie^{iα}y. The first term is purely imaginary, so Re 𝒩 does not even get the term O(R^{−0.04})Y. Sizes: slowness 2R^{−0.1}, second derivative R^{0.003}Y² ≤ R^{−0.141}, perturbation between R^{−0.08} and R^{−0.0729}, Y ≤ R^{−0.072}. The four sides of ℛ go to the half-planes Im < 0, Re < 0, Im > 0, Re > 0. Correct. *Distinct solutions:* 2Y ≤ R^{−0.03}, and by Lemma 7 the parameters differ by ≤ 4Y, less than the distance 2R^{−0.02} of the trimmed intervals. Correct.

**The four phases (Step 2).** The danger is that the rotation of the ridge (α) cancels the phase of h. With q = m and q = 2m the changes of Ψ differ by m·|Δφ| ≥ 210/11 = 19.09 > 6π = 18.85, so one of them is ≥ 3π. The geometric claim |ζ^+−ζ^−| ≤ 11·s·max|Δφ| holds with 9.5 in place of 11. Correct.

**Slow and fast parts.** |F| ≤ M_1/ε_1 = R^{0.7}; two applications of the maximal inequality give |F_1| ≤ 4R^{0.8} and |[σ_a,σ_b]∖E_2| ≤ 13R^{0.92}. The bounds do not depend on the total length. E_1 is used where the harmonic measure of the slow set is needed (Lemma 3), E_2 to find a point of E_1 within R^{−0.119} of every parameter (4.1), E_3 to avoid |∇U| < R^{−3} and the immediate neighbourhood of zeros. In Lemma 9 the assumption σ_0 ∈ E_1 is justified by |E_2∖E_1| = 0. Correct.

**Lemma 3.** The projection theorem is needed for a point ζ ≠ 0, not only for the centre. The book has this form (Theorem III.9.2). It follows in three lines from g(−|z|,|w|) ≤ g(z,w) ≤ g(|z|,|w|) for the Green function of the disc. The harmonic measure of the slit and the density ϑ^{1/2}/(πu^{1/2}(u+ϑ)) are correct; the sum over dyadic v is bounded.

**Lemma 4.** The choice of a zero-free annulus among ≥ ℒ/(1500K_5)−1 annuli needs κ_3 < 1/(2000K_5); the final contradiction needs 4(1−ω) ≤ 10^{−4} (K_5 large), then (K_5/2+1)κ_3 ≤ 10^{−4}. Exponent: 2·10^{−4}−(1+ω)/2000 < 0. The order K_5, κ_3 is correct, and K does not depend on κ_3.

**Lemmas 6 and 7.** The cone |q| ≥ R^{−0.003}|p| is invariant and |q| grows like e^{1.9τ}, while |q| ≤ 2ε_1; so a curve that leaves the direction of the ridge would have length < R^{−0.09} up to the end of a parameter interval of length ≥ ½R^{−0.015}. Flux: Φ' = 2Δ and |Φ| ≤ R^{−0.036}Δ force Δ ≤ exp(−R^{0.015}) somewhere, but U drops by ≥ ϑ²/τ_0 ≥ R^{−2.04} between two passes. The argument does not depend on the directions of the two passes. Correct. This excludes multiple passes along one ridge, for example around the circle |z| = √n for f = z^n.

**Union bound over scales (Lemma 11).** Profiles p_w = ⌊ϱ(w)⌋ change by ≤ 2 between adjacent cells; for given n and T there are ≤ CR⁴Te^{7n} of them, and n ≤ 4T/(C_0ℒ). The probability for one profile is ≤ 2^ne^{−T/100}. So the entropy is negligible and the sum over T ≥ S_0/4 is ≤ R^Ce^{−S_0/900}. No dyadic decomposition and no loss. Correct.

**Lemmas 12 and 13 (loss at clusters of zeros).** Convexity of log max|g| in log radius gives a point |ζ_2| = ϱ/4 with log|g| ≥ b−Cϱ²; the Poisson–Jensen formula gives b−U(w) ≤ Cϱ²+Σlog(ϱ/2|a−w|). The integral of the logarithms over the curve is ≤ Cϱ(a)² for every zero, by the three ranges of Lemma 10; I recomputed each range. Vitali's lemma and ≤ 120ϱ² zeros in D(w,3ϱ(w)) finish the proof. The loss log M of [A], Lemma 4, disappears because U is averaged along the curve. Correct.

**Lemma 9.** Twelve steps s → 3K_8s/m; number (200m)^{12}, sum of the radii ≤ (600K_8)^{12}s. All scales stay ≥ ℒ^{−32} ≥ ℒ^{−40}. Points at distance ≥ sℒ^{−2} from the zeros: one graph per final disc. Other points: ≤ κ_3ℒ discs of radius sℒ^{−2} with length ≤ Csℒ^{−1} each. Correct.

**Balance.** Time R²/M = R^{3/2}ℒ^{1/4}; depth M·R·ℒ^{1/2} = R^{3/2}ℒ^{1/4} for M = R^{1/2}ℒ^{−1/4}. Correct.

## 4. The lemmas quoted from [A]
All of them are covered by my audit `audit_hostile_A.md` of 21 December 2026. (The present file, md5 bed636c5…, is the audited text with the time in the header changed and the errata appended.) They are used here with other parameters, which I checked again:
| Quoted | New use | Result |
|---|---|---|
| Lemmas 1, 2 (V, ϱ, zeros) | b = 2 log R instead of c_2M/log M | local statements under ρ* ≤ e^{2b}: valid for every b > 0 |
| Lemma 4 (depth) | b = 2 log R, M and M_1 | needs b ≤ c_1M only |
| Lemmas 5–7 (length in a unit disc) | discs of radius t ∈ [R^{−10},log R] | rescaled proof checked: ½\|ζ\|² becomes ½t²\|ζ\|², degree ≤ 6δ, δ ≤ 3R³, κ ≥ R^{−13}, error CR^{−60}δ³R^{13} |
| Lemmas 8, 9, Section 8 (Case 2) | M_1 = R^{3/5}, length > R/8 | probability ≤ exp(−cR^{1.6}/(log R)²) ≤ exp(−R^{1.55}) |
| Lemma 10 (good event) | (E3) with e^{2b} = R⁴ | CR⁶exp(−R⁴/4) |

## 5. Theorem D (lower bound for the probability)
Since "solved" rests on it, I read its complete proof. Recomputed: flux lemma (Jacobian e^{−2τ}⟨X,t⟩, crossing time ≤ 3(s_b−s_a)/v), the exact identity at the osculating circle (recomputed), the drift 0.94v–1.06v of the model, the pinned remainder, the cost (√g/π)L^{3/2}, and the constant 4(6+1/π) = 25.27. Spot check of the parameters at L = 10^{12} and of the final ratio at R = 5·10^{11} (25.435): they agree with the paper. The numerical conditions (C1)–(C13) for all L and the constants in the lemma on the pinned remainder were not recomputed one by one; two paper audits covered them. Correct.

## 6. Numerics (evidence only)
Fixed points of random rational functions of degree 2, 3, 4: at most 5, 8, 9 (bounds 5, 10, 15), attracting at most 2, 3, 3 (bounds 2, 4, 6). Formula (3.5): error 10^{−9}. Rows of zeros at distance b: |∇U| on the ridge between them is 4be^{−b²} to three digits for b ≥ 2; so slowness R^{−c} does force distances of order √log R. Solutions near a slow ridge: in the three cases with a nonzero prediction (at least 2, 6, 2) I found 4, 6, 14. The constant of Step 2: 0.15 against the required 1/11.

## 7. Novelty and credit
Searches of 22 December 2026 (web; four queries of the DOI registry) and those of 6 and 21 December: no result on ℓ_z. Known: P{τ_z > t} = e^{−2t}; the length and area estimate of [NSV], Section 8; the theorem of Khavinson–Neumann (after Khavinson–Świątek); the method of D'Acunto–Kurdyka in Lemma 2. New as far as I can tell: Theorem 1, the use of the theorem on gravitational lenses to count passes, Lemmas 7, 11 and 13.

## 8. Accepted wording
"There are absolute constants C, c > 0 such that, with φ(R) = R^{3/2}(log(R+1))^{1/4}, ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)} for all R ≥ 1 and z ∈ ℂ. This answers Question 12.2." Status: **solved**. Not claimed: the limit of −log P{ℓ_z > R}/φ(R), and explicit constants in the upper bound. The proof sketch in Section 13 of the file is correct.

## 9. Addendum (22 December 2026, 00:41 PT, after the verdict)
I have now read `cross_check_of_A_sharp.md` (by the author of the second proof): the same verdict, VALID. I accept three of its remarks as fixes of wording:
- **F3 (regular r).** In the paper of Khavinson and Neumann the last step, from regular to arbitrary r, is short, and a solution of index 0 can disappear under a small change of r. The solutions in Lemma 8 have index ±1. So say: "replace r by r−c with a small c for which r−c is regular (almost every c); the solutions persist". Then only the regular case of the theorem is used.
- **F4 (dependence).** The header of the file names Lemmas 1, 2, 4, 8, 9 and Section 8 of [A]. Lemmas 3, 5, 6, 7 and 10 enter indirectly. All of them are covered by my audit (Section 4).
- **F5 (projection theorem).** Second source: D. Betsakos, Rocky Mountain J. Math. 31 (2001), Theorem 2.1 (quoted from the cross-check, not opened by me), or the short proof.
