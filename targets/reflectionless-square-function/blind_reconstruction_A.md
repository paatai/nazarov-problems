Curated by Paata Ivanisvili

# Blind reconstruction A — `targets/reflectionless-square-function` (reflectionless measures for the s-Riesz transform)

Tuesday 22 December 2026, 02:41–04:38 PT (first version 04:11 PT). **Level 1**: only `blind_statements_A.md` was read. `blind_hints_A.md` was not opened.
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
| Theorem 5 (a) | **VALID**, complete proof (also Theorem 1 and Theorem 3 at s = 4/3) | 1 | Sections 10.1–10.3 |
| Theorem 5 (b) | **VALID**, complete proof | 1 | Section 10.4 (square function bound for the increments at σ = 2, plus a compactness lemma for δ_ν) |

*Mechanism.* For a reflectionless μ, R^sμ is constant on supp μ. The identity of Theorem 4 pairs R^s with the more singular R^{s'}, s' = s+κ. For the cut-off measure ν = χ_Rμ the left side ∫R^sν·R^{s'}ν dν only sees the smooth far field, which varies by O(1) over B(0,R); its size is R^{3s−2σ}, σ = s+κ/2, by symmetrization. The right side ∫Q_x(ν)dν is ≥ a fixed positive number for R large. If 3s < 2σ, this is a contradiction. One needs σ < k = ⌈s⌉, because for σ < k the small scales can be controlled (Theorem 2 (c)), and at σ = k flat k-planes are the obstruction. With k = 2 the condition 3s < 2σ < 4 is s < 4/3.

## 2. Conventions

s is the index of the reflectionless measure, 1 < s < d−1, s ∉ ℤ, k = ⌈s⌉ ≤ d−1. σ ∈ (s,k), κ = 2(σ−s) ∈ (0,2), s' = s+κ = 2σ−s < k+1 ≤ d. (So Theorem 4 is used with this s and κ.) Dyadic numbers: r, p, q, ρ ∈ 2^ℤ. C, c > 0 depend on d, s, σ, Λ, φ, L and are locally bounded for σ in compact subsets of [s,k); other dependencies are indicated.

For a finite positive measure ν with compact support:
D_r(x) = r^{−σ}ν(B(x,r)), E_r = E_r(ν) = ∫D_r²dν.

*Increments.* Let ζ ∈ C_c^∞(ℝ), ζ ≥ 0, ζ ≥ 1 on [−2,2], ζ_1 = ζ, ζ_2(u) = ζ(λu) where λ > 0 is chosen so that the Fourier transforms of ζ_1, ζ_2 have no common real zero (the zero sets are discrete). (Y_{lm}) as in Theorem 4. For L ∈ ℕ and a (signed) measure ν,
I_r^{i,lm}(x) = ∫|z−x|^{−σ}ζ_i'(log(|z−x|/r))Y_{lm}((z−x)/|z−x|)dν(z), J_r(x)² = J_r(x;ν)² = Σ_{i≤2,l≤L,m}|I_r^{i,lm}(x)|²,
Ψ_r(x) = ∫|z−x|^{−σ}ζ(log(|z−x|/r))dν(z).
Elementary facts (ν ≥ 0, finite, without atoms):
(2.1) r∂_rΨ_r = −c_dI_r^{1,00}; Ψ_r → 0 as r → ∞; Ψ_r ≤ CD_{Cr}; D_r(x) ≤ C∫_0^{2r}(q/r)^σΨ_q(x)dq/q (cover B(x,r) by the shells {q ≤ |z−x| ≤ 2q}; each has ν-measure ≤ Cq^σΨ_{q'} for all q' ∈ [q/2,2q]).
(2.2) For 0 < 2a < σ: D_ρ(x)² ≤ C_a∫_0^∞ min((r/ρ)^σ,(r/ρ)^{2a})J_r(x)²dr/r. (By (2.1), Ψ_q ≤ C∫_q^∞J_rdr/r ≤ C_a(∫_q^∞(r/q)^{2a}J_r²dr/r)^{1/2}; insert this in the last inequality of (2.1) and use Cauchy–Schwarz.)
(2.3) Let supp ν ⊂ B(0,A), x ∈ B(0,A), 0 < b < σ. Then Σ_{ρ≤4A}(ρ/A)^b(1+log(4A/ρ))D_ρ(x)² ≤ C_b∫_0^∞J_r(x)²dr/r. (Then J_r(x) = 0 for r ≥ CA. Insert (2.2) with 2a < b and sum over ρ; for each r ≤ CA the sum is dominated by ρ ≈ r.)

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
*Computation of m̃_l.* For −(s'−1) < Re ζ < 0 the convolution of |z|^{1−s'} with |z|^{−A}Y(z/|z|), A = d+1−s'−ζ, converges absolutely (Re A < d, Re(A+b) > d, b = s'−1), and by the Fourier transform (Hecke: F[|z|^{−A}Y_l] = i^{−l}π^{A−d/2}Γ((l+d−A)/2)/Γ((l+A)/2)·|·|^{A−d}Y_l) it equals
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
*arg k_l > 0:* for n ≥ 1, −h/2 < a_2+n < a_1+n; for n = 0, |a_2+h/2| < a_1+h/2, because a_1 > a_2 and a_1+a_2+h = l+d/2 > 0. So every term ω(a_2+n)−ω(a_1+n) is positive.
*arg k_l < π if s ≤ 3.* Then 1 < Δ ≤ 2. By monotonicity Σ_n[ω(a_2+n)−ω(a_2+n+Δ)] ≤ Σ_n[ω(a_2+n)−ω(a_2+n+2)] = ω(a_2)+ω(a_2+1).
If l ≥ 1, then a_2 > 0, and ω(x) = arctan(y/x)−arctan(y/(x+h)) < π/2 for x > 0. So the sum is < π.
If l = 0, then −1/2 < a_2 < 0 and ω(a_2)+ω(a_2+1) = arg N − arg D, N = (a_2+iy)(a_2+1+iy) = a_2(a_2+1)−y²+iy(1+2a_2), D = (a_2+h+iy)(a_2+h+1+iy). Re N < 0 < Im N, so arg N ∈ (π/2,π); a_2+h > 0, so arg D ∈ (0,π). Hence the sum is < π.
*arg k_l < π if s' ≥ d−3.* Then h ≤ 2, and the same argument with χ in place of ω (roles of h and Δ exchanged; monotonicity is used for x ≥ a_2+h > 0 only) gives the bound χ(a_2)+χ(a_2+1) < π.
*d ≤ 11.* If s > 3 and s' < d−3, then Δ, h > 2 and Δ+h = (d+2−κ)/2 < 6.5. For l ≥ 1, with g(x) = y/(x²+y²): ∫_0^1Σ_n(−g'(x+n+u))du = g(x), so arg k_l = ∫_0^h∫_0^ΔΣ_n(−g')(a_2+n+u+v)dudv ≤ Σ_{i<⌈h⌉}Σ_{j<⌈Δ⌉}∫_0^1g(a_2+i+j+u)du ≤ Σ_{i,j}[arctan((i+j+1)/y)−arctan((i+j)/y)] (the last step: decreasing in a_2 > 0). For the possible pairs (⌈h⌉,⌈Δ⌉) ∈ {(3,3),(3,4),(4,3),(4,4),(3,5),(5,3)} the maximum over y is 2.09, 2.31, 2.31, 2.61, 2.48, 2.48 (grid with step ≤ 0.01, Lipschitz in log y), all < π. For l = 0 I have only a numerical check: arg k_0 decreases from π at ξ = 0+ and stayed < π on a grid of d = 7,…,11, s, κ, ξ (`check_4c_d11.py`).
Since arg k_l ∈ (0,π), Im k_l(ξ) > 0 for ξ > 0. ∎

**3.4. Lemma 1.** *For every L there is C_L such that ∫_0^∞J_r(x;ρ)²dr/r ≤ C_LQ_x(ρ) for all x and all bounded ρ ≥ 0 with compact support; C_L is locally bounded for σ ∈ (s,k) and stays bounded as σ → s.*
*Proof.* Let m_{lm} be the image of |z−x|^{−σ}Y_{lm}dρ(z) under z ↦ log|z−x|; it is a finite measure and its Fourier transform is ρ̂_{lm} (centred at x). As a function of log r, I_r^{i,lm} is the convolution of m_{lm} with a reflection of ζ_i'. So by Plancherel ∫|I_r^{i,lm}|²dr/r = (2π)^{−1}∫|\hat{ζ_i'}|²|ρ̂_{lm}|²dξ. Now |\hat{ζ_i'}(ξ)|² ≤ C_M min(ξ²,|ξ|^{−M}) and it suffices that β_l(ξ) ≥ c_L min(ξ²,|ξ|^{−M}) for l ≤ L, M = d+2. On compact subsets of (0,∞) this follows from (c) and continuity (also at κ = 0). For ξ → ∞: arg k_l = ∫_0^h∫_0^ΔΣ_n(−g')(a_2+n+u+v)dudv ~ hΔ/y and |k_l| ≥ c|ξ|^{s'−d−1} by Stirling, so β_l ≥ c|ξ|^{s'−d−1}. For ξ → 0: if l = 0, arg k_0 = π−y(1/|a_2|+1/(a_2+h)−1/(a_2+1)−…)+O(y²) with a positive coefficient (1/|a_2| > 2 > 1/(a_2+1)), so β_0 ≥ cξ². If l ≥ 1, arg k_l ≥ ω(a_2)−ω(a_1) = ∫_{a_2}^{a_1}(−ω')dx ≥ cy for small y, arg k_l stays away from π, and |k_l| ≥ c; so β_l ≥ cξ², uniformly also when a_2 = κ/4 → 0 (l = 1). ∎

## 4. The main inequality

Let φ ∈ C_c^∞(B(0,¼)) be radial, ∫φ = 1, φ_ε = ε^{−d}φ(·/ε), ν_ε = ν∗φ_ε, G_ε = K_{s'}∗φ_ε∗ν ∈ C^∞ (bounded with all derivatives), and
T_ε(ν) = ½∬K_s(y−x)·(G_ε(y)−G_ε(x))dν(x)dν(y)
(absolutely convergent if ν is nice, since s > 1). Let θ = 1−κ/2, θ' = 1+κ/2 (> κ, since κ < 2), w(τ) = τ^{θ'} for τ ≤ 1 and τ^{−θ} for τ ≥ 1.

**Proposition 1.** *Let ν be nice with compact support, L ∈ ℕ, 0 < ε ≤ 1. Then with C_0 = C_0(φ,ζ)*
c∫_{C_0ε}^∞∫J_r(x;ν)²dν(x)dr/r ≤ T_ε(ν)+CΣ_rw(r/ε)E_r(ν).  (M)

**Lemma 2.** |∫Q_x(ν_ε)dν_ε(x)−T_ε(ν)| ≤ CΣ_rw(r/ε)E_r(ν).
*Proof.* By Theorem 4 (a), ∫Q_xdν_ε = ∫R^sν_ε·R^{s'}ν_εdν_ε, and R^{s'}ν_ε = G_ε. So both quantities are trilinear in ν: with the kernels
𝓛(a,b,c) = ⟨K_s(b+v−a−u)·K_{s'}(b+v−c−w)⟩ (average over φ_ε(u)φ_ε(v)φ_ε(w)dudvdw) and 𝓔(a,b,c) = K_s(b−a)·K_{s'}^{(ε)}(b−c), K_{s'}^{(ε)} = K_{s'}∗φ_ε.
Decompose with a smooth dyadic partition of unity: |b−a| ~ p, p ∈ 2^ℤ, and |b−c| ~ q for q ≥ ε, with one further piece |b−c| ≤ ε, denoted by q = ε. For fixed p, q everything is absolutely convergent (for 𝓔: p > 0).
*Symmetrization.* For p ≤ q exchange a and b: 𝓔 becomes ½χ_p(b−a)K_s(b−a)·[(χ_qK^{(ε)}_{s'})(b−c)−(χ_qK^{(ε)}_{s'})(a−c)]. Since |∇(χ_qK^{(ε)}_{s'})| ≤ Cq^{−s'−1} (q ≥ ε), it is at most Cp^{1−s}q^{−s'−1} on |b−a| ≤ 2p, |b−c| ≤ 4q. For 𝓛 exchange also u and v (φ is even): the bracket has the arguments b−c+v−w and a−c+u−w, at a distance ≤ p+ε, and we get the bound C(p+ε)^{1−s}q^{−s'−1} ≤ Cp^{1−s}q^{−s'−1}. For p > q (then p > ε) exchange b and c (and v, w in 𝓛): the bounds are Cqp^{−s−1}q^{−s'}.
The measure of {|b−a| ≤ 2p, |b−c| ≤ 4q} is at most Cp^σq^σ∫D_{4p}D_{4q}dν. Since s'−σ = σ−s = κ/2, the weights are
(p/q)^{1+κ/2} for p ≤ q and (q/p)^{1−κ/2} for p > q, times ∫D_{4p}D_{4q}dν ≤ ½(E_{4p}+E_{4q}), q ≥ ε.
*Difference for p, q ≥ Cε.* For fixed w, the symmetrized kernels are functions F(u,v) of the shifts, with F(0,0) the kernel of 𝓔. φ is even, so the first order terms cancel, and the second derivatives gain a factor (ε/min(p,q))². This gives the weight (ε/p)²(p/q)^{1+κ/2} for p ≤ q and (ε/q)²(q/p)^{1−κ/2} for p > q. Summation over the other index gives at scale r ≥ ε at most C(ε/r)^{1−κ/2}.
*p or q of order ε.* Both kernels are estimated as above. If p ≤ Cε, the weight (p/q)^{1+κ/2} ≤ (p/ε)^{1+κ/2}(ε/q)^{1+κ/2} gives w(p/ε) for E_{4p} and w(q/ε) for E_{4q}. If q = ε < p, the weight (ε/p)^{1−κ/2} gives w. The sums over p → 0 converge for nice ν because E_r ≤ Cr^{−κ} for r ≤ 1 and θ' > κ.
Finally, the sum over (p,q) of the partially symmetrized pieces of 𝓔 is T_ε(ν): for the truncation |b−a| ≥ p_0 this is clear (Fubini), and both sides converge as p_0 → 0. ∎

*Proof of Proposition 1.* By Lemma 1 (at the points x+u, x ∈ supp ν, |u| ≤ ε/4) and ν_ε = ν∗φ_ε:
C_L∫Q_xdν_ε ≥ ∫∫φ_ε(u)∫_0^∞J_r(x+u;ν_ε)²dr/r du dν(x).
For r ≥ C_0ε the kernel of I_r^{i,lm} is smooth at scale r, so |I_r^{i,lm}(x+u;ν_ε)−I_r^{i,lm}(x;ν)| ≤ C(ε/r)D_{Cr}(x). Hence the right side is at least ½∫_{C_0ε}^∞∫J_r(x;ν)²dνdr/r−CΣ_{r≥ε}(ε/r)²E_{Cr}. Use Lemma 2. ∎

## 5. A measure is not nearly homogeneous of a non-integer degree

**Lemma 3.** *Let I ⊂ (k−1,k) be compact. There are N, L ∈ ℕ, δ > 0 such that for σ ∈ I, every finite ν ≥ 0 with compact support and every r_0 > 0: if E_{2^ir_0} ≤ 2E_{r_0} for |i| ≤ N, then ∫_{2^{−N}r_0}^{2^Nr_0}∫J_r²dνdr/r ≥ δE_{r_0}.*
*Proof.* Both sides are cubic in ν and scale in the same way under dilations; let r_0 = 1, E_1 > 0. If the lemma fails, there are σ_n → σ ∈ I and ν_n with E_{2^i}(ν_n) ≤ 2E_1(ν_n) for |i| ≤ n, but ∫_{2^{−n}}^{2^n}∫J_r²dν_ndr/r ≤ 4^{−n}E_1(ν_n) with L = n.
*Localization.* For the cubes Q of a grid of side 1/(4√d), centres x_Q, let a(Q) = ∫_QD_1²dν_n, b(Q) = Σ_{|i|≤n}(1+|i|)^{−2}∫_{B(x_Q,12)}D_{2^i}²dν_n, e(Q) = ∫_{B(x_Q,12)}∫_{2^{−n}}^{2^n}J_r²(dr/r)dν_n. Then Σa(Q) = E_1, Σb(Q) ≤ C_dE_1, Σe(Q) ≤ C_d4^{−n}E_1. So there is Q with a(Q) > 0, b(Q) ≤ Ca(Q), e(Q) ≤ C4^{−n}a(Q). Translate so that x_Q = 0 and put λ_n = a(Q)^{−1/3}ν_n. Then
∫_QD_1²dλ_n = 1, ∫_{B(0,12)}D_{2^i}²dλ_n ≤ C(1+|i|)² (|i| ≤ n), ∫_{B(0,12)}∫_{2^{−n}}^{2^n}J_r²(dr/r)dλ_n ≤ C4^{−n}.  (5.1)
Every grid cube Q' ⊂ B(0,12) lies in B(y,1) for y ∈ Q', so λ_n(Q')³ ≤ ∫_{Q'}D_1²dλ_n ≤ C; hence λ_n(B(0,11)) ≤ C, D_1 ≤ C on Q, and by the first part of (5.1) λ_n(Q) ≥ c. For 1 ≤ i ≤ n, (5.1) gives y ∈ Q with D_{2^i}(y) ≤ C(1+i), so λ_n(B(0,2^i−1)) ≤ C(1+i)2^{iσ_n}.
*Limit.* So a subsequence converges weakly to a measure λ with λ(\bar Q) ≥ c. λ has no atom in B(0,11): if λ({z}) = m > 0, then for small dyadic τ and large n, λ_n(B(z,τ)) ≥ m/2, and ∫_{B(0,12)}D_{2τ}²dλ_n ≥ (m/2)³(2τ)^{−2σ_n}, which contradicts (5.1) for small τ.
*Good points.* Let 𝒢_n = {y ∈ B(0,10): ∫_{2^{−n}}^{2^n}J_r(y;λ_n)²dr/r ≤ 2^{−n}D_1(y)²}. By (5.1), ∫_{B(0,10)∖𝒢_n}D_1²dλ_n ≤ C2^{−n}. The set {y ∈ B(0,10): D_1(y) < η} is covered by at most C balls B(y',½) centred at its points, each of λ_n-measure < η. So λ_n(B(0,10)∖𝒢_n) ≤ Cη+C2^{−n}η^{−2} → 0 (n → ∞, then η → 0), and every z ∈ Z := supp λ∩B(0,9) is a limit of points z_n ∈ 𝒢_n. As D_1(z_n;λ_n) ≤ C and r ↦ I_r^{i,lm}(z_n;λ_n) is equicontinuous in log r (locally in r), J_r(z_n;λ_n) → 0 for every r > 0. The kernels of I_r^{i,lm} are continuous with compact support in ℝ^d∖{0}, so I_r^{i,lm}(z;λ) = 0 for z ∈ Z, all r > 0, i, l, m.
*Homogeneity around z ∈ Z.* Let m_{lm} be the image of |z'−z|^{−σ}Y_{lm}((z'−z)/|z'−z|)dλ(z') under z' ↦ log|z'−z|. Since I^{1,00} = 0, Ψ_r(z) = c_z is constant in r, and by (2.1) (no atom at z) λ(B(z,r)) ≤ Cc_zr^σ for all r. So m_{00} is bounded on unit intervals, hence tempered, and |m_{lm}| ≤ C_lm_{00}. The equations I^{i,lm} = 0 say that m_{lm} convolved with a reflection of ζ_i' vanishes, i = 1, 2; so \hat m_{lm} is supported where ξ\hatζ_1(±ξ) and ξ\hatζ_2(±ξ) both vanish, i.e. at ξ = 0, and ξ\hat m_{lm} = 0 near 0. So m_{lm} = c_{lm}du. Consequently the measures λ(z+A) and t^{−σ}λ(z+tA) have the same m_{lm} for all l, m, and (spherical harmonics are dense in C(S^{d−1}), no atom at z) λ(z+tA) = t^σλ(z+A) for all Borel sets A and t > 0.
*Conclusion.* Z is not empty. If Z = {z}, then supp λ = {z} by homogeneity, and λ would have an atom. So Z has at least two points. For z_1, z_2 ∈ Z, combining the dilations about z_1 and z_2, λ is invariant under the translations by (1−1/t)(z_2−z_1), t > 0. The translations that preserve λ form a closed subgroup of ℝ^d, so it contains the linear span V of Z−z_1. If w ∈ supp λ, then z_1+t(w−z_1) ∈ supp λ for t > 0, and for small t it lies in Z; so w ∈ z_1+V. Hence λ = cH^{dim V} on z_1+V, and homogeneity about z_1 gives σ = dim V ∈ ℤ, a contradiction, since σ ∈ I. ∎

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

Fix R and ν = ν_R; E_j := E_{2^{−j}}^{(σ)}(ν), j ∈ ℤ, 𝓘_j := ∫_{2^{−j−1}}^{2^{−j}}∫J_r²dνdr/r (these depend on σ). E_j ≤ 2^{2σj}ν(ℝ^d)³ (since D_r ≤ r^{−σ}ν(ℝ^d)), so E_j → 0 geometrically as j → −∞; for j ≥ 0, E_j ≤ C(ν)2^{κj} because D_r ≤ Λr^{s−σ}.

**Lemma 4 (gap).** *Let I ⊂ (k−1,k) be compact. There is γ_0 = γ_0(I,Λ) > 0 such that for σ ∈ I, σ > s: if limsup_{j→∞}j^{−1}log_2E_j < γ_0, then Σ_jE_j < ∞.*
*Proof.* Let N, L, δ be as in Lemma 3 and use (M) with this L. By (6.2) (with η = 1) and (M) with ε = 2^{−n}, for all n ≥ 0
Σ_{j≤n−c_0}𝓘_j ≤ A+CΣ_jw_{n−j}E_j, w_i = 2^{−θi} (i ≥ 0), 2^{θ'i} (i < 0),  (7.1)
where A = A(ν) < ∞: the terms (ρ/R)^b(1+log)E_ρ in (6.2) have a convergent sum when the growth rate of E_j is < b, and they are fixed (not depending on n). (Choose γ_0 < b/2.)
Suppose S_n = Σ_{j≤n}E_j → ∞ and the growth rate λ of E_j is < γ_0. Let λ_1 = 1/N, and let 0 < δ_1 ≪ θ_1 ≪ 1 ≪ m_0 be chosen below, depending on λ_1, c, C, θ, θ', δ, N.
*Choice of n.* Let 𝓐 be the set of n such that log_2S_{n+m} ≤ log_2S_n+2δ_1m for all m ≥ 0 (right maxima of log_2S_n−2δ_1n), and 𝓑 the set of n with log_2S_n−log_2S_{n−m_0} > θ_1. Since log_2S_n ≤ λ'n+C with λ' slightly larger than λ, a count shows that 𝓐 has density ≥ 1−λ'/δ_1−o(1) in [K,2K] (put G(n) = log_2S_n−2δ_1n; G(n+1)−G(n) ≥ −2δ_1, and if n < n' are consecutive elements of 𝓐, then G(n+1) ≤ G(n'), so G(n)−G(n') ≤ 2δ_1; the total decrease of G over [K,2K] is at least 2(δ_1−λ')K−C), while 𝓑 has density ≤ 2m_0λ'/θ_1+o(1). If γ_0 is small enough, 𝓐∖𝓑 is infinite. Take n ∈ 𝓐∖𝓑 large. Then:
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

**8.3. Refined error for Theorem 2.** Let M(R) = μ(B(0,R)), Θ_R = Σ_{i≥0}2^{−i}(2^iR)^{−s}M(2^{i+4}R), and
X(R) = ∫_0^∞∫J_r(x;ν_R)²dν_R(x)dr/r. By (8.1), X(R) ≤ C(Λ)R^s.
*(i) Local densities in V.* For y, z ∈ B(0,2R), ρ = |y−z| ≤ R,
|V(y)−V(z)| ≤ C(ρ/R)[Θ_R+|C_R|+Σ_{ρ≤q≤8R}q^{κ/2}(D_q(y)+D_q(z))]+(C/R)Σ_{q≤ρ}q^{1+κ/2}(D_q(y)+D_q(z)),
D_q = D_q(·;ν_{64R}). (For F_R: |∇F_R| ≤ CΘ_R/R. For H_R: the estimates in the proof of Proposition 2, with ∫_{|x−y|~q}|x−y|^{−s}dμ(y) ≤ Cq^{−s}μ(B(x,2q)) = Cq^{κ/2}D_{2q}(x).)
*(ii)* Insert this in ½∬|V(y)−V(z)||K^{(ε)}_{s'}(y−z)|dν_Rdν_R. With E'_q = ∫_{B(0,2R)}D_q(·;ν_{64R})²dμ the terms with D_q give Σ_{ρ≤q}(ρ/R)(q/ρ)^{κ/2}∫D_ρD_q+Σ_{q≤ρ}(q/R)(q/ρ)^{κ/2}∫D_ρD_q ≤ CΣ_{q≤8R}(q/R)^bE'_q, and the terms with Θ_R+|C_R| give ≤ CΣ_{q≤8R}(q/R)^bE'_q+CR^{−κ}(Θ_R+|C_R|)²M(2R) (b = 1−κ/2). For q ≤ ηR, 0 < η ≤ 1, (2.3) for ν_{64R} gives Σ_{q≤ηR}(q/R)^bE'_q ≤ Cη^{b/2}X(64R); for ηR ≤ q ≤ 8R, E'_q ≤ C(ηR)^{−2σ}M(64R)³. As in 8.1,
X(R) ≤ Cη^{b/2}X(64R)+C_ηR^{−2σ}M(64R)³+CR^{−κ}(Θ_R+|C_R|)²M(2R).  (8.2)
*(iii) The constant C_R.* From P_δ = C_δ−T̄_δ−F_δ and (2.4), with f = χ_R/∫χ_Rdμ,
C_R = ∫F_Rf dμ+lim_δ∫P_δf dμ, ∫P_δχ_Rdμ = ½∬K_δ(x−y)[χ_{4R}(y)χ_R(x)−χ_{4R}(x)χ_R(y)]dμdμ.
The bracket is ≤ C min(1,|x−y|/R) and supported in B(0,8R)². So, if M(64R) ≤ BM(R),
|C_R| ≤ CΘ_R+C_BΣ_{q≤16R}q^{κ/2}min(1,q/R)⟨D_{2q}⟩, ⟨D⟩ = M(8R)^{−1}∫_{B(0,8R)}D(x;ν_{64R})dμ(x).
By Cauchy–Schwarz and Jensen, R^{−κ}M(2R)(Σ_qq^{κ/2}min(1,q/R)⟨D_{2q}⟩)² ≤ CΣ_{q≤16R}min(1,q/R)^{1+κ/2}∫_{B(0,8R)}D_{2q}(x;ν_{64R})²dμ, and this is estimated as in (ii). Hence, if M(64R) ≤ BM(R),
X(R) ≤ C_Bη^{b/2}X(64R)+C_{B,η}[R^{−2σ}M(64R)³+R^{−κ}Θ_R²M(8R)],  (8.3)
with C_{B,η} ≤ C_Bη^{−C}.
*(iv) Iteration.* Let n ∈ ℕ, a > 0, and M(64^{i+1}R) ≤ BM(64^iR) for 0 ≤ i < n. Use (8.3) with η = R^{−a} for R, 64R, …, 64^{n−1}R, and X(64^nR) ≤ C(64^nR)^s:
X(R) ≤ C_{B,n}(R^{s−nab/2}+R^{Ca}max_{i<n}err(64^iR)), err(R) = R^{−2σ}M(64R)³+R^{−κ}Θ_R²M(8R).  (8.4)

**8.4. Theorem 2 (b).** Suppose M(R) ≤ C_gR^g for R ≥ 1, g < 2k/3. If g ≥ s, then s < 2k/3, and (8.1) with 3s/2 < σ < k contradicts the lower bound in 8.1. Let g < s and σ ∈ (max(s,3g/2),k). Then Θ_R ≤ CR^{g−s} and err(R) ≤ CR^{3g−2σ} (because κ+2s = 2σ). Choose a with 2Ca < 2σ−3g, then n with nab/2 > s+1. For B large, there are R_m → ∞ with M(64^{i+1}R_m) ≤ BM(64^iR_m) for 0 ≤ i < n; otherwise M(64^nR) > BM(R) for all large R, and M would grow faster than R^g. So X(R_m) → 0, which contradicts the lower bound in 8.1. ∎

**8.5. Theorem 2 (a).** Suppose M(R_j) ≤ C_gR_j^g, R_j → ∞, g < 2k/(3s+3−2k). If g ≥ s, then (3s−2k)(s+1) < 0, i.e. s < 2k/3, and we conclude as in 8.4. Let g < s; choose σ < k with g < 2σ/(3s+3−2σ), and put α = (1+g)/(1+s) < 1. Let a, a' > 0 be small and n large. For B = B(n,a') large there is, for every large j, R'_j ∈ [R_j^{α−a'},64^{−n}R_j^α] with M(64^{i+1}R'_j) ≤ BM(64^iR'_j), 0 ≤ i < n (otherwise M(R_j^α) ≥ R_j^{g+1}). For R = 64^iR'_j, i < n, all radii 64R, …, R_j satisfy M ≤ C_gR_j^g, and M(q) ≤ Λq^s for q ≥ R_j. So Θ_R ≤ C(R^{−s}R_j^g+R/R_j), and
err(R) ≤ C[R^{−2σ}R_j^{3g}+R^{−κ}(R^{−s}R_j^g+R/R_j)²R_j^g] ≤ CR_j^{e+Ca'}, e = 3g−2σα = [g(3s+3−2σ)−2σ]/(1+s) < 0;
at R = R_j^α both terms in the inner bracket are R_j^{(g−s)/(1+s)}, and the two summands have the same exponent e since κ+2s = 2σ. By (8.4) with a, a' small and n large, X(R'_j) → 0, a contradiction to the lower bound in 8.1. ∎
(The remark on the comparison with s/2 is correct: 2k/(3s+3−2k) > s/2 iff 3s²+(3−2k)s−4k < 0; for k = 2, 3, 4 this is s < (1+√97)/6, s < (1+√17)/2, s < (5+√217)/6.)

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

**10.1. The square function at σ = 2.** *Let 1 < s < 2, μ Λ-nice and reflectionless, L ∈ ℕ. With J_r^{(2)} the increments for σ = 2 (l ≤ L), for all R > 0*
∫_0^∞∫J_r^{(2)}(x;ν_R)²dν_R(x)dr/r ≤ C(d,s,Λ,L)R^{−2(2−s)}μ(B(0,2R)).  (10.1)
*Proof.* Both sides scale in the same way (for μ_R = R^{−s}μ(R·)), so let R = 1. Let σ_0 ≤ σ < 2, σ_0 ∈ (s,2) fixed. By (7.2) (with k = 2) and 8.1, without estimating M_R = ν_R(ℝ^d) by CΛR^s,
∫_0^∞∫J_r^{(σ)}(x;ν_1)²dν_1dr/r ≤ C M_1, with C independent of σ ∈ [σ_0,2):
the constants in Lemma 1 (κ ≤ 4−2s < 2), Lemma 2 (θ = 1−κ/2 ≥ s−1), (6.2) (b ≥ s−1; s' ≤ 4−s < 3 ≤ d) and (2.3) are uniform on [σ_0,2]; Lemmas 3 and 4 are used only for the qualitative statement (7.2). As σ → 2, J_r^{(σ)}(x;ν_1) → J_r^{(2)}(x;ν_1) for all x and r > 0 (the kernels have compact support in ℝ^d∖{0}). Use Fatou's lemma. ∎
(This is Theorem 5 (b) with J_r^{(2)} in place of δ_ν.)

**10.2. Theorem 1 at s = 4/3.** Let s = 4/3, μ ≠ 0 Λ-nice and reflectionless; σ = 2, κ = 4/3. By (10.1), for R ≥ 1
X_2(R) := ∫∫J_r^{(2)}(x;ν_R)²dν_Rdr/r ≤ CR^{−4/3}M(2R) ≤ C.  (10.2)
For |x| ≤ R/2, r ≤ cR we have J_r^{(2)}(x;ν_R) = J_r^{(2)}(x;μ); so Y := ∫_0^∞∫J_r^{(2)}(x;μ)²dμdr/r ≤ C < ∞.
*Claim: R^{−4/3}M(R) → 0 as R → ∞.* With σ = 2, D_{4R}(x) ≥ (4R)^{−2}M(R) for |x| ≤ R. (2.2) holds for μ, because Ψ_r(x) ≤ CD_{Cr}(x) ≤ CΛr^{−2/3} → 0 as r → ∞; so for 0 < a < 1/3 and A ≥ 1,
cR^{−4}M(R)³ ≤ ∫_{B(0,R)}D_{4R}²dμ ≤ C∫_{B(0,R)}∫_0^∞min((r/R)²,(r/R)^{2a})J_r(x;μ)²dr/rdμ ≤ CA^{−2}Y+CA^{2a}∫_{R/A}^∞∫J_r(x;μ)²dμdr/r+C(Λ)M(R)R^{−4/3}A^{2a−4/3}.
(For r ≥ AR use J_r(x)² ≤ C D_{Cr}(x)² ≤ C r^{−4/3}.) As R → ∞ the middle term tends to 0; then let A → ∞. So R^{−4}M(R)³ → 0. ∎
By the claim and (10.2), X_2(R) → 0. On the other hand X_2(R) ≥ c_0 > 0 for R ≥ R_0, as in 8.1 (with σ = 2: if J_r^{(2)}(x;μ) = 0 for μ-a.e. x and all r, then Ψ_r(x) is constant in r and → 0 as r → ∞). This is a contradiction, so Theorem 1 also holds for s = 4/3. ∎

**10.3. Theorem 5 (a).** *Compactness in s.* Suppose there are s_n → 4/3, s_n > 4/3 (s_n < 3/2), and measures μ_n ≠ 0 that are nice and reflectionless for the s_n-Riesz transform. Let Λ_n = sup_{x,r}r^{−s_n}μ_n(B(x,r)) ∈ (0,∞) and choose (x_n,r_n) with r_n^{−s_n}μ_n(B(x_n,r_n)) ≥ Λ_n/2. The measures \tildeμ_n = Λ_n^{−1}r_n^{−s_n}μ_n(x_n+r_n·) are 1-nice (exponent s_n), reflectionless for R^{s_n}, and \tildeμ_n(B(0,1)) ≥ ½. A subsequence converges weakly to μ; μ(B(x,r)) ≤ liminf\tildeμ_n(B(x,r)) ≤ r^{4/3} and μ(\bar B(0,1)) ≥ ½.
*μ is reflectionless for s = 4/3.* Let f ∈ Lip_0(B(0,ρ)), ∫f dμ = 0, η_0 ∈ Lip_0 with ∫η_0dμ ≠ 0, and f_n = f−(∫f d\tildeμ_n/∫η_0d\tildeμ_n)η_0; then ∫f_nd\tildeμ_n = 0 and f_n → f in Lip_0(B(0,ρ')). With ψ = 1 on B(0,2ρ'), <R^{s_n}(f_n\tildeμ_n),1> = <R^{s_n}(f_n\tildeμ_n),ψ>+∫[∫K_{s_n}(x−y)f_n(y)d\tildeμ_n(y)](1−ψ(x))d\tildeμ_n(x) = 0. In the first term the integrand K_{s_n}(x−y)·½[f_n(y)ψ(x)−ψ(y)f_n(x)] is ≤ C|x−y|^{1−s_n} near the diagonal (whose integral over |x−y| < τ is ≤ Cτ uniformly, since s_n > 1) and converges uniformly off the diagonal; so it converges to <R^{4/3}(fμ),ψ>_μ. In the second one, |∫K_{s_n}(x−y)f_n d\tildeμ_n(y)| ≤ C|x|^{−s_n−1} for |x| ≥ 2ρ' (∫f_nd\tildeμ_n = 0), and ∫_{|x|>T}|x|^{−s_n−1}d\tildeμ_n ≤ CT^{−1}; so it converges too. Hence <R^{4/3}(fμ),1>_μ = 0. By 10.2, μ = 0, a contradiction.
Therefore there is η_d > 0 (we may take 4/3+η_d < d−1) such that for 1 < s < 4/3+η_d every nice reflectionless measure for R^s is zero, and by Section 9 Theorem 3 holds for these s. ∎

**10.4. Theorem 5 (b).** Let σ = 2; D_r(x) = r^{−2}ν(B(x,r)), J_r = J_r^{(2)} (with L harmonics). Write δ(x,r) = δ_ν(x,r), Δ_r = Δ_r(ν) = ∫δ(x,r)²dν(x), a = 1/8. By (10.1) it suffices to prove
∫∫_0^∞δ_ν(x,r)²(dr/r)dν(x) ≤ C∫∫_0^∞J_r(x;ν)²(dr/r)dν(x) for ν = ν_R.  (10.3)

*Facts about δ.* (F1) δ(x,r)² ≤ 2N_ν(x,r)² (take c = 0), and N_ν(x,r) ≤ CΣ_{i≥0}2^{−6i}D_{2^ir}(x). (F2) δ(x,r) ≤ Cδ(x,2r), since ν^{x,r}(f) = 4ν^{x,2r}(f(2·)) and f(2·) ∈ C𝓕 for f ∈ 𝓕. (F3) Let (c(x,r),L(x,r)) be a minimizer (it exists: the norm is unbounded as c → ∞). Testing with a radial bump φ_0 ≥ 0, φ_0 = 1 on B(0,1), which has the same integral over all planes L: D_r(x) ≤ C(c(x,r)+δ(x,r)), c(x,r) ≤ C(D_{2r}(x)+δ(x,r)), |c(x,r)−c(x,2r)| ≤ C(δ(x,r)+δ(x,2r)); hence D_{2^i}(x) ≤ C(D_{2^{i'}}(x)+Σ_{j between i and i'}δ(x,2^j)). (F4) ‖c_1H²_{L_1}−c_2H²_{L_2}‖_* ≥ c(|c_1−c_2|+min(c_1,c_2)dist(L_1,L_2)).

**Lemma 6.** *For every η > 0 there are K, L such that for every finite ν ≥ 0 with compact support*
Δ_1(ν) ≤ K∫_{1/K}^K∫J_r(x;ν)²dνdr/r+ηΣ_{i∈ℤ}2^{−a|i|}Δ_{2^i}(ν).  (10.4)

*Proof of (10.3) from Lemma 6.* By scaling, (10.4) holds at every scale 2^{−j} in place of 1. Let ν = ν_R and S_m = Σ_{j≤m}Δ_{2^{−j}}. By (F1), Δ_r ≤ CΣ_{i≥0}2^{−6i}E^{(2)}_{2^ir}, and E^{(2)}_r = r^{−2(2−σ)}E^{(σ)}_r with ΣE^{(σ)}_r < ∞ for σ < 2 (by (7.2)); so Δ_{2^{−j}} ≤ C_σ2^{2(2−σ)j} for j ≥ 0 and every σ < 2: the growth rate of Δ_{2^{−j}} as j → ∞ is 0. (For j → −∞, Δ_{2^{−j}} ≤ C2^{4j}.) Choose η with 4ηΣ_i2^{−a|i|} ≤ 1. Summing (10.4) over the scales 2^{−j}, j ≤ m,
S_m ≤ C_K∫∫J²+¼S_m+ηCΣ_{i>m}2^{−a(i−m)}Δ_{2^{−i}}.
If S_m is bounded, let m → ∞: S_∞ ≤ C∫∫J². If S_m → ∞, then as in the proof of Lemma 4 (growth rate 0) there are arbitrarily large m with S_{m+i}−S_m ≤ (2^{2δ_1i}−1)S_m for all i ≥ 0, δ_1 as small as we like; by Abel summation the last sum is ≤ Cδ_1S_m, so S_m ≤ C∫∫J² for arbitrarily large m, a contradiction with S_m → ∞. So S_∞ ≤ C∫∫J². With (F2), ∫_0^∞δ(x,r)²dr/r ≤ CΣ_jδ(x,2^{−j})². ∎

*Proof of Lemma 6.* Suppose the lemma fails for some η: there are ν_n with Δ_1(ν_n) = 1 (both sides are cubic in ν), ∫_{1/n}^n∫J_r²dν_ndr/r ≤ 1/n with L = n, and Σ_i2^{−a|i|}Δ_{2^i}(ν_n) ≤ 1/η.
*Localization.* For the cubes Q of a grid of side 1/(4√d), centres x_Q, put a(Q) = ∫_Qδ(·,1)²dν_n and b(Q) = Σ_{Q'}(1+dist(Q,Q'))^{−d−1}[Σ_{i∈ℤ}2^{−2a|i|}∫_{Q'}δ(·,2^i)²dν_n+n∫_{Q'}∫_{1/n}^nJ_r²(dr/r)dν_n]. Since Σa(Q) = 1 and Σb(Q) ≤ C_η, there is Q with a(Q) > 0, b(Q) ≤ C_ηa(Q). Translate to x_Q = 0 and let λ_n = a(Q)^{−1/3}ν_n. Then for ρ ≥ 1 and i ∈ ℤ
∫_Qδ(·,1)²dλ_n = 1, ∫_{B(0,ρ)}δ(·,2^i)²dλ_n ≤ C2^{2a|i|}ρ^{d+1}, ∫_{B(0,ρ)}∫_{1/n}^nJ_r²(dr/r)dλ_n ≤ Cρ^{d+1}/n  (10.5)
(δ, J for λ_n).
*Mass near Q.* m_n := λ_n(B(0,¼)) ≥ c. Otherwise D_{1/8} ≤ 64m_n → 0 on Q (along a subsequence). For y ∈ Q, D_{2^i}(y)² ≤ C_i(D_{1/8}(y)²+∫_{c_ζ}^{2^{i+2}}J_r(y)²dr/r) for i ≤ i_0 (by (2.1), starting from Ψ_{c_ζ}(y) ≤ CD_{1/8}(y)), and D_{2^i}(y) ≤ C(D_{1/8}(y)+Σ_{−3≤j≤i}δ(y,2^j)) for i > i_0 (F3). With (F1) and (10.5), ∫_Qδ(·,1)²dλ_n ≤ C_{i_0}(m_n³+1/n)+C2^{−5i_0}, which is < 1 for large i_0, n.
*A base point.* Put ε_n = m_n^{−1/2} ≤ C. Averaging over B(0,¼) with respect to λ_n, (10.5) gives x_0 ∈ supp λ_n∩B(0,¼) with
δ(x_0,2^i)² ≤ C2^{5a|i|/2}ε_n² for all i ∈ ℤ.  (10.6)
Let c_n = c(x_0,1), L_0 = L(x_0,1). By (F3), (F4), c(x_0,2^i) = c_n+O(2^{5a|i|/4}(1+|i|)ε_n), and dist(L(x_0,2^i),L_0) ≤ C2^{5a|i|/4}(1+|i|)ε_n/c_n as long as this is ≤ c. Pass to a subsequence with c_n bounded (Case A) or c_n → ∞ (Case B).

*Case A.* By (F3), D_{2^i}(x_0) ≤ C2^{5a|i|/4}(1+|i|), so λ_n is locally bounded, λ_n(B(0,ρ)) ≤ Cρ^{2+5a/4}(1+log ρ) for ρ ≥ 1, and a subsequence converges weakly to λ. *No atoms:* if λ({z}) = m > 0, then for small r = 2^{−i}, large n and y in a ball B(z,τr) of λ_n-measure ≥ m/2, λ_n^{y,r} is within o(1)·m/r² of the point mass (m/r²)δ_0 in B(0,10) (since λ(B(z,ρ)) → m as ρ → 0). Testing with f(w) = τ²φ_0(w/τ) if c(y,r) ≤ c_1m/(τ²r²), and with φ_0 otherwise, one gets δ(y,r) ≥ c_τm/r²; so ∫_{B(z,1)}δ(·,r)²dλ_n ≥ c_τm³r^{−4}, which contradicts (10.5) for small r (2a < 4). By (10.5), λ_n({y ∈ B(0,ρ): ∫_{1/n}^nJ_r²dr/r > n^{−1/2}}) → 0 for every ρ, so (as in Section 5) I_r^{i,lm}(z;λ) = 0 for all z ∈ supp λ, r, i, l, m, and λ is homogeneous of degree 2 about every z ∈ supp λ. By the end of the proof of Lemma 3, λ = 0 or λ = cH² on an affine 2-plane P. *Limit of δ:* if y_n → y ∈ supp λ, y_n ∈ supp λ_n, then limsup δ_{λ_n}(y_n,1) ≤ δ_λ(y,1) = 0 (𝓕 is precompact in C(B(0,ρ)), and the tails are uniformly small because of the growth bound 2+5a/4 < 8); outside every neighbourhood of supp λ, λ_n(Q∖…) → 0 and δ ≤ CN ≤ C on Q. So ∫_Qδ(·,1)²dλ_n → 0, a contradiction to (10.5).

*Case B: c_n → ∞.* By (F3) c_n ≥ cm_n−Cε_n (B(0,¼) ⊂ B(x_0,1)), so ε_n²c_n ≥ c for large n, and ε_n/c_n → 0. Choose coordinates with x_0 = 0, L_0 = ℝ²×{0}, z = (z',z''). The *scaled C²-norm* of F at scale 2^i is max_{|α|≤2}2^{i|α|}‖∂^αF‖_∞.
(B1) For F supported in B(0,2^i), i ≥ 0, with scaled C²-norm ≤ 1: |∫F dλ_n−c_n∫_{L_0}F| ≤ C2^{2i+5ai/4}(1+i)ε_n. (Compare with c(x_0,2^i)H² on L(x_0,2^i) by (10.6) and with c_nH² on L_0 by (F3), (F4); if the bound for the angle is ≥ c, then c_n ≤ C2^{5ai/4}(1+i)ε_n and the trivial bound suffices.)
(B2) ∫_{B(0,2^i)}|z''|²dλ_n ≤ C2^{(6+5a/2)i}(1+i)²ε_n²/c_n, i ≥ 0. (Second term in δ(x_0,2^i)²; N(x_0,2^i) ≥ c2^{−2i}D_1(x_0) ≥ c2^{−2i}c_n; and the angle bound.)
*Limits of the perturbation.* For φ ∈ C_c^∞(ℝ²) let f_n(φ) = ε_n^{−1}(∫φ(z')ψ(z'')dλ_n−c_n∫φ) and H_n(φ) = ε_n^{−1}∫φ(z')ψ(z'')z''dλ_n, ψ a fixed cut-off, ψ = 1 near 0. (B1), (B2) give bounds independent of n, so f_n → f, H_n → H in 𝓓'(ℝ²) along a subsequence, and (using ψ(·/2^i), which changes the functionals only by O_i(ε_n/c_n))
|f(φ(·/2^i))| ≤ C2^{2i+5ai/4}(1+i)‖φ‖_{C²}, |H(φ(·/2^i))| ≤ C2^{3i+5ai/4}(1+i)‖φ‖_{C²}, i ≥ 0.  (B3)
*Good points.* For ρ ≥ 1 let 𝒢_n = {x ∈ supp λ_n∩B(0,ρ): ∫_{1/n}^nJ_r(x)²dr/r ≤ n^{−1/2}ε_n²}. By (10.5) λ_n(B(0,ρ)∖𝒢_n) ≤ C_ρn^{−1/2}ε_n^{−2} ≤ C_ρn^{−1/2}c_n. For x = (x',h) put H̃(x) = c_nh/ε_n.
*Heights.* For Y(v) = v_j/|v|, j vertical, the increment of c_nH²|_{L_0} at x is −const·c_nh_jr^{−1}∫_{log(|h|/r)}^∞e^{−u}ζ_1'(u)du, which for r ≥ C|h| has modulus ≥ cc_n|h_j|/r (∫e^{−u}ζ_1'du = ∫e^{−u}ζ_1du > 0). The increment of λ_n−c_nH²|_{L_0} at x ∈ B(0,ρ), r ∈ [Cρ,2Cρ], is ≤ C_ρε_n by (B1). Hence
c_n|h_x| ≤ C_ρ(J_r(x)+ε_n) for x ∈ supp λ_n∩B(0,ρ), r ∈ [Cρ,2Cρ];  (10.7)
in particular |H̃| ≤ C_ρ on 𝒢_n.
*Expansion.* For x ∈ 𝒢_n and κ(v) = |v|^{−2}ζ_i'(log(|v|/r))Y_{lm}(v/|v|), Taylor's formula in the vertical variables, (B1) and (B2) give
ε_n^{−1}I_r^{i,lm}(x) = f_n(κ(·−x',0))+H_n(∂_{v''}κ(·−x',0))−H̃(x)·∫∂_{v''}κ(y',0)dy'+O_{ρ,r}(ε_n/c_n)  (10.8)
(∫κ(y',0)dy' = 0 since ∫ζ_i' = 0; the second order terms are ≤ Cε_n^{−1}(ε_n²/c_n+h²c_n)). For good points the left side tends to 0 for every r (as in Section 5: small in L²(dr/r), and equicontinuous in log r by (10.8)). For Y(v) = v_j/|v|, κ(y',0) = 0, ∂_{v_k}κ(y',0) = δ_{jk}p_r(y'), p_r(y') = |y'|^{−3}ζ_i'(log(|y'|/r)), ∫p_r ≠ 0 (i = 1). So H̃_j(x) → \bar H_j(x') := H_j(p_1(·−x'))/∫p_1 uniformly on 𝒢_n∩B(0,ρ), \bar H is smooth, and H_j(p_r(·−x')) = \bar H_j(x')∫p_r for all r, x' (good points are asymptotically dense near L_0, since λ_n/c_n → H²|_{L_0} and λ_n(B(0,ρ)∖𝒢_n) = o(c_n)). Also H = \bar H dy': good points contribute c_n^{−1}∫φH̃dλ_n → ∫φ\bar H to H_n(φ), bad ones at most ε_n^{−1}(∫_{B(0,ρ)}|z''|²dλ_n)^{1/2}λ_n(B(0,ρ)∖𝒢_n)^{1/2} ≤ C_ρn^{−1/4}. For l = 0, ∂_{v''}κ(y',0) = 0, so f(κ_r^{i,00}(·−x',0)) = 0 for all r, x'.
*f is constant, H is affine.* Let Φ ∈ C_c^∞(ℝ²) be radial, ∫Φ = 1, Φ_R = R^{−2}Φ(·/R), and let f^τ = f∗Φ_τ (smooth). Fix x' and put m(R) = (f^τ∗Φ_R)(x')−f^τ(x'). In the variable u = log R, the circular averages of f^τ about x' are annihilated by convolution with (a reflection of) ζ_1' (the equations for l = 0, mollified), and m is the convolution of these averages, minus their value at x', with the kernel 2πe^{2v}Φ(e^v), v ≤ 0; so (Fubini) ∫ζ_1'(u−t)m(e^u)du = 0 for all t. By (B3) m(R) = O(R²) as R → 0 and O(R^{5a/4}(1+log R)) as R → ∞. For 5a/4 < β < 2, m(e^u)e^{−βu} ∈ L²(ℝ) solves a convolution equation with a compactly supported kernel; its Fourier transform is real-analytic and ≢ 0, so m = 0. Hence f^τ = f^τ∗Φ_R for all R, |∇f^τ| ≤ |f^τ∗∇Φ_R| ≤ CR^{5a/4−1}(1+log R) → 0, and f = f_0 is constant. In the same way (now with weights ρ^{−3} in p_r, i.e. the kernel e^{−v}ζ_1'(v), and with growth O(R^{1+5a/4}(1+log R)), 1+5a/4 < 2) H_j = H_j∗Φ_R for all R, so ∇²H_j = O(R^{5a/4−1}(1+log R)) → 0 and H(y') = H_0+By'.
*Uniformity.* The functionals φ ↦ ε_n^{−1}∫φ(z')ψ(z'')z''dλ_n are bounded on C⁰(B(0,T)) (Cauchy–Schwarz and (B2)), and F ↦ ε_n^{−1}(λ_n−c_nH²|_{L_0})(F) on C²(B(0,T)) (by (B1)). The latter are uniformly equicontinuous in a weaker sense: for F ∈ C², supp F ⊂ B(0,T), ‖F‖_{C²} ≤ 1, F_τ = F∗Φ_τ (even mollifier),
|(λ_n−c_nH²|_{L_0})(F−F_τ)| ≤ C_Tτ^{1/2}ε_n for n ≥ n(T,τ).  (B4)
(Let r_0 = √τ. The part |z''| ≥ r_0/2 has λ_n-measure ≤ C_Tτ^{−1}ε_n²/c_n = o(ε_n) by (B2). Cover the rest by ≤ C_Tr_0^{−2} balls B(x_k,r_0), x_k ∈ supp λ_n, with a smooth partition χ_k; since λ_n(B(x,r_0/2)) ≈ c_nr_0² near L_0 for large n, one can choose the x_k by averaging so that, with q_k = Σ_{r_0≤2^i≤1}δ(x_k,2^i)+c_n|h_{x_k}|, Σ_kr_0²q_k² ≤ C_Tlog(1/r_0)c_n^{−1}∫_{B(0,2T)}(Σ_iδ(·,2^i)²+c_n²|z''|²)dλ_n ≤ C_Tr_0^{−3a}ε_n² by (10.5), (B2). Since |F−F_τ| ≤ Cτ², |∇(F−F_τ)| ≤ Cτ, |∇²(F−F_τ)| ≤ C, the function χ_k(F−F_τ) has scaled C²-norm ≤ Cτ at scale r_0. So, comparing λ_n with c(x_k,r_0)H² on x_k+L(x_k,r_0) and this with c_nH²|_{L_0} (by (F3), (F4) along the scales from r_0 to 1, and (B1) at scale 1), |(λ_n−c_nH²|_{L_0})(χ_k(F−F_τ))| ≤ Cr_0⁴(q_k+C_Tε_n). The sum over k is ≤ C_Tr_0²(Σr_0²q_k+ε_n) ≤ C_Tr_0^{2−3a/2}ε_n.)
Consequently the convergence of these functionals to their limits is uniform on C²-bounded (respectively C¹-bounded for the first ones) sets of functions with common compact support. By interpolation between C⁰ and C², |(λ_n−c_nH²|_{L_0})(φ)| ≤ C_T(ε_nc_n)^{1/2}‖φ‖_{C¹}.
*Conclusion.* Let x ∈ Q∩𝒢_n. In the definition of δ(x,1) take c = c_n+ε_nf_0 (≥ 0 for large n), L = {(y',(ε_n/c_n)By')}. Let F ∈ 𝓕. The parts |z−x| ≥ T of all integrals are O(T^{−3}ε_n) by (B1), since F has scaled C²-norm ≤ C2^{−6i} at distance 2^i. On |z−x| ≤ T expand F in the vertical variables as in (10.8) (the term h·(λ_n−c_nH²)(∂_{v''}F(·−x',0)) is O((ε_n/c_n)(ε_nc_n)^{1/2}) = o(ε_n) by interpolation); by (B4) the limits below are uniform in F:
∫F(z−x)dλ_n−c∫_LF = ε_n[(f−f_0)(F(·−x',0))+H(∂_{v''}F(·−x',0))−H̃(x)·∫∂_{v''}F(y',0)dy'−∫By'·∂_{v''}F(y',0)dy']+o(ε_n) = o(ε_n),
uniformly in F ∈ 𝓕 and x, since f = f_0, H = H_0+By', H̃(x) → H_0+Bx'. The second term in δ(x,1)² is at most Cc_n∫|z''−h−(ε_n/c_n)B(z'−x')|²(1+|z−x|)^{−10}dλ_n. Good points z ∈ B(0,T) contribute C(ε_n²/c_n)∫|H̃(z)−H̃(x)−B(z'−x')|²(1+|z−x|)^{−10}dλ_n = o(ε_n²); the parts |z| ≥ T contribute O(T^{−3}ε_n²) by (B2); bad points z ∈ B(0,T) with c_n|z''| ≤ C_Tε_n contribute ≤ C_T(ε_n²/c_n)λ_n(B(0,T)∖𝒢_n) ≤ C_Tn^{−1/2}/c_n = o(ε_n²), and those with c_n|z''| > C_Tε_n satisfy c_n|z''|² ≤ C_Tc_n^{−1}J_r(z)² (r ∈ [CT,2CT], by (10.7)), so they contribute ≤ C_T/(nc_n) = o(ε_n²). Letting n → ∞ and then T → ∞, sup_{x∈Q∩𝒢_n}δ(x,1)² = o(ε_n²), and since λ_n(Q) ≤ λ_n(B(0,¼)) = ε_n^{−2}, ∫_{Q∩𝒢_n}δ(·,1)²dλ_n → 0.
For x ∈ Q∖𝒢_n take c = c_n, L = L_0: by (B1), (B2) and (10.7) δ(x,1)² ≤ C(ε_n²+c_n²|h_x|²) ≤ C(ε_n²+J_r(x)²) for r ∈ [C,2C]. By (10.5), ∫_{Q∖𝒢_n}δ(·,1)²dλ_n ≤ Cε_n²λ_n(B(0,1)∖𝒢_n)+C/n ≤ Cn^{−1/2}. Altogether ∫_Qδ(·,1)²dλ_n → 0, a contradiction to (10.5). ∎

*Conclusion of (b).* (10.1) and (10.3) give
∫∫_0^∞δ_ν(x,r)²(dr/r)dν(x) ≤ C(d,s)R^{−2(2−s)}μ(B(0,2R)), ν = χ_Rμ, μ 1-nice.
*δ_μ(x,r) → 0 as r → 0 for μ-almost every x:* for |x| < R/2 and r → 0, μ^{x,r} and ν_R^{x,r} differ only on {|y| ≥ R/(2r)}, where μ^{x,r}(1_{|y|≥R/2r}(1+|y|)^{−8}) ≤ CΣ_i(2^iR/r)^{−8}r^{−2}(2^iR)^s → 0; and ∫_0^1δ_{ν_R}(x,r)²dr/r < ∞ for ν_R-almost every x together with (F2) gives δ_{ν_R}(x,r) → 0. ∎

## 11. Checks

*Numerical* (`code_blind_A/`, floating point, evidence only; one process each, nice 10): `check_theorem4.py`: identity (b) for d = 3 and (s,κ) = (1.2,1.6), (1.3,1), (1.1,0.4), (1.25,1.45), Gaussian density off centre: both sides agree to 0.1 % or better (the 0.1 % for κ = 1.6 is the truncation of the ξ-integral); sign of β_l on a grid d = 2,…,14, 20, 30, l ≤ 24: positive whenever (P) holds for the pair (s,s'), negative somewhere when it fails (e.g. d = 13, s = 6.06, κ = 0.02). `check_4c_d11.py`, `check_4c_l0.py`: the phase bounds for d ≤ 11.
*Consistency checks done by hand:* scaling of (8.1), (10.1) and of Lemma 6; both sides of (10.1) for μ = 0; flat k-planes (H^k on a k-plane, s < k, is reflectionless and k-homogeneous about each of its points, but not s-nice at infinity), which explain why σ < k is needed and why (b), (c) of Theorem 2 stop at k.

## 12. Literature (searched 04:40–04:45 PT, after the proofs were written; no copy of this repository was opened)

For non-integer s ∈ (1,d−1) the non-existence of non-zero reflectionless measures, the maximum principle and the Wolff energy characterization are stated as open problems in B. Jaye, F. Nazarov, *Reflectionless measures … II* (arXiv:1507.08329, Question 1.2), B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa (arXiv:1602.02821, Introduction), B. Jaye, F. Nazarov (arXiv:1604.02014) and Eiderman–Nazarov (arXiv:1701.04500, Conjecture 1.1). Known: 0 < s < 1 (L. Prat, X. Tolsa, arXiv:1502.01483, with the curvature method), d−1 < s < d (Jaye–Nazarov, arXiv:1309.6661), s = d−1 and s ∈ (d−1,d) for the maximum principle. For 0 < s < 1 the role of Theorem 4 is played by the positivity of the symmetrized kernel (curvature); for s > 1 this kernel is negative for degenerate triangles, so a positive identity pairing R^s with R^{s'} is a new device as far as I can tell. I found no source for Theorems 1–5. **NEW AS FAR AS I CAN TELL.** (By Jaye–Nazarov II, Theorem 1 yields a power-type Wolff potential estimate for measures with bounded s-Riesz transform, 1 < s < 4/3, if their reflectionless measures satisfy the growth condition used here; I did not check the details of that implication.)

## 13. Remarks on the statements

* Theorem 4 (c): the case d ≤ 11 is only partly proved here (l = 0 numerically).
* Theorem 2 (b): g ∈ [s,2k/3) is possible only when s < 2k/3 (that is k = 2, s < 4/3); then the conclusion is Theorem 1. The same holds for g ≥ s in (a).
* The constant in Theorem 5 (b) depends on the fixed cut-off χ as well.
* Theorem 3 holds for every s < d−1 for which Theorem 1 holds.
