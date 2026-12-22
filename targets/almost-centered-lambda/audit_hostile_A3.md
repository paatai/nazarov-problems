Curated by Paata Ivanisvili

# Hostile audit A3 — N029, question (a): a gain of the almost centred maximal operators that does not depend on the dimension

22 December 2026; first version 04:45 PT, verdict 04:57 PT, credits (Section 5) and the description of tests and searches corrected 05:05 PT; the verdicts are unchanged. Audited: `constructor_A3.md` (md5 7cc8df6bdaf0d8855328c33da5640236), with `blind_statements_A3.md` (md5 1e7e5d3dc6c18f9e87b5fd43e2959bc5) and `MAIN_READY_A3.txt`. No `blind_reconstruction_*` file was opened before this verdict. Tests: `code_audit_A3/`.

Notation of the file: M_λ is the almost centred maximal operator of a symmetric convex body K ⊂ ℝⁿ, f ≥ 0, g = M_λf − f, P_τ = e^{τΔ/2}, u = P_τf, b = √τ∇u, 𝔇_p(f) = ∫∫|b|^p dx dτ/τ, K normalized so that the uniform law μ on K has covariance I.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Tools (T1)–(T6): constants depend on p only, not on n, K | **VALID** |
| Proposition A: 𝔇_p(f) ≤ C_pλ^{−2}‖g‖_p‖f‖_p^{p−1}, 4 ≤ p < ∞ | **VALID** |
| Proposition B: (p/(p−1))^{1/p}‖f‖_p ≤ ‖M₀f‖_p + C_p𝔇_p(f)^{1/p}, 4 ≤ p < ∞ | **VALID** |
| Theorem 2: ‖M_λf − f‖_p ≥ c_pλ²‖f‖_p, 4 ≤ p < ∞, all n, K, λ ∈ (0,1] | **VALID** |
| Theorem 1: ‖M_λf‖_p^p ≥ (1 + c_pλ^{2max(p,4)})‖f‖_p^p, 1 < p < ∞, all n, K, λ ∈ (0,1] | **VALID** |
| "For fixed λ and p the order of ε*(n,p,λ) in n is 1, for every K" | **VALID** (upper bound: item (ix) of the sheet) |

No gap and no mathematical fix. The fixes in Section 5 concern credits and the text of the sheet.

## 2. The points of attack

**(1) Independence of n and K.** *No dimension-free maximal theorem for dilates of K is used, and no multiplier theorem for such averages on L^p.* So the restriction p > 3/2 in the theorems of Bourgain and Carbery for the full maximal operator plays no role. What is used:
- Stein's maximal theorem for the heat semigroup, all exponents q > 1, constant depending on q only (by Rota's theorem and Doob's inequality q/(q−1) for the times 2t). It is needed for q = p and p/2 in Step A, for q/(q−2) ∈ (1,2] in (T5), and for (2p)′ ∈ (1,8/7] in (T6).
- Borell's lemma for the seminorm |Bw|: (E|Bw|^p)^{1/p} ≤ C_p(E|Bw|²)^{1/2} = C_p|B|, the last equality because Cov(w) = I. This is the only place where the law of K enters Step A, besides symmetry.
- In Step B K enters through |μ̂(ξ)| ≤ C/|ξ| and 1 − μ̂(ξ) ≤ |ξ|²/2 (one-dimensional marginals are even, log-concave, of variance 1, hence unimodal with a density ≤ 1/√2), only on L², and through ‖A_r‖_{q→q} ≤ 1.
- That M_λf ∈ L^p is taken from the boundedness of M₁ on L^p(ℝⁿ), with a constant that depends on n; only finiteness is used.
*Where a dependence on n could hide:* A_su − u is of size s²|Δu|/2, and |Δu| may be of order √n|D²u| or n. In J₁ this is avoided: by the symmetry of μ one derivative goes to the weight ω = |b|^{p−1}, and only |∇ω||∇u| remains, with Cov(w) = I. This is the key point of the proof, and it is correct for the weight that is used, since ω is a function of b, which is smooth at the scale √τ.

**(2) Propositions A and B**: Section 3. *Low range:* for 1 < p < 4 the theorem for the exponent 4 is applied to h = f^{p/4} ∈ L⁴. By Jensen's inequality M_λh ≤ (M_λf)^{p/4}, so ∫(M_λf)^p ≥ ∫(M_λh)⁴ ≥ (1+cλ⁸)∫f^p. No interpolation is used; the constant is c₄ for all p < 4.

**(3) f ∈ L^p arbitrary, infinite measure.** All integrations by parts are done for u(·,τ), τ > 0, or for φ ∈ C_c^∞ in (T5), where 𝒢φ = O(|x|^{−n}) at infinity, so 𝒢φ ∈ L^q; the general case of (T5) is Fatou's lemma. 𝔇_p(f) < ∞ by (4.1); this is needed because C_pε²𝔇_p is subtracted. In Step B the starting point has Lebesgue measure as its law; Doob's inequality is used for a.e. fixed starting point and then integrated. ‖P_Tf‖_p → 0 for 1 < p < ∞.

**(4) Numerics** (evidence only).
- Dimension 2, five bodies (square, ℓ₁ ball, disc, hexagon, a truncated ℓ₁ ball), seven functions (indicators, noise, spikes, two scales, power, Gaussian), p = 4, λ = ½: ∫J₂dτ/τ is 0.91–1.00 times λε𝔇_p, and ∫J₁dτ/τ lies between −0.23ε²𝔇_p and −0.14ε²𝔇_p, for ε = 0.1 and 0.3 (`fft2d.py`). The body does not matter.
- Cubes in dimensions 1, 4, 20, 100, 500, product functions, exact in the radius and Monte Carlo in x: for the indicator of the unit cube ‖M_λf‖_p^p/‖f‖_p^p − 1 stays near 0.02 (p = 4, λ = 0.1) and 0.43 (p = 4, λ = ½) as n grows; for a box with an exponential skirt of width 1/n, for Gaussians and for exponentials it does not decay either; the smallest value of ‖M_λf − f‖_p/(λ²‖f‖_p) was 0.7 (`cubes_highdim.py`).
- Direct computation of M_λf for six functions on the line (λ = 0.05, 0.2, 0.5, 1) and five in the plane (square, disc, ℓ₁ ball; λ = 0.2, 1, for the ℓ₁ ball only 0.2): the smallest value of ‖M_λf − f‖₄/(λ²‖f‖₄) was 0.40 (`direct_1d2d.py`).
- Proposition B for multiplicative cascades on the line: a constant C = 0.11 is enough in all 18 cases (`propB_1d.py`).
- Symbolic check of the exponents, constants and identities (`identities.py`).

**(5) Compatibility.** With the fixed points of M₀ (balls, n ≥ 3, p > n/(n−2)): for them g = O(λ²) and 𝔇_p(f) is not small, so Theorem 2 is sharp in λ and nothing contradicts λ → 0; the constant in Theorem 1 tends to 0 with λ. Proposition A is false for λ = 0, as it must be; Proposition B is true there. With item (xii) of the sheet (order λ² for fixed n; here the constant is uniform in n, with a worse power in Theorem 1): no conflict. With items (vi)–(x): Theorem 1 contains (viii) and, without the explicit dependence on p, (vii). For f = 1_{[0,1]}, n = 1, the gain is (2/(p−1))((1+λ)/2)^p, so for λ < 1 the constant must decay exponentially in p; the file says so. As p → 1⁺ Theorem 1 does not show the blow-up 1/(p−1); this is in (vi), also independent of n.

**(6) The question of the source**: Section 4.

## 3. The proof, step by step (every step derived again)

| Step | Result |
|---|---|
| Normalization, (3.1) | M_λ commutes with linear maps; h_K(θ) ≥ (E⟨w,θ⟩²)^{1/2} = 1, so K contains the Euclidean unit ball and ‖z‖_K ≤ \|z\| |
| (T2), (T3) | duality with matrices B, E\|Bζ\|² = \|B\|²; Cauchy–Schwarz with the shifted Gaussian density. Correct |
| (T4), (3.2) | Minkowski in t; for fixed w the shift by tw preserves Lebesgue measure, then Borell for the fixed matrix ∇F(x). Correct |
| (T5), 1 < q ≤ 2 | (½Δ−∂_τ)u^q = (q(q−1)/2)u^{q−2}\|∇u\|², (𝒢φ)² ≤ C(φ^♯)^{2−q}I, Hölder with 2/(2−q), 2/q. Correct |
| (T5), q ≥ 4 | \|∇u(2τ)\|² ≤ P_τ\|∇u(τ)\|², the identity for d/dτ∫u²Ψ, Hölder with q, q, q/(q−2); 𝒢ψ in L^{q/(q−2)}, q/(q−2) ∈ (1,2]. Correct. (T5) is Stein's theorem; the proof is a bonus |
| (T6) | monotonicity of ‖∇P_sφ‖_q in s and the reverse Minkowski inequality in L^{q/2}, q/2 < 1. Correct |
| (4.1), (4.2) | exponents p/(p−2), p/2; D²u(τ) = ∇P_{τ/2}∇u(τ/2) gives the constant 2. Correct |
| (4.3) | A_sf(y+z) ≤ M_λf(y) for all y if ‖z‖_K ≤ λs; P_τ commutes with A_s and shifts. It holds for each fixed z, so z may depend on (x,τ). Correct |
| (4.4), right side | ∫ωv dτ/τ ≤ g^♯(b^♯)^{p−3}(𝒢f)², exponents p, p/(p−3), p/2. Correct (needs p ≥ 3) |
| J₁ | symmetrization x → x+sw, w → −w; \|ω′−ω\| ≤ (p−1)(\|b\|^{p−2}+\|b′\|^{p−2})\|b′−b\|; (3.2) for b and for u: \|J₁\| ≤ C_pε²β(τ)^{p−1}β(τ/2). Correct |
| J₂ | first term exactly λεβ^p; second ≤ C_pλε²β^{p−1}β(τ/2); third ≤ 2eλ²ε²β^{p−1}β(τ/4), with (T3) for t = τ/2, \|h\|² ≤ τ. Correct |
| Conclusion of A | dilation invariance of dτ/τ; (λε−C_pε²)𝔇_p ≤ C_p‖g‖_p‖f‖_p^{p−1}, ε = λ/(2C_p). Correct |
| B(i) | stopping at level ρ > M₀, integration against pρ^{p−2}; E(M*)^p ≥ (p/(p−1))E M_T^p − M₀^p/(p−1). Correct |
| B(ii), a_j, b_j | Doob on [t_j,t_{j+1}], Gaussian Poincaré inequality in L^p; X_T−X_{t_j} is independent of X_{t_j}; ∑_jβ(2^{−j}T)^p ≤ C_p𝔇_p since ‖∇u(τ)‖_p does not increase. Correct |
| B(ii), c_j | f = −½∫∇·P_{σ/2}∇u(σ/2)dσ; ‖𝒮_σ‖_{2→2} ≤ C min(ϱ,ϱ^{−2}), ‖𝒮_σ‖_{2p→2p} ≤ 2C_p; Riesz–Thorin with 1−ϑ = 1/(p−1); Minkowski in ℓ^p. Correct |
| §6 | M₀f ≤ M_λf; ‖g‖_p = λ²η ≤ η; 1 < (p/(p−1))^{1/p} ≤ 1+η+C_pη^{1/p} forces η ≥ c_p; (a+b)^p ≥ a^p+b^p. Correct |

I looked for a way to break the theorem with functions that are nearly invariant: indicators, superharmonic functions, powers |x|^{−a} with a near n/p, cascades with many scales, functions of few variables, products in high dimension. In each case one of the two alternatives gives the gain that the proof predicts.

## 4. Is N029 solved?

*What the source leaves open in words* (Section 1.1): "ε(n,p,λ) decays exponentially with the dimension n. This dependence is a direct consequence of our use of the Besicovitch covering lemma, and we do not know what the true dependence should be." **Answer: for every fixed λ ∈ (0,1] and 1 < p < ∞ there is no decay at all. The best ε lies between two positive constants that depend neither on n nor on K.** This is question (a) of the sheet, literally one of its three alternatives ("a positive lower bound independent of n"), for all λ, p and K.

*What the source says on λ:* ε must in general tend to zero as λ → 0, and its own dependence on λ "is essentially qualitative". This is not put as a question. The quantitative answer is on the sheet, item (xii): ε* ≥ c(n,p)λ² for every K, and λ² is the exact order for balls, n ≥ 3, p > n/(n−2), which is the case in which the source shows that ε must tend to zero; for n ≤ 2 or p < n/(n−2) there is no decay.

**Decision: N029 can be recorded as solved** (progress full), because the question that the source poses is answered completely and its remark on λ is made quantitative with the exact order in the case that it names. *What is left are refinements of (b), and they must be named:* the order as λ → 0 for balls and p = n/(n−2) (between λ² and λ); the order for bodies that are not ellipsoids, n ≥ 3, large p (whether there is any decay); the best power of λ in a bound that is uniform in n; sharp constants for λ < 1, and for cubes also for λ = 1.

## 5. Fixes for the sheet and credits (none in the proof)

1. The proposed item is called (xi); this number is taken. Use (xiv), and change the head line, "Still open", and the remarks in (viii) that call other bodies open.
2. Say that the upper bound for the gain comes from (ix) (functions with ‖M₁f‖_p^p close to (p/(p−1))‖f‖_p^p exist for every K).
3. *Credits to add.* The alternative "a gain at one scale, or the averages change little from scale to scale and then the constant is that of a martingale maximal function" is in the source: its Lemma 1 (compactness) is the first half, and its Theorem 2 (families for which the averages change by factors close to 1 have the constant (p/(p−1))^{1/p}) is the second half in a geometric form. Maximal functions of symmetric semigroups with constants that depend on the exponent only: E. M. Stein, *Topics in harmonic analysis related to the Littlewood–Paley theory* (1970), Chapter III. Dimension-free estimates for maximal functions: Stein, Bull. Amer. Math. Soc. 9 (1983), 71–73 (bibliographic data checked, text not accessible to me). The decay of μ̂ for isotropic bodies: Bourgain, Amer. J. Math. 108 (1986), 1467–1476. The identity behind the reversed Doob inequality is classical.
4. The numerical remark 4 in §7 of the file names ε = 0.05 and 0.15; the program in `code_A/` uses ε = 0.1. Irrelevant for the proof.

## 6. Novelty

Searched on 22 December 2026: arXiv (dimension-free lower bounds for maximal operators; lower bounds for centred, uncentred, almost centred operators; fixed points; reverse inequalities; the titles of 2024–2026 on dimension-free maximal inequalities), Semantic Scholar (seven works cite the source), zbMATH, Crossref, DataCite, and the title lists of World Research State and Hexagon. Those on lower bounds or fixed points (Ivanisvili–Zbarsky, Zbarsky, Pérez Lázaro, Pan–Dong, Pan, Lerner) contain no bound that is uniform in n, by their abstracts and the sheet's earlier checks; the paper of Ciccone, Hormozi, Madrid, Niksiński and Wróbel, arXiv:2610.10247, is on operator norms (upper bounds). **Theorems 1 and 2 are new as far as I can tell**, and so is the method for lower bounds.

## 7. Wording that I accept for the sheet

> For every 1 < p < ∞ there is c_p > 0, depending only on p, such that ‖M_λf‖_p^p ≥ (1 + c_pλ^{2max(p,4)})‖f‖_p^p for all n ≥ 1, all symmetric convex bodies K ⊂ ℝⁿ, all λ ∈ (0,1] and all 0 ≤ f ∈ L^p(ℝⁿ); for p ≥ 4 moreover ‖M_λf − f‖_p ≥ c_pλ²‖f‖_p, and here the power λ² cannot be improved. So for fixed p and λ the best ε*(n,p,λ) lies between two positive constants that depend neither on n nor on K.

## 8. A remark of the auditor (not part of the claims; one check only)

*The proof gives more if K contains a large ball.* Let ϱ_K ≥ 1 be the radius of the largest centred Euclidean ball in K in the normalization Cov = I. In Step A the shift may have the length λ′s with λ′ = min(1,λϱ_K), since ‖z‖_K ≤ |z|/ϱ_K. So both theorems hold with λ′ in place of λ. For Euclidean balls ϱ_K² = n+2, for cross-polytopes ϱ_K² = (n+1)(n+2)/(2n), for cubes ϱ_K² = 3. In particular, for balls and p ≥ 4
 ‖M_λf − f‖_p ≥ c_p min(1, nλ²)‖f‖_p.
*For balls and n ≥ 3 this is the exact joint order in n and λ:* inf_f‖M_λf − f‖_p/‖f‖_p is comparable to min(1,nλ²), with constants that depend only on p ≥ 4.
Upper bound for nλ² ≤ c: let f = (1+|x|²)^{−α(n−2)/2} with α = 7/8 (then f ∈ L^p for all n ≥ 3, p ≥ 4), u = f^{1/α} superharmonic. For the ball B(a,1), |x−a| = ρ ≤ λ, and the spheres of radius s ∈ (2ρ,1], t = ρ/s, Hölder's inequality with the Poisson kernel P_s and κ = α/(1−α) give ∫u^αdσ_s ≤ u(x)^α(∫P_s^{−κ}dσ_s)^{1−α}, and P_s^{−κ} ≤ (1−t²)^{−κ}exp(nκ(t²−2tη)/2), where the coordinate η on the unit sphere satisfies ∫e^{yη}dσ ≤ e^{y²/(2n)}. So ∫u^αdσ_s ≤ u(x)^αexp(C_αnρ²/s²). Integration over s with the weight ns^{n−1} gives (1+C_αnλ²)u(x)^α; the part s < 2ρ is at most (3ρ)^nu(x)^α. For nλ² > c use (ix). (`balls_joint.py`: the factor is about 2nλ² for n = 3, 10, 40, 160, 640.)
Hence for balls, p ≥ 4 and n ≥ 3: c_p min(1,nλ²)^p ≤ ε*(n,p,λ) ≤ C_p min(1,nλ²). A second reader should check this before it is used.
