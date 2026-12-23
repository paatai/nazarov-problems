Curated by Paata Ivanisvili

# Hostile audit B of N064: the sharper bound (target `gradient-curve-tail-2`)

Audited text: Theorem 1⁺ of `blind_reconstruction_A.md`, **Part I (Sections 0–5) only**. I read the version with md5 59a70b905c8e9c723769ef5dc8149843; in the version of 22:46 PT (md5 440cb4c468eb52df7f61388f9450aec4) Part I is the same up to one added remark, and there is a new Part II (Sections 7–11, exponent 3/2), which this audit does **not** cover. The claim: **P{ℓ_z > R} ≤ exp(−cR^{4/3}(log R)^{−1/3}) for all z ∈ ℂ and R ≥ R_0.** The proof was found by the blind reader; it is not the constructor's proof. I had audited the constructor's proof before (`audit_hostile_A.md`). Audit of 21 December 2026, 22:40–22:50 PT. Script: `code_audit_A/sharper_check.py`.

## Verdict
**VALID. No gap, no fix required.** The bound contains Theorem 1 of `constructor_A.md` ((log R)³ in the denominator) and Theorem 1⁺ of `constructor_A2.md` (one logarithm). The form with (log R)^{−1/3} can go on the sheet. (Note of 23:10 PT: it did not, because the exponent 3/2 was proved in the meantime; see `../gradient-curve-tail-3/AUDIT.md`.)

## The structure, and where the gain comes from
L = log R, K = R^{2/3}L^{1/3}, s = R^{−1/2}. Above the level U = −K the travel time pays: cost R²/(4K). Below it, the curve either stays in a disc of radius 2s about a point of a grid (impossible, by a length bound) or contains a connected set of diameter ≥ s in such a disc (cost K²/(16L)). The gain against the constructor's proof comes from working at the scale s of the deep set itself: the Bernstein–Walsh inequality loses only the factor 16 per degree, so the depth K is not divided by log R. The proof needs neither Theorem 1.4 of Nazarov–Sodin–Volberg, nor a polynomial approximation, nor a lower bound for the distance between zeros.

## Step by step
**Section 1.** U(0) = log|ζ_0|, so P{U(0) > L} = e^{−R²}. P{τ_0 > R²/(8K)} = e^{−R²/(4K)} = exp(−¼R^{4/3}L^{−1/3}). Off these events length(Γ¹) ≤ (R²/(8K)·2K)^{1/2} = R/2. The case U(0) ≤ −K is treated (σ = 0). The starting point b of the low part satisfies |b| ≤ length(Γ¹) ≤ R/2. Correct. This is why no bound for the displacement of the whole curve is needed.

**Section 2.** #Λ ≤ CR³ and |b−λ| ≤ s/√2. In Case B the sub-arc E is compact, connected, of diameter ≥ 2s−s/√2 > s, and U ≤ −K on E, also at b. The events E_3, E_4, E_5 are formed with the Taylor coefficients at a fixed λ, so only a union bound over the grid is used. No measurability problem.

**Lemma 1.** On E: |f| ≤ e^{−K+2s²}. Tail: for |z| ≤ 2s it is ≤ RΣ_{k>n}(4s)^k ≤ 2R·R^{−(n+1)/4} ≤ 2Re^{−2K}, because n ≥ 8K/L. Capacity ≥ s/4 (Ransford, Theorem 5.3.2), g_E ≤ log(4s)−log(s/4) = log 16 on D(0,2s), Bernstein–Walsh (Ransford, Theorem 5.5.7; number checked), maximum principle in the bounded components of ℂ∖E. n log 16+log 3 ≤ K/2 needs L ≥ 45 or so: this is one of the conditions in R_0. Cauchy on |z| = 2s: √k!(2s)^{−k} ≤ R^k ≤ e^{K/8} for k ≤ m = ⌊K/(8L)⌋ (here k ≤ R is used), so |ζ_k| ≤ e^{−3K/8}. P(E_4) ≤ e^{−(K/2)(m+1)} ≤ e^{−K²/(16L)}. Correct.

**4.1, the function H.** ∇U = ḡ, ∇|g|² = 2∂_{z̄}(gḡ) = 2(−ḡ+gḠ), det(a,b) = Im(āb), so J = 2Im(g²Ḡ) and H = ½|f|⁴J. H is real-analytic on ℂ (also at zeros of f, where it vanishes). Checked numerically against finite differences.

**Lemma 2.** Sard's theorem for U on ℂ∖𝒵; the minimum of |∇U| on {U = t}∩B̄ exists and is positive for regular t; an interior minimum lies on {H = 0}; boundary minima lie on ∂B̄. The area formula is applied to T = (Σ∪∂B̄)∖𝒵, where U is smooth and ∇U ≠ 0 at the relevant points. Length of ∂B̄ is 4πs. The end of γ at a zero of f causes no problem, since the range of U may be (−∞,t_1). Correct.

**Lemma 3.** For real t, H(c_i+te^{iθ}) = Im(A·conj B) = (AB*−A*B)/(2i), entire in t, equal to H(c_i) at t = 0 for every θ, and ≤ M_* for |t| ≤ 60s since |c_i|+60s = 80s ≤ 1. Jensen: log(60/22) = 1.003 ≥ 1. Angles: for x ∈ D(0,2s) the directions from c_1, c_2 deviate from the axes by at most arcsin(1/10), so |e·∇π_1|+|e·∇π_2| ≥ (1−4 sin(½arcsin(1/10)))/(22s) = 0.80/(22s) ≥ 1/(44s). Each ray carries at most N_i points of Σ; a segment of Σ on a ray is impossible, since h_θ(0) ≠ 0. 44·2arcsin(1/10) = 8.8 ≤ 10. Correct.

**Lemma 4.** H_f(c) = e^{2|c|²}H_{f_c}(0), and H(0) = √2 Im(ζ_1²ζ̄_0ζ̄_2), because f''(0) = √2ζ_2 and the term |ζ_1|⁴ is real. The three small-ball bounds add up to ≤ 3.2t^{1/4}. Correct; Monte Carlo agrees.

**Lemma 5.** Off E_3, M_* ≤ CR⁴. Off E_5, length ≤ 10s·2·2R^{4/3}+4πs = 40R^{5/6}+4πR^{−1/2} < R/2 for large R. P(E_5) ≤ 8exp(−R^{4/3}/4), which is smaller than the main term. Correct.

**Section 5.** The inclusion and the sum are correct; exp(−(1/16)R^{4/3}L^{−1/3}) dominates and absorbs CR³.

**Balance.** R²/(4K) = K²/(16L) gives K³ = 4R²L, so within this method the bound R^{4/3}(log R)^{−1/3} is optimal up to the constant. The factor 1/L in the depth cost is also present at scale 1, since sup_{|z|<1}|f| ≤ e^{−K} costs K²/log K.

## Special cases tried
U(0) ≤ −K; the curve ends inside the disc about λ; b close to ∂D(λ,s); several zeros of f in D(λ,2s) (Lemma 2 does not mind); H ≡ 0 (excluded by H(c_i) ≠ 0; for f = z^k one has H ≡ 0, and radial curves); E inside a bounded component of its own complement (maximum principle).

## Numerics
(a) H = ½|f|⁴J: agreement with finite differences; (b) P{|H(0)| ≤ t} ≤ 4t^{1/4} for t = 10⁻¹,…,10⁻⁶ (4·10⁶ samples), with a large margin; (c), (d) for 40 random f and s = 1/80 the length of Σ and the longest arc are far below the bounds of Lemmas 3 and 2; (e) extremal growth for a segment of length s in D(0,2s): 13.3–13.9 per degree, below 16.

## Novelty and credit
As in `audit_hostile_A.md`: no bound for P{ℓ_z > R} in the literature. Credit: the comparison with the curve of minimal |∇U| on level lines is the talweg method of D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50. The bound for the length of a real-analytic zero set by Jensen's formula on lines through a point is standard (as in the work on nodal sets of eigenfunctions since Donnelly–Fefferman, 1988).

## Wording I accept
"There are absolute constants c > 0 and R_0 such that P{ℓ_z > R} ≤ exp(−cR^{4/3}(log R)^{−1/3}) for R ≥ R_0. So Λ(R)/R → ∞, and cR^{4/3}(log R)^{−1/3} ≤ Λ(R) ≤ CR^{3/2}(log R)^{1/4} for large R. The exact order of Λ(R) is open."
