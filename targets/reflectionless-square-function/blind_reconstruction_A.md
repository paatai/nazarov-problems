Curated by Paata Ivanisvili

# Blind reconstruction A — `targets/reflectionless-square-function` (reflectionless measures for the s-Riesz transform)

Tuesday 22 December 2026, 02:41–(first version 04:45, final below) PT. **Level 1**: only `blind_statements_A.md` was read. `blind_hints_A.md` was not opened.
Disclosure: at 02:41 PT, in the same command that printed the rules, I listed the target folder; I saw file names only (`audit_hostile_A.md`, `code_A`, `code_audit_A`, `constructor_A.md`, `SKETCH.md`), no contents.
Sources opened (both quoted in the statements): B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I*, arXiv:1409.8556 (the quoted facts (L1)–(L4) checked: Definition 3.4, (3.16), (3.18), (4.1), Lemma 5.2, Lemma 7.1 as quoted, Lemmas 8.2, 8.4); V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform*, arXiv:1701.04500 (Lemma 2.2 and the proof of Theorem 2.3). No literature search before the proofs were written.

## 1. Verdicts

| Statement | Verdict | Level | Remarks |
|---|---|---|---|
| Theorem 4 (a), (b) | **VALID**, complete proof | 1 | Section 3 |
| Theorem 4 (c) | **VALID**; complete for s ≤ 3 and for s' ≥ d−3; for d ≤ 11 complete for l ≥ 1, for l = 0 by a numerical bound | 1 | Section 3.3 |
| Theorem 1 | **VALID**, complete proof | 1 | Section 8; uses only the case s ≤ 3 of Theorem 4 (c) |
| Theorem 2 (c), (b), (a) | **VALID**, complete proof ((a) with the stated exponent) | 1 | Sections 7, 8 (for d ≤ 11 with s > 3 and s' < d−3, conditional on the numerical part of Theorem 4 (c)) |
| Theorem 3 | **VALID**, complete proof (from Theorem 1, following Eiderman–Nazarov) | 1 | Section 9 |
| Theorem 5 (a), (b) | see Section 10 | – | see Section 10 |

The mechanism in one paragraph. For a reflectionless μ, R^sμ is constant on supp μ. The identity of Theorem 4 pairs R^s with the more singular R^{s'}, s' = s+κ. For the cut-off measure ν = χ_Rμ the left side ∫R^sν·R^{s'}ν dν only sees the smooth far field, which varies by O(1) over B(0,R); its size is R^{3s−2σ}, σ = s+κ/2, by symmetrization. The right side ∫Q_x(ν)dν is ≥ a fixed positive number for R large. If 3s < 2σ, this is a contradiction. One needs σ < k = ⌈s⌉, because for σ < k the small scales can be controlled (Theorem 2 (c)), and at σ = k flat k-planes are the obstruction. With k = 2 the condition 3s < 2σ < 4 is s < 4/3.

## 2. Conventions

s is the index of the reflectionless measure, 1 < s < d−1, s ∉ ℤ, k = ⌈s⌉ ≤ d−1. σ ∈ (s,k), κ = 2(σ−s) ∈ (0,2), s' = s+κ = 2σ−s < k+1 ≤ d. (So Theorem 4 is used with this s and κ.) Dyadic numbers: r, p, q, ρ ∈ 2^ℤ. C, c > 0 depend on d, s, σ, Λ, φ, L and are locally bounded for σ in compact subsets of [s,k); other dependencies are indicated.

For a finite positive measure ν with compact support:
D_r(x) = r^{−σ}ν(B(x,r)), E_r = E_r(ν) = ∫D_r²dν.

*Increments.* Let ζ ∈ C_c^∞(ℝ), ζ ≥ 0, ζ ≥ 1 on [−2,2], ζ_1 = ζ, ζ_2(u) = ζ(λu) where λ > 0 is chosen so that the Fourier transforms of ζ_1, ζ_2 have no common real zero (the zero sets are discrete). (Y_{lm}) as in Theorem 4. For L ∈ ℕ and a (signed) measure ν,
I_r^{i,lm}(x) = ∫|z−x|^{−σ}ζ_i'(log(|z−x|/r))Y_{lm}((z−x)/|z−x|)dν(z), J_r(x)² = J_r(x;ν)² = Σ_{i≤2,l≤L,m}|I_r^{i,lm}(x)|²,
Ψ_r(x) = ∫|z−x|^{−σ}ζ(log(|z−x|/r))dν(z).
Elementary facts (ν ≥ 0, finite, without atoms):
(2.1) r∂_rΨ_r = −c_dI_r^{1,00}; Ψ_r → 0 as r → ∞; Ψ_r ≤ CD_{Cr}; D_r(x) ≤ C∫_0^{2r}(q/r)^σΨ_q(x)dq/q (cover B(x,r) by the shells {q ≤ |z−x| ≤ 2q}; each has ν-measure ≤ Cq^σΨ_{q'} for all q' ∈ [q/2,2q]).
(2.2) For every 0 < a < σ: D_ρ(x)² ≤ C_a∫_0^∞ min((r/ρ)^σ,(r/ρ)^{2a})J_r(x)²dr/r. (By (2.1), Ψ_q ≤ C∫_q^∞J_rdr/r ≤ C_a(∫_q^∞(r/q)^{2a}J_r²dr/r)^{1/2}; insert this in the last inequality of (2.1) and use Cauchy–Schwarz.)
(2.3) For b > 0 and 0 < 2a < b: Σ_{ρ≤A}(ρ/A)^b(1+log(A/ρ))D_ρ(x)² ≤ C_{a,b}∫_0^∞J_r(x)²dr/r. (Insert (2.2) and sum over ρ; for each r the sum is dominated by ρ ≈ r.)

*Reflectionless measures.* Let μ be Λ-nice and reflectionless, T̄_δ := T̄_{μ,δ}(1). By (L1), (L2):
(2.4) sup_{δ>0}|T̄_δ| ≤ C(Λ), and ∫T̄_δf dμ → 0 as δ → 0 for f ∈ Lip_0.

## 3. Theorem 4

**3.1. (a).** ∇w = R^{s'}ρ is continuous and bounded (s' < d), so |w(y)−w(x)| ≤ C|y−x|, and both terms of Q_x(ρ) are absolutely integrable against dρ(y)dρ(x) (singularities |y−x|^{−s}, s < d). By Fubini,
∫∫|y−x|^{−s−1}(y−x)·∇w(y)dρ(y)dρ(x) = ∫∇w(y)·(∫K_s(y−x)dρ(x))dρ(y) = ∫R^sρ·R^{s'}ρ dρ,
and ∫∫(w(y)−w(x))|y−x|^{−s−1}dρ(y)dρ(x) = 0, since the integrand is antisymmetric. ∎

**3.2. (b).** Take x = 0; write a = 1−κ/2, Φ(v) = (1−s')^{−1}|v|^{1−s'}, so w = Φ∗ρ and ∇Φ = K_{s'}.

*Reduction to ρ ∈ C_c^∞(ℝ^d∖{0}).* If ρ_n → ρ in L¹ with uniformly bounded sup and supports, then ∇w_n → ∇w uniformly (|K_{s'}| is locally integrable), so Q_0(ρ_n) → Q_0(ρ). On the right side, by Plancherel in log|y| and the orthogonality of the Y_{lm}, Σ_{lm}∫|ρ̂_{lm}|²dξ = 2π∫|y|^{d−2σ}|ρ|²dy, which is continuous in the same sense since 2σ < 2d; and β_l is bounded uniformly in l (Stirling: |k_l(ξ)| ≤ C(1+l+|ξ|)^{s'−d−1}; no pole on the real line, since (κ/2−1)/2 ∉ {0,−1,…}). Such ρ_n exist.

*One harmonic.* By rotation invariance of the bilinear form Q_0(ρ,ρ̃) the terms with different (l,m) in the expansion ρ(rθ) = Σp_{lm}(r)Y_{lm}(θ) are orthogonal. So let ρ = p(r)Y(θ), Y = Y_{lm}, p ∈ C_c^∞(0,∞), and p̂(ξ) = ∫_0^∞p(r)r^{d−σ−iξ}dr/r = ρ̂_{lm}(ξ). Then w(y)−w(0) = γ(r)Y(θ) and B(y) := y·∇w(y)−a(w(y)−w(0)) = b(r)Y(θ), b = rγ'−aγ.
Near 0: γ = O(r²) if l = 0 and O(r^l) if l ≥ 1 (w is smooth near 0). At infinity: for l = 0, γ → −w(0); for l ≥ 1, w(0) = 0 and γ = O(r^{1−s'−l}) (Taylor expansion of Φ(y−z) in z). So the Mellin transform γ̃(ζ) = ∫_0^∞γ(r)r^{−ζ}dr/r is analytic in the strip S_l: 0 < Re ζ < 2 (l = 0), −(s'−1+l) < Re ζ < l (l ≥ 1), and 1−κ/2+iξ ∈ S_l.
Since γ(r) = ∫_0^∞p(t)t^{d−1}M_l(r,t)dt, M_l(r,t) = ∬(Φ(rθ−tϕ)−Φ(tϕ))Y(θ)Y(ϕ)dθdϕ = t^{1−s'}m_l(r/t), we get γ̃(1−κ/2+iξ) = m̃_l(1−κ/2+iξ)p̂(ξ), with m̃_l analytic in S_l.
*Computation of m̃_l.* For −(s'−1) < Re ζ < 0 the convolution of |z|^{1−s'} with |z|^{−A}Y(z/|z|), A = d−s'−ζ, converges absolutely, and by the Fourier transform (Hecke: F[|z|^{−A}Y_l] = i^{−l}π^{A−d/2}Γ((l+d−A)/2)/Γ((l+A)/2)·|·|^{A−d}Y_l) it equals
π^{d/2}Γ((l+d−A)/2)Γ((d−b)/2)Γ((l+A+b−d)/2)/[Γ((l+A)/2)Γ(b/2)Γ((l+2d−A−b)/2)]·|y|^{d−A−b}Y_l, b = s'−1.
For l ≥ 1 this gives m̃_l on the whole strip S_l by analytic continuation. For l = 0 the function without the subtraction of Φ(tϕ) has a finite limit at r → 0; its Mellin transform in −(s'−1) < Re ζ < 0 continues analytically to 0 < Re ζ < 2, and there it is the transform of the subtracted function. So the same formula holds in S_0. With ζ = 1−κ/2+iξ: A = d−σ−iξ, A+b = d−1+κ/2−iξ, d−b = d+1−s', and (l+d−A)/2 = (l+σ+iξ)/2, (l+A+b−d)/2 = (l−1+κ/2−iξ)/2, (l+A)/2 = (l+d−σ−iξ)/2, (l+2d−A−b)/2 = (l+d+1−κ/2+iξ)/2. Hence
m̃_l(1−κ/2+iξ) = (1−s')^{−1}π^{d/2}Γ((d+1−s')/2)/Γ((s'−1)/2)·k_l(ξ) = −2πc k_l(ξ).
*Conclusion.* Since r∂_r becomes multiplication by ζ, b̃(1−κ/2+iξ) = (1−κ/2+iξ−a)γ̃ = −2πc·iξk_l(ξ)p̂(ξ): the choice a = 1−κ/2 removes the real part. As −s−1+d−1 = −(1−κ/2)+(d−σ)−1, Parseval in log r gives
Q_0(ρ) = ∫_0^∞[b(r)r^{−(1−κ/2)}][p(r)r^{d−σ}]dr/r = (1/2π)Re∫b̃(1−κ/2+iξ)\overline{p̂(ξ)}dξ = ∫cξ Im k_l(ξ)|p̂(ξ)|²dξ,
because |p̂|² is even and k_l(−ξ) = \overline{k_l(ξ)}. ∎ (Numerical check, d = 3, four pairs (s,κ), Gaussian density off centre: ratio of the two sides 0.9990–1.0000.)

**3.3. (c).** c > 0 since 1 < s' < d+1. β_l is even, so let ξ > 0, y = ξ/2, θ(x) = arg(x+iy) ∈ (0,π). Put a_1 = (l+σ)/2, a_2 = (l−1+κ/2)/2, a_3 = (l+d−σ)/2, a_4 = (l+d+1−κ/2)/2, Δ = (s+1)/2, h = (d+1−s')/2. Then a_1 = a_2+Δ, a_3 = a_2+h, a_4 = a_2+Δ+h, and Δ > 1, h > 1/2. From log Γ(z) = −γz−log z+Σ_{n≥1}(z/n−log(1+z/n)), and since a_1−a_2+a_3−a_4 = 0,
arg k_l(ξ) = Σ_{n≥0}[θ(a_2+n)+θ(a_4+n)−θ(a_1+n)−θ(a_3+n)] = Σ_{n≥0}[ω(a_2+n)−ω(a_1+n)] = Σ_{n≥0}[χ(a_2+n)−χ(a_3+n)],
ω(x) = θ(x)−θ(x+h) (the angle at which [−h,0] is seen from x+iy), χ(x) = θ(x)−θ(x+Δ).
ω is symmetric about −h/2 and decreasing for x > −h/2; so is χ about −Δ/2.
*arg k_l > 0:* a_1+n > a_2+n, and a_1+a_2+h = l+(s'−1)/2+... > 0 implies |a_2+n+h/2| < a_1+n+h/2 for n = 0 also when a_2 < −h/2. So every term is positive.
*arg k_l < π if s ≤ 3.* Then 1 < Δ ≤ 2. By monotonicity Σ_n[ω(a_2+n)−ω(a_2+n+Δ)] ≤ Σ_n[ω(a_2+n)−ω(a_2+n+2)] = ω(a_2)+ω(a_2+1).
If l ≥ 1, then a_2 > 0, and ω(x) = arctan(y/x)−arctan(y/(x+h)) < π/2 for x > 0. So the sum is < π.
If l = 0, then −1/2 < a_2 < 0 and ω(a_2)+ω(a_2+1) = arg N − arg D, N = (a_2+iy)(a_2+1+iy) = a_2(a_2+1)−y²+iy(1+2a_2), D = (a_2+h+iy)(a_2+h+1+iy). Re N < 0 < Im N, so arg N ∈ (π/2,π); a_2+h > 0, so arg D ∈ (0,π). Hence the sum is < π.
*arg k_l < π if s' ≥ d−3.* Then h ≤ 2, and the same argument with χ in place of ω (roles of h and Δ exchanged; monotonicity is used for x ≥ a_2+h > 0 only) gives the bound χ(a_2)+χ(a_2+1) < π.
*d ≤ 11.* If s > 3 and s' < d−3, then Δ, h > 2 and Δ+h = (d+2−κ)/2 < 6.5. For l ≥ 1, with g(x) = y/(x²+y²): ∫_0^1Σ_n(−g'(x+n+u))du = g(x), so arg k_l = ∫_0^h∫_0^ΔΣ_n(−g')(a_2+n+u+v)dudv ≤ Σ_{i<⌈h⌉}Σ_{j<⌈Δ⌉}∫_0^1g(a_2+i+j+u)du ≤ Σ_{i,j}[arctan((i+j+1)/y)−arctan((i+j)/y)] (the last step: decreasing in a_2 > 0). For the possible pairs (⌈h⌉,⌈Δ⌉) ∈ {(3,3),(3,4),(4,3),(4,4),(3,5),(5,3)} the maximum over y is 2.09, 2.31, 2.31, 2.61, 2.48, 2.48 (grid with step ≤ 0.01, Lipschitz in log y), all < π. For l = 0 I have only a numerical check: arg k_0 decreases from π at ξ = 0+ and stayed < π on a grid of d = 7,…,11, s, κ, ξ (`check_4c_d11.py`).
Since arg k_l ∈ (0,π), Im k_l(ξ) > 0 for ξ > 0. ∎

**3.4. Lemma 1.** *For every L there is C_L such that ∫_0^∞J_r(x;ρ)²dr/r ≤ C_LQ_x(ρ) for all x and all bounded ρ ≥ 0 with compact support; C_L is locally bounded for σ ∈ (s,k) and stays bounded as σ → s.*
*Proof.* Let m_{lm} be the image of |z−x|^{−σ}Y_{lm}dρ(z) under z ↦ log|z−x|; it is a finite measure and its Fourier transform is ρ̂_{lm} (centred at x). As a function of log r, I_r^{i,lm} is the convolution of m_{lm} with a reflection of ζ_i'. So by Plancherel ∫|I_r^{i,lm}|²dr/r = (2π)^{−1}∫|\hat{ζ_i'}|²|ρ̂_{lm}|²dξ. Now |\hat{ζ_i'}(ξ)|² ≤ C_M min(ξ²,|ξ|^{−M}) and it suffices that β_l(ξ) ≥ c_L min(ξ²,|ξ|^{−M}) for l ≤ L, M = d+2. On compact subsets of (0,∞) this follows from (c) and continuity (also at κ = 0). For ξ → ∞: arg k_l = ∫_0^h∫_0^ΔΣ_n(−g')(a_2+n+u+v)dudv ~ hΔ/y and |k_l| ≥ c|ξ|^{s'−d−1} by Stirling, so β_l ≥ c|ξ|^{s'−d−1}. For ξ → 0: if l = 0, arg k_0 = π−y(1/|a_2|+1/(a_2+h)−1/(a_2+1)−…)+O(y²) with a positive coefficient (1/|a_2| > 2 > 1/(a_2+1)), so β_0 ≥ cξ². If l ≥ 1, arg k_l ≥ c·min(1,y/a_2)... ≥ cy and |k_l| ≥ c, so β_l ≥ cξ², also when a_2 = κ/4 → 0 (l = 1). ∎

## 4. The main inequality

Let φ ∈ C_c^∞(B(0,¼)) be radial, ∫φ = 1, φ_ε = ε^{−d}φ(·/ε), ν_ε = ν∗φ_ε, G_ε = K_{s'}∗φ_ε∗ν ∈ C^∞ (bounded with all derivatives), and
T_ε(ν) = ½∬K_s(y−x)·(G_ε(y)−G_ε(x))dν(x)dν(y)
(absolutely convergent if ν is nice, since s > 1). Let θ = 1−κ/2, θ' = min(1+κ/2,σ) (> κ), w(τ) = τ^{θ'} for τ ≤ 1 and τ^{−θ} for τ ≥ 1.

**Proposition 1.** *Let ν be nice with compact support, L ∈ ℕ, 0 < ε ≤ 1. Then with C_0 = C_0(φ,ζ)*
c∫_{C_0ε}^∞∫J_r(x;ν)²dν(x)dr/r ≤ T_ε(ν)+CΣ_rw(r/ε)E_r(ν).  (M)

**Lemma 2.** |∫Q_x(ν_ε)dν_ε(x)−T_ε(ν)| ≤ CΣ_rw(r/ε)E_r(ν).
*Proof.* By Theorem 4 (a), ∫Q_xdν_ε = ∫R^sν_ε·R^{s'}ν_εdν_ε, and R^{s'}ν_ε = G_ε. So both quantities are trilinear in ν: with the kernels
𝓛(a,b,c) = ⟨K_s(b+v−a−u)·K_{s'}(b+v−c−w)⟩ (average over φ_ε(u)φ_ε(v)φ_ε(w)dudvdw) and 𝓔(a,b,c) = K_s(b−a)·K_{s'}^{(ε)}(b−c), K_{s'}^{(ε)} = K_{s'}∗φ_ε.
Decompose with a dyadic partition of unity in |b−a| ~ p and |b−c| ~ q. For fixed p, q everything is absolutely convergent (for 𝓔: p > 0).
*Symmetrization.* For p ≤ q exchange a and b: 𝓔 becomes ½K_s(b−a)·[χ_q(b−c)K^{(ε)}_{s'}(b−c)−χ_q(a−c)K^{(ε)}_{s'}(a−c)]χ_p(b−a), which is at most Cp^{1−s}(q+ε)^{−s'−1} on |b−a| ≤ 2p, |b−c| ≤ 4q (for p < ε, |K_s| = p^{−s}). For 𝓛 exchange also u and v (φ is even): the bracket has the arguments b−c+v−w and a−c+u−w, at a distance ≤ p+ε; so we get the bound C(p+ε)^{1−s}(q+ε)^{−s'−1} ≤ Cp^{1−s}(q+ε)^{−s'−1}. For p > q exchange b and c (and v, w in 𝓛): the bounds are Cq(p+ε)^{−s−1}(q+ε)^{−s'} for 𝓔 and C(q+ε)(p+ε)^{−s−1}(q+ε)^{−s'} for 𝓛.
The measure of {|b−a| ≤ 2p, |b−c| ≤ 4q} is at most Cp^σq^σ∫D_{4p}D_{4q}dν. Since s'−σ = σ−s = κ/2, we get for p, q ≥ ε the weights (p/q)^{1+κ/2} (p ≤ q) and (q/p)^{1−κ/2} (p > q) times ∫D_{4p}D_{4q}dν ≤ ½(E_{4p}+E_{4q}).
*Difference for min(p,q) ≥ Cε.* For fixed w, the symmetrized kernels are functions F(u,v) of the shifts, with F(0,0) the kernel of 𝓔. φ is even, so the first order terms cancel, and the second derivatives gain a factor (ε/min(p,q))². This gives the weight (ε/p)²(p/q)^{1+κ/2} for p ≤ q and (ε/q)²(q/p)^{1−κ/2} for p > q; the sums over the larger (resp. smaller) index give (ε/r)^{1−κ/2} at scale r ≥ ε.
*min(p,q) ≤ Cε.* Both kernels are bounded as above. The weights are (p/ε)^{1+κ/2}(ε/q)^{1+κ/2} (p ≤ ε ≤ q), (p/ε)^{1+κ/2}(q/ε)^σ (p ≤ q ≤ ε), (q/ε)^{1+σ}(ε/p)^{1−κ/2} (q ≤ ε ≤ p) and similar for 𝓛. Summation over p, q gives w. The sums converge for nice ν because E_r ≤ C r^{−κ} for r ≤ 1 and θ' > κ (σ < k ≤ s+1 < 2s).
Finally, the sum over (p,q) of the partially symmetrized pieces of 𝓔 is T_ε(ν): for the truncation |b−a| ≥ p_0 this is clear (Fubini), and both sides converge as p_0 → 0. ∎

*Proof of Proposition 1.* By Lemma 1 (at the points x+u, x ∈ supp ν, |u| ≤ ε/4) and ν_ε = ν∗φ_ε:
C_L∫Q_xdν_ε ≥ ∫∫φ_ε(u)∫_0^∞J_r(x+u;ν_ε)²dr/r du dν(x).
For r ≥ C_0ε the kernel of I_r^{i,lm} is smooth at scale r, so |I_r^{i,lm}(x+u;ν_ε)−I_r^{i,lm}(x;ν)| ≤ C(ε/r)D_{Cr}(x). Hence the right side is at least ½∫_{C_0ε}^∞∫J_r(x;ν)²dνdr/r−CΣ_{r≥ε}(ε/r)²E_{Cr}. Use Lemma 2. ∎

## 5. A measure is not nearly homogeneous of a non-integer degree

**Lemma 3.** *Let I ⊂ (k−1,k) be compact. There are N, L ∈ ℕ, δ > 0 such that for σ ∈ I, every finite ν ≥ 0 with compact support and every r_0 > 0: if E_{2^ir_0} ≤ 2E_{r_0} for |i| ≤ N, then ∫_{2^{−N}r_0}^{2^Nr_0}∫J_r²dνdr/r ≥ δE_{r_0}.*
*Proof.* Both sides are cubic in ν and scale in the same way under dilations; let r_0 = 1. If the lemma fails, there are σ_n → σ ∈ I and ν_n with E_{2^i} ≤ 2E_1 for |i| ≤ n, but ∫_{2^{−n}}^{2^n}∫J_r²dν_ndr/r ≤ 4^{−n}E_1 with L = n. Let ω_n be the probability measure D_1²dν_n/E_1(ν_n).
*Good points.* Let 𝒢_n be the set of x such that (i) ∫_{2^{−n}}^{2^n}J_r(x)²dr/r ≤ 2^{−n}D_1(x)²; (ii) Σ_{|i|≤n}2^{−|i|/10}D_{2^i}(x)² ≤ A D_1(x)²; (iii) D_{2^i}(x)² ≤ A D_1(x)² for all i in a subset of {−n,…,n} of density ≥ 1−4/A. By Chebyshev and Fubini, ω_n(𝒢_n^c) ≤ 2^{−n}+C/A+½. (For (iii): the ω_n-average of #{i: D_{2^i}² > A D_1²}/(2n+1) is ≤ 2/A.) With A large, ω_n(𝒢_n) ≥ ¼.
By the maximal theorem for ω_n with centred balls (Besicovitch), there is x_n ∈ 𝒢_n such that for all balls B = B(x_n,ρ), ρ ∈ [1/n,n], ω_n(B∖𝒢_n) ≤ C_dω_n(𝒢_n^c)^{1/2}... — here we use instead the following simpler choice: replace (i) by a condition with 2^{−n/2} and A by A_n → ∞ slowly; then ω_n(𝒢_n^c) → 0, and Besicovitch gives x_n ∈ 𝒢_n with ω_n(B(x_n,ρ)∖𝒢_n) ≤ τ_nω_n(B(x_n,ρ)) for all ρ ∈ [1/n,n], τ_n → 0. (Condition (iii) is then used with A fixed, and only at x_n and at points of density of the set where it holds.)
*Limit.* Let λ_n = ν_n(x_n+·)/D_1(x_n); λ_n(B(0,1)) = 1. By (ii) λ_n(B(0,ρ)) ≤ Cρ^σ max(ρ,1/ρ)^{1/20} for ρ ∈ [2^{−n},2^n], so a subsequence converges weakly to λ with λ(\bar B(0,1)) ≥ 1. A ball of radius ½ that contains a point z with D_1(x_n+z) ≤ η D_1(x_n) has λ_n-measure ≤ η; so points with small D_1 carry a λ_n-measure ≤ C(ρ)η in B(0,ρ), and by the choice of x_n the bad points with D_1 ≥ ηD_1(x_n) carry o(1). So good points are asymptotically dense in supp λ. For a good point z, |J_r(x_n+z;ν_n)|/D_1(x_n) ≤ 2^{−n/4}D_1(x_n+z)/D_1(x_n) → 0 for almost every (hence, by equicontinuity in r, every) r > 0. The kernels of I_r^{i,lm} are continuous with compact support, so I_r^{i,lm}(z;λ) = 0 for all z ∈ supp λ, r > 0, i = 1,2 and all l, m.
*Rigidity.* Fix z ∈ supp λ. For each l, m the measure m_{lm} (image of |z'−z|^{−σ}Y_{lm}dλ(z') under log|z'−z|) satisfies m_{lm}∗(ζ_i')ˇ = 0, i = 1,2; since \hat{ζ_1}, \hat{ζ_2} have no common zero, \hat m_{lm} is supported in {0}, so m_{lm} = P_{lm}(u)du with a polynomial P_{lm}. Because |m_{lm}| ≤ Cm_{00}, deg P_{lm} ≤ deg P_{00}. By (iii) (at z = 0 and, by density, at points z near any point of supp λ) P_{00} is bounded along sequences u → ±∞, so it is constant; then all P_{lm} are constant. That is, λ(z+tA) = t^σλ(z+A) for all t > 0 and all Borel sets A. If z_1, z_2 ∈ supp λ, combine the dilations about z_1 and z_2: λ is invariant under translations by (1−1/t)(z_2−z_1) for all t > 0, hence under the whole line ℝ(z_2−z_1), hence under the linear span V of supp λ−supp λ. So supp λ = z+V and λ = cH^{dim V} on z+V, and σ = dim V ∈ ℕ, a contradiction. ∎

## 6. The cut-off reflectionless measure

Let μ ≠ 0 be Λ-nice and reflectionless, χ ∈ C_c^∞(B(0,2)), 0 ≤ χ ≤ 1, χ = 1 on B(0,1), χ_R = χ(·/R), ν = ν_R = χ_Rμ.

**Proposition 2.** *There are C_R ∈ ℝ^d with |C_R| ≤ C(Λ) and a bounded function V = V_R on B(0,2R) such that for every ε > 0*
T_ε(ν) = ∫V·G_ε dν, V = χ_R(C_R−F_R)+H_R, F_R(x) = ∫[K_s(x−y)−K_s(−y)](1−χ_{4R}(y))dμ(y), H_R(x) = ∫K_s(x−y)(χ_R(y)−χ_R(x))χ_{4R}(y)dμ(y),
*and |V(x)−V(x')| ≤ C(Λ)(|x−x'|/R)(1+log^+(R/|x−x'|)).*
*Proof.* *A formula.* Let f, h ∈ Lip_0(B(0,2R)) be scalar, i ≤ d. Split K_s = K_δ+K^δ. By (L2) the K^δ-part of <R_i(fμ),h>_μ tends to 0. In the K_δ-part all integrals converge absolutely, so by antisymmetry it is ∫h(x)∫K_{δ,i}(x−y)f(y)dμ(y)dμ(x). As f = fχ_{4R},
∫K_δ(x−y)f(y)dμ(y) = f(x)P_δ(x)+∫K_δ(x−y)(f(y)−f(x))χ_{4R}(y)dμ(y), P_δ(x) = ∫K_δ(x−y)χ_{4R}(y)dμ(y).
By (3.16) of [JN18] with x' = 0 and the oddness of K_δ, T̄_δ(x)−T̄_δ(0) = −(P_δ(x)−P_δ(0))−F_δ(x), F_δ as F_R with K_δ. So P_δ = −T̄_δ+C_δ−F_δ, C_δ = T̄_δ(0)+P_δ(0). For δ < R, F_δ = F_R on B(0,2R). |C_δ| ≤ C(Λ): T̄_δ(0) by (2.4); P_δ(0) = −∫K_δχ_{4R}dμ differs from −∫_{B(0,8R)}K_δdμ by at most C(Λ), and by (3.18) with Δ = 8R and (2.4), |∫_{B(0,8R)}K_δdμ| ≤ 2C(Λ)+∫_{B(0,8R)}|K_{8R}|dμ ≤ C(Λ). Choose δ → 0 with C_δ → C_R. By (2.4) and dominated convergence (|K_δ(v)||f(y)−f(x)| ≤ C_f|v|^{1−s}, s > 1):
<R_i(fμ),h>_μ = C_{R,i}∫hf dμ−∫hfF_{R,i}dμ+∫h(x)∫K_{s,i}(x−y)(f(y)−f(x))χ_{4R}(y)dμ(y)dμ(x).  (6.1)
*Application.* With f = χ_R, h = G_ε^iχ_R (components): Σ_i<R_i(χ_Rμ),G_ε^iχ_R>_μ = ½∬K_s(x−y)·[χ_R(y)χ_R(x)G_ε(x)−χ_R(x)χ_R(y)G_ε(y)]dμdμ = T_ε(ν). Inserting (6.1) gives the formula, since dν = χ_Rdμ.
*Bounds.* |∇F_R| ≤ C∫_{|y|≥4R}|y|^{−s−1}dμ ≤ CΛ/R on B(0,2R), |F_R| ≤ CΛ. |H_R| ≤ C∫_{|x−y|≤8R}|x−y|^{−s}min(1,|x−y|/R)dμ(y) ≤ CΛ. For ρ = |x−x'| < R: the parts |x−y| ≤ 3ρ of H_R(x), H_R(x') are ≤ (C/R)∫_{B(x,4ρ)}|x−y|^{1−s}dμ ≤ CΛρ/R; on |x−y| > 3ρ the difference of the kernels is ≤ Cρ|x−y|^{−s−1}|x−y|/R+C|x−y|^{−s}ρ/R, and its integral over 3ρ < |x−y| < 8R is ≤ CΛ(ρ/R)log(CR/ρ). ∎

**Corollary.** Since ∫G_εdν = 0 (odd kernel), ∫V·G_εdν = ½∬(V(y)−V(z))·K_{s'}^{(ε)}(y−z)dνdν, and |K_{s'}^{(ε)}(v)| ≤ C|v|^{−s'}. So with b = 1−κ/2 and M_R = ν_R(ℝ^d) ≤ CΛR^s:
|T_ε(ν_R)| ≤ C(Λ)Σ_{ρ≤4R}(ρ/R)(1+log(R/ρ))ρ^{−s'}∫ν(B(y,2ρ))dν(y) ≤ C(Λ)R^{−κ/2}Σ_{ρ≤4R}(ρ/R)^b(1+log(R/ρ))∫D_{2ρ}dν ≤ ηΣ_{ρ≤8R}(ρ/R)^b(1+log(8R/ρ))E_ρ(ν_R)+C(Λ,η)R^{s−κ}  (6.2)
for every η > 0 (for ρ < ε use |K^{(ε)}_{s'}| ≤ Cε^{−s'}; this only improves the bound). Here R^{−κ/2}∫D_{2ρ}dν ≤ ηE_{2ρ}+C_ηR^{−κ}M_R was used. Note s−κ = 3s−2σ.

## 7. Small scales: proof of Theorem 2 (c)

Fix R and ν = ν_R; E_j := E_{2^{−j}}^{(σ)}(ν), j ∈ ℤ, 𝓘_j := ∫_{2^{−j−1}}^{2^{−j}}∫J_r²dνdr/r (these depend on σ). E_j ≤ CR^{...}2^{−2σ|j|}... for j → −∞ (D_r ≤ r^{−σ}ν(ℝ^d)); for j ≥ 0, E_j ≤ C(ν)2^{κj} because D_r ≤ Λr^{s−σ}.

**Lemma 4 (gap).** *Let I ⊂ (k−1,k) be compact. There is γ_0 = γ_0(I,Λ) > 0 such that for σ ∈ I, σ > s: if limsup_{j→∞}j^{−1}log_2E_j < γ_0, then Σ_jE_j < ∞.*
*Proof.* Let N, L, δ be as in Lemma 3 and use (M) with this L. By (6.2) (with η = 1) and (M) with ε = 2^{−n}, for all n ≥ 0
Σ_{j≤n−c_0}𝓘_j ≤ A+CΣ_jw_{n−j}E_j, w_i = 2^{−θi} (i ≥ 0), 2^{θ'i} (i < 0),  (7.1)
where A = A(ν) < ∞: the terms (ρ/R)^b(1+log)E_ρ in (6.2) have a convergent sum when the growth rate of E_j is < b, and they are fixed (not depending on n). (Choose γ_0 < b/2.)
Suppose S_n = Σ_{j≤n}E_j → ∞ and the growth rate λ of E_j is < γ_0. Let λ_1 = 1/N, and let 0 < δ_1 ≪ θ_1 ≪ 1 ≪ m_0 be chosen below, depending on λ_1, c, C, θ, θ', δ, N.
*Choice of n.* Let 𝓐 be the set of n such that log_2S_{n+m} ≤ log_2S_n+2δ_1m for all m ≥ 0 (right maxima of log_2S_n−2δ_1n), and 𝓑 the set of n with log_2S_n−log_2S_{n−m_0} > θ_1. Since log_2S_n ≤ λ'n+C with λ' slightly larger than λ, a count shows that 𝓐 has density ≥ 1−λ'/(2δ_1) in [K,2K] (between consecutive elements n < n' of 𝓐, log_2S−2δ_1· drops by at most 2δ_1), while 𝓑 has density ≤ m_0λ'/θ_1+o(1). If γ_0 is small enough, 𝓐∖𝓑 is infinite. Take n ∈ 𝓐∖𝓑 large. Then:
(α) S_n−S_{n−m_0} ≤ θ_1S_n; (β) S_{n+m}−S_n ≤ (2^{2δ_1m}−1)S_n for m ≥ 0.
Hence Σ_jw_{n−j}E_j ≤ (2^{−θm_0}+θ_1+C_{θ'}δ_1)S_n (for j > n by Abel summation and (β), since θ' > 2δ_1). So by (7.1) Σ_{j≤n−c_0}𝓘_j ≤ A+ε_1S_n with ε_1 as small as we like.
*Peaks.* p is a peak if E_i ≤ 2^{λ_1|i−p|}E_p for all i. Every E_j is at most max_p2^{−λ_1|j−p|}E_p over peaks p (the maximum in E*_j = max_i2^{−λ_1|i−j|}E_i is attained at a peak; it is finite because λ < λ_1). Peaks p > n−N−c_0 contribute to Σ_{j≤n−N−c_0}E_j at most C_{λ_1}Σ_{m>−N−c_0}2^{−λ_1(m+N+c_0)}E_{n+m} ≤ C_{λ_1}(θ_1+δ_1)S_n by (α), (β). Therefore Σ_{peaks p≤n−N−c_0}E_p ≥ c_{λ_1}S_n. For such p, E_i ≤ 2E_p for |i−p| ≤ N, so by Lemma 3 Σ_{|i−p|≤N}𝓘_i ≥ δE_p. Summing,
δc_{λ_1}S_n ≤ (2N+1)Σ_{i≤n−c_0}𝓘_i ≤ (2N+1)(A+ε_1S_n).
For ε_1 small this gives S_n ≤ C A for infinitely many n → ∞, a contradiction. ∎

*Conclusion.* The constants of Sections 3–5 are uniform for σ in compact subsets of [s,k), and s ∉ ℤ. So γ_0 ≥ γ_* > 0 for σ ∈ (s,s+c]. For σ > s with 2(σ−s) < γ_*, the a priori bound E_j ≤ C2^{2(σ−s)j} gives ΣE_j^{(σ)} < ∞. Let σ* = sup{σ < k: ΣE_j^{(σ)} < ∞}; note E_j^{(σ)} ≤ 2^{−2(σ''−σ)j}E_j^{(σ'')} for σ < σ'', j ≥ 0. If σ* < k, choose σ_1 < σ* < σ_2 with 2(σ_2−σ_1) < γ_0(I), I a compact neighbourhood of σ*. Then E_j^{(σ_2)} = 2^{2(σ_2−σ_1)j}E_j^{(σ_1)} grows at a rate < γ_0, so Lemma 4 gives ΣE_j^{(σ_2)} < ∞, a contradiction. Hence
Σ_rE_r^{(σ)}(ν_R) < ∞ for every σ < k and every R.  (7.2)
*Theorem 2 (c).* By (7.2), Σ_jD^{(σ)}_{2^{−j}}(x)² < ∞ for ν_R-almost every x, so μ(B(x,r)) = o(r^σ) as r → 0, for μ-almost every x and all σ < k. (For s ≤ 3 this is unconditional; otherwise Theorem 4 (c) is used under (P).) ∎

## 8. Proofs of Theorem 1 and Theorem 2 (a), (b)

**8.1. The inequality at ε = 0.** Let σ ∈ (s,k). By (7.2) the last sum in (M) tends to 0 as ε → 0 (dominated convergence). With (6.2), then (2.3) and η small:
∫_0^∞∫J_r(x;ν_R)²dν_R(x)dr/r ≤ C(Λ)R^{3s−2σ} for all R ≥ 1, with C(Λ) independent of R.  (8.1)
*Lower bound.* There are R_0 and c_0 > 0 with ∫_0^∞∫J_r(x;ν_R)²dν_Rdr/r ≥ c_0 for R ≥ R_0. Otherwise, since J_r(x;ν_R) = J_r(x;μ) for x ∈ B(0,R/2), r ≤ cR, we get J_r(x;μ) = 0 for μ-almost every x and all r; then Ψ_r(x) is constant in r by (2.1), and Ψ_r(x) ≤ CD_{Cr}(x) ≤ CΛr^{s−σ} → 0 as r → ∞. So Ψ_r(x) = 0 for all r, i.e. μ(ℝ^d∖{x}) = 0; but μ has no atoms and μ ≠ 0.

**8.2. Theorem 1.** Let 1 < s < 4/3 (so k = 2, s ≤ 3), and choose σ with 3s/2 < σ < 2 (σ > s is automatic). Then 3s−2σ < 0, and (8.1) contradicts the lower bound as R → ∞. So μ = 0. ∎
(The proof uses: Theorem 4 with s ≤ 3; (L1), (L2); no other condition on μ than niceness.)

**8.3. Refined error for Theorem 2.** Let M(R) = μ(B(0,R)) and Θ_R = Σ_{i≥0}2^{−i}(2^iR)^{−s}M(2^{i+3}R). In the bounds of Proposition 2 keep the local densities:
|V(y)−V(z)| ≤ C(ρ/R)[Θ_R+|C_R|+Σ_{ρ≤q≤8R}q^{κ/2}(D_q(y)+D_q(z))]+(C/R)Σ_{q≤ρ}q^{1+κ/2}(D_q(y)+D_q(z)), ρ = |y−z|,
because q^{−s}μ(B(y,q)) = q^{κ/2}D_q(y) (for ν_{8R}, say). Insert this in ½∬|V(y)−V(z)||y−z|^{−s'}dνdν. As in the Corollary, the terms with Θ_R+|C_R| give ≤ ηΣ(ρ/R)^b(1+log)E_ρ+C_ηR^{−κ}(Θ_R+|C_R|)²M(2R). The terms with D_q give Σ_{ρ≤q}(ρ/R)(q/ρ)^{κ/2}∫D_ρD_q+Σ_{q≤ρ}(q/R)(q/ρ)^{κ/2}∫D_ρD_q ≤ CΣ_{ρ≤8R}(ρ/R)^bE_ρ. For ρ ≤ ηR this is ≤ η^{b/2}CΣ(ρ/R)^{b/2}E_ρ, to be absorbed by (2.3); for ρ ≥ ηR, E_ρ ≤ C_ηR^{−2σ}M(16R)³. All this is for ν_{8R}-energies in the region B(0,2R), i.e. for ν = χ_Rμ up to the factor 8 in R; so (8.1) improves to
∫∫J_r(x;ν_R)²dν_Rdr/r ≤ C[R^{−2σ}M(16R)³+R^{−κ}(Θ_R+|C_R|)²M(16R)].  (8.2)

**8.4. Theorem 2 (b).** Suppose M(R) ≤ CR^g for all R ≥ 1 with some g < 2k/3; we may assume g < s. Then ∫_{|y|≥1}|y|^{−s}dμ < ∞. So T̄_δ(x) = −K_δ∗μ(x)+c_δ by (3.16), and by (2.4) the average of K_δ∗μ over f dμ/∫f dμ minus c_δ tends to 0 for every f ∈ Lip_0. With f = χ_ρ, ρ → ∞ along scales with M(4ρ) ≤ CM(ρ) (they exist, since M has polynomial growth), antisymmetry gives |∫∫K_δ(x−y)χ_ρ(x)dμ(y)dμ(x)| ≤ C ρ^{−s}M(4ρ)²+C(Λ)M(4ρ)^{1+1/s}/ρ → o(M(ρ)): the boundary layer is estimated as in 8.5. So c_δ → 0, and C_R = lim(T̄_δ(0)+P_δ(0)) = −∫K_s(−y)(1−χ_{4R}(y))dμ(y) = O(R^{g−s}). Also Θ_R = O(R^{g−s}). So (8.2) is ≤ C R^{3g−2σ}. Choose σ ∈ (max(s,3g/2),k): the right side tends to 0, which contradicts the lower bound c_0. ∎

**8.5. Theorem 2 (a).** Let g < 2k/(3s+3−2k); suppose liminf R^{−g}M(R) < ∞, i.e. M(R_j) ≤ CR_j^g for some R_j → ∞. We may assume g < s, and we choose σ < k with g < 2σ/(3s+3−2σ). Put α = (1+g)/(1+s) < 1. For a' > 0 small choose R'_j ∈ [R_j^{α−a'},R_j^α] with M(64R'_j) ≤ C(a')M(R'_j) (possible, since M(1) > 0 and M(R_j^α) ≤ CR_j^g). For R'_j ≤ q ≤ R_j, q^{−s}M(q) ≤ Cq^{−s}R_j^g; beyond R_j it is ≤ Λ. So Θ_{R'_j} ≤ C(R_j'^{−s}R_j^g+R'_j/R_j).
*The constant C_R* (R = R'_j). By (6.1) with h = f, or directly: C_R−F_R = P := "R^s(χ_{4R}μ)" weakly on supp μ∩B(0,2R). Average over χ_Rμ: ∫P·χ_Rdμ = ½∬K_s(x−y)[χ_{4R}(y)χ_R(x)−χ_{4R}(x)χ_R(y)]dμdμ. The integrand vanishes for |x|,|y| ≤ R; for |x−y| ≤ R it is ≤ C|x−y|^{1−s}/R, and for |x−y| ≥ R it is ≤ CR^{−s} on B(0,8R)². Hence, with the doubling property of R,
|C_R| ≤ CΘ_R+C(a')Σ_{q≤R}(q/R)q^{κ/2}⟨D_q⟩+C(a')R^{−s}M(64R), ⟨D_q⟩ = M(R)^{−1}∫_{B(0,8R)}D_q(x;ν_{8R})dν_{8R}(x).
By the Cauchy–Schwarz inequality R^{−κ}M(R)(Σ_q(q/R)q^{κ/2}⟨D_q⟩)² ≤ CΣ_{q≤R}(q/R)^bE_q(ν_{8R}), and this is absorbed as in 8.3 (after replacing R by 8R in the energies; for q ≥ ηR it is a top-scale term). So in (8.2) |C_R| may be replaced by Θ_R+R^{−s}M(64R).
*Conclusion.* With M(64R'_j) ≤ C R_j^g, (8.2) is at most C[R_j'^{−2σ}R_j^{3g}+R_j'^{−κ}(R_j'^{−s}R_j^g+R_j'/R_j)²R_j^g]. For R'_j = R_j^α the two terms in the bracket are equal, since α−1 = g−sα = (g−s)/(1+s), and both parts are R_j^{e+O(a')} with
e = 3g−2σα = [g(3+3s−2σ)−2σ]/(1+s) < 0.
For a' small the right side tends to 0. This contradicts the lower bound in 8.1. ∎
(The remark on the comparison with s/2 is correct: 2k/(3s+3−2k) > s/2 iff 3s²+3s−2ks−4k < 0; for k = 2, 3, 4 this is s < (1+√97)/6, s < (1+√17)/2, s < (5+√217)/6.)

## 9. Theorem 3 from Theorem 1

Let 1 < s < 4/3, d ≥ 3 (so s < d−1). For measures μ = ρdx, ρ ≥ 0 continuous with compact support, put A(μ) = sup_{supp μ}|R^sμ|, θ(μ) = sup_{x,r}r^{−s}μ(B(x,r)).

**Lemma 5 (Cotlar type).** sup_{ℝ^d}|R^sμ| ≤ C(A(μ)+θ(μ)).
*Proof.* R^sμ is continuous. Let x ∉ supp μ, r = dist(x,supp μ), x_0 ∈ supp μ with |x−x_0| = r. Then |R^sμ(x)−R^s(μ1_{B(x_0,2r)^c})(x_0)| ≤ ∫_{B(x_0,2r)}|x−y|^{−s}dμ+C∫_{B(x_0,2r)^c}r|x_0−y|^{−s−1}dμ ≤ Cθ. It remains to bound t_0 = 2r ↦ |R^s(μ1_{B(x_0,t_0)^c})(x_0)| for x_0 ∈ supp μ.
Let t_j = 4^jt_0 and B = 4^{2s}. Let j be the smallest index with μ(B(x_0,4t_j)) ≤ Bμ(B(x_0,t_j)) (it exists, since μ(B(x_0,t_0)) > 0 and μ(B(x_0,t_i)) ≤ θt_i^s). For i < j, μ(B(x_0,t_i)) ≤ B^{−(j−i)}θt_j^s, so ∫_{t_0<|x_0−y|<4t_j}|x_0−y|^{−s}dμ ≤ CθΣ_i(4^s/B)^{j−i}+Cθ ≤ Cθ. Therefore it suffices to bound R^s(μ1_{B(x_0,t)^c})(x_0) for one t ∈ [2t_j,4t_j]. For |z−x_0| ≤ t/2, |R^s(μ1_{B(x_0,t)^c})(z)−R^s(μ1_{B(x_0,t)^c})(x_0)| ≤ Cθ. Average over z with respect to μ on B(x_0,t/2):
|R^s(μ1_{B(x_0,t)^c})(x_0)| ≤ A+Cθ+μ(B(x_0,t/2))^{−1}|∫_{B(x_0,t/2)}R^s(μ1_{B(x_0,t)})dμ|.
By antisymmetry the last integral is ∬_{|z−x_0|<t/2≤|y−x_0|<t}K_s(z−y)dμdμ. Averaging over t ∈ [2t_j,4t_j], the set of t with |z−x_0| < t/2 ≤ |y−x_0| has length ≤ 2|y−z|, so the average is ≤ (C/t_j)∬_{B(x_0,4t_j)²}|z−y|^{1−s}dμdμ ≤ Cθμ(B(x_0,4t_j)) (s > 1). So for some t it is ≤ Cθμ(B(x_0,4t_j)) ≤ CBθμ(B(x_0,t/2)). ∎

*Proof of Theorem 3.* Otherwise there are μ_n with sup|R^sμ_n| = 1 and A(μ_n) ≤ 1/n. By (L5) and |R^sμ_n| ≤ 1, cr^{d−s−1}μ_n(B(x,r)) ≤ Cr^{d−1}, so θ(μ_n) ≤ C. By Lemma 5, θ(μ_n) ≥ c for large n. Choose (x_n,r_n) with r_n^{−s}μ_n(B(x_n,r_n)) ≥ c/2, and let ν_n = r_n^{−s}μ_n(x_n+r_n·). Then R^sν_n(y) = R^sμ_n(x_n+r_ny), ν_n is C-nice, ν_n(B(0,1)) ≥ c/2 and |R^sν_n| ≤ 1/n on supp ν_n. For f ∈ Lip_0(B(0,R)) with ‖f‖_Lip < 1: <R(fν_n),1>_{ν_n} = −∫f R^sν_ndν_n (continuous densities, Fubini), so its modulus is ≤ n^{−1}·2R·CR^s. Pass to a weakly convergent subsequence ν_n → ν. By (L4) (with R_k = R fixed), ν is reflectionless; ν is C-nice and ν(\bar B(0,1)) ≥ c/2. This contradicts Theorem 1. ∎
(The idea is the proof of Theorem 2.3 in [EN18]; there boundedness of the operator on L²(ν) is also proved, which is not needed here. If Theorem 1 holds for s ∈ (1,s_1), s_1 ≤ d−1, then so does Theorem 3.)

## 10. Theorem 5

See the final section of this report (to be completed).

## 11. Checks

`code_blind_A/check_theorem4.py` (identity (b), d = 3), `check_4c_d11.py` (phase bounds for d ≤ 11), outputs next to them.
