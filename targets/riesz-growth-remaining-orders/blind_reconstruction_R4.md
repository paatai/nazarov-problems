Curated by Paata Ivanisvili

# N055 (reflectionless measures, constructor R, fourth report): blind reconstruction of S1 and S2

Started: Wed Dec 30 03:44:50 AM PST 2026. Status at Wed Dec 30 05:09:39 AM PST 2026: S1 PROVED (level 1); S2 PROVED (level 2, all listed statements proved here).
Inputs: `blind_inputs/n055_R4_blind_statements.md`, md5 ce0fd4781c4eaab50242e5d0417bca0e; `blind_inputs/n055_R4_level2.md`, md5 9eb07a19b11393a0f42f777d9a71c48f (statements only).
Sources: see Section D. No constructor file, audit version, audit or erratum of the R4 text was opened.

| Statement | Verdict | Level | Remark |
|---|---|---|---|
| S1 (one-centre form, close pairs) = L1 | PROVED | 1 | Section A |
| L0 (a > 0) | PROVED | 2 | |
| L2 (one centre, any measure) | PROVED | 2 | Schur test + partition + S1 |
| L3 (measures on a k-plane) | PROVED | 2 | with the better constant δ/(s−1) |
| L4 (flat measures) | PROVED | 2 | key step; truncated kernel + smoothed projection + L3 |
| L5 (one-centre inequality at y ∈ E) | PROVED | 2 | both cases |
| P6 (typical centres) | PROVED | 2 | key step; stronger: no logarithms, factor C_δ only |
| A1, A2, A3 (Theorem A) | PROVED | 2 | A1 with a slightly better factor; common Lemma U |
| B1, B2, B3, B4, B5, B6, B7 (Theorem B) | PROVED | 2 | B2 uses Lemma TM (balls of tiny mass); B5 uses A3 also with ε_2 in place of ε |
| S2 (thinness for all s, d) | PROVED | 2 | from B7 |

Statements that were only used, without proof: none. What I took from the level 2 text is the list of statements and the parameters written in it (R_*, ρ_min, θ_0, ε_7, the function Ψ); all proofs are mine.

## A. S1: PROVED (level 1)
Let 1 < s < d−1 (s < d+1 is enough), |f| = 1, v = x−x', k_f(v) := |v|^{−s−1}[|v|²−(s−1)(v·f)²], b := (d−s+1)/2 > 0.
**Subordination.** |v|^{−s−1} = c_s∫_0^∞u^{−(s+3)/2}e^{−|v|²/4u}du, c_s > 0. For 0 < ϵ < r_0 let
k^{ϵ}(v) := c_s∫_{ϵ²}^{r_0²}u^{−(s+3)/2}e^{−|v|²/4u}du·[|v|²−(s−1)(v·f)²], k^<(v) := lim_{ϵ→0}k^ϵ(v).
**Fourier transform.** With ĝ(ξ) = ∫g(v)e^{−iv·ξ}dv: the transform of e^{−|v|²/4u}v_iv_j is (4πu)^{d/2}(2uδ_{ij}−4u²ξ_iξ_j)e^{−u|ξ|²}. As |v|²−(s−1)(v·f)² has the trace d−s+1 = 2b,
 (k^ϵ)^(ξ) = c_s(4π)^{d/2}∫_{ϵ²}^{r_0²}u^{(d−s−3)/2}[4ub−4u²|ξ|²+4(s−1)u²(ξ·f)²]e^{−u|ξ|²}du
 = 4c_s(4π)^{d/2}{[u^b e^{−u|ξ|²}]_{u=ϵ²}^{u=r_0²} + (s−1)(ξ·f)²∫_{ϵ²}^{r_0²}u^b e^{−u|ξ|²}du},
because u^{b−1}(b−u|ξ|²)e^{−u|ξ|²} = d/du(u^be^{−u|ξ|²}) and (d−s−3)/2+1 = b−1. So (k^ϵ)^(ξ) ≥ −C ϵ^{2b}e^{−ϵ²|ξ|²}, that is, k^ϵ + Cϵ^{1−s}e^{−|v|²/4ϵ²} is positive definite, and for every finite ν
(A1) ∬k^ϵ(x−x')dν dν ≥ −Cϵ^{1−s}∬e^{−|v|²/4ϵ²}dν dν.
Let ν have finite energy ∬|v|^{1−s}dν dν (so ν has no atoms). |k^ϵ(v)| ≤ C|v|^{1−s} and ϵ^{1−s}e^{−|v|²/4ϵ²} ≤ C|v|^{1−s}; both integrands converge for v ≠ 0, the second one to 0. By dominated convergence
(A2) ∬k^<(x−x')dν dν ≥ 0.
**Comparison.** ∫_0^{r_0²}u^{−(s+3)/2}e^{−|v|²/4u}du = (|v|²/4)^{−(s+1)/2}∫_{|v|²/4r_0²}^∞w^{(s−1)/2}e^{−w}dw.
*|v| ≤ r_0:* |k_f(v)−k^<(v)| ≤ C|v|²∫_{r_0²}^∞u^{−(s+3)/2}du ≤ Cr_0^{1−s} ≤ C'r_0^{1−s}e^{−|v|²/4r_0²}.
*|v| > r_0:* |k^<(v)| ≤ C|v|^{1−s}(1+(|v|/r_0)^{s−1})e^{−|v|²/4r_0²} ≤ C'r_0^{1−s}e^{−|v|²/4r_0²}.
Hence ∬_{|v|≤r_0}k_f dν dν ≥ ∬k^<dν dν − C'r_0^{1−s}∬e^{−|v|²/4r_0²}dν dν, and (A2) gives S1. ∎ **S1: PROVED.** (C depends on s and d; the constant in the exponent is the one of the statement.)

## B. S2: working notes of the level 1 attempt (superseded by Section C; not needed for the proof)
**B0. Plan.** In B(0,T/8) the equation is (1/2)∬K(x−y)·(X(x)−X(y))dμdμ + ∫X·E dμ = 0 with a far field E(x) = q + **A**x + O(a|x|²/T), **A** = ∫_{|y|≥T/8}DK(y)dμ(y) symmetric, **A** ≤ a, tr **A** = (d−1−s)a. If m eigenvalues are ≤ ηa, then (d−1−s)a ≤ mηa+(d−m)a, so m ≤ (s+1)/(1−η), that is m ≤ floor(s)+1 = k for small η. This gives ℝ^d = L_0+N with dim L_0 ≤ k and **A** ≥ ηa on N; b ∈ N with **A**b = −q_N; h(x) = |x_N−b|.
**B1. What works.** With p(x) := ∫_{|x−y|<T/8}|x−y|^{1−s}dμ(y): fields F'(u)∇u, u = h²−φ(x), F convex, have an internal part ≥ −C(h²/r²)∫F'p dμ and an external part ≥ cηa∫F'h²dμ. So the contraction Y(2^{−8}r) ≤ 2^{−19}sup_{ρ≥2r}(2r/ρ)²Y(ρ)+Cr²/T, Y(r) = sup{h(x): x ∈ supp μ, |x| ≤ r}, and then S2, follow if
(H) sup{p(x): x ∈ supp μ, |x| ≤ 4r} ≤ T^{−c}ar² for T^{ε'}t ≤ r ≤ T^{1−ε'}.
The part |x−y| ≥ T^{−c'}t of p is ≤ T^{c'(s−1)}at² and harmless.
**B2. What S1 gives.** For r_0 << r_1 and the field g(|x−p|)(x−p), g = min(1,(r_1/|x−p|)^κ), κ < s−1, S1 handles the pairs with |v| ≤ r_0 without any condition on (s,d); all other pairs are bounded by the potential from distances > r_0. So the close energy ν^<(B(p,r_1)) = ∬_{B(p,r_1)², |v|≤r_0}|v|^{1−s} satisfies a monotonicity formula with the exponent s−1−ε, with errors that contain only sup_x∫_{|x−y|>r_0}|x−y|^{1−s}dμ and the far field.
**B3. The exact point where I am stuck.** To get (H) from B2 one must go down in r_0 step by step. A factor B in the scale then costs a factor B^{(s−1)/2} in the bound for the potential, because ν^<(B(p,r_1)) is compared with the energy of a much smaller ball. So B2 alone does not exclude points of supp μ with p(x) ≥ ar² (thin "lanes" or singular vertices of high density at scales << t). For s ≤ 5 the one-centre form is positive for all d (sheet, κ ≤ 4, κ < s−1), and (H) follows; for s > 5 I have no pointwise bound.
**B4. Further observations (not proofs of S2).**
(a) *Which cut-offs are free.* For X = G[(x_N−b)+V], G = e^{λh²}g(|x−z|), V = −∇g/(2λg) (outward), the mixed terms cancel. For close pairs the remaining matrix is I_N + 2λ(x_N−b)⊗(x_N−b) − D²g/(2λg). By S1 the last term is harmless if −D²g/g is a sum of a matrix ≥ 0 and a multiple c(x) ≥ 0 of I−(s−1)e⊗e, e = (x−z)/|x−z|, for example for g = |x−z|^{−κ'}, 0 ≤ κ' ≤ s−3. A cut-off with compact support is not free: it costs ≤ C(λr²)^{−1}∫G_1p dμ, G_1 = e^{λh²} on the region where g is cut off.
(b) *Consequence.* If λ is large this cost is small, but e^{λh²} is then much larger at the points at distance ~ r with larger h. So the estimate gives only a growth of h by a factor 1+c·min(1,ar²/P) when the radius is doubled, P = sup p. For S2 the factor must be ≥ 4, which is (H) with a small constant in place of T^{−c}.
(c) *Centred form of B2.* For every centre z and all ϱ: ∬_{B(z,ϱ)², |v|≤ϱ/A}|v|^{1−s} ≤ C T^ε ϱ^{s−1}sup_{R≥ϱ}(μ(B(z,R))R^{1−s})² + (far field), because far pairs near z only see the masses μ(B(z,R)), R ≥ ϱ. This excludes thin filaments in empty space, but not a filament with a halo whose (s−1)-density grows inwards like R^{−γ}, γ ≤ (s−2)/2, nor an isolated singular point with γ ≤ (s−1)/2.
(d) What is needed is not a bound for p at every point but the statement that h cannot stay almost constant along such a structure up to the distance r.

## C. Level 2: proof of S2 along the listed statements
Source of the statements: `blind_inputs/n055_R4_level2.md` (md5 9eb07a19b11393a0f42f777d9a71c48f), statements only. Notation of that file. k_H(v) := |v|^{−s−1}v·Hv.

**L0: PROVED.** Let a = 0 for some T. Then E ⊂ B̄(0,T/8). Use (LE) for a radius T' ≥ 100T; there F = 0. X = e (a constant vector) near E: the left side is 0, so q·e μ(E) = 0; hence q = 0. X = x near E: ½∬|x−x'|^{1−s}dμdμ = 0, a contradiction to μ ≠ 0. ∎

**L2: PROVED.** Write ω = ω(x), ω' = ω(x'), v = x−x', m_j := ν{ρ_{j−1} < |x| ≤ ρ_j} (j ≥ 1), m_0 := ν(B̄(0,ρ_0)), M_j := M_τ(ν;ρ_j), a_j := ρ_j^{(1−s−γ)/2}m_j. For x in the j-th shell ω ≍ ρ_j. As max(|v|,τρ_j) ≤ 8ρ_j in B(0,4ρ_j)², Σa_j² ≤ CΣρ_j^{−γ}M_j.
(1) *Not close pairs.* Let 0 < τ' ≤ 1. The pairs with |v| ≥ τ'max(ω,ω') satisfy |K(v)·(X(x)−X(x'))| ≤ |v|^{−s}(ω^{1−γ}+ω'^{1−γ}). For shells i ≤ j with j−i ≤ 3 this is ≤ C_{τ'}ρ_j^{−γ}|v|^{1−s}, and their sum is ≤ C_{τ'}Σρ_j^{−γ}M_j. For i < j−3: |v| ≍ ρ_j and the bound is Cρ_j^{−s}(ρ_i^{1−γ}+ρ_j^{1−γ}); ρ_j^{−s}ρ_i^{1−γ}m_im_j = a_ia_j(ρ_i/ρ_j)^{(s+1−γ)/2} and ρ_j^{1−s−γ}m_im_j = a_ia_j(ρ_i/ρ_j)^{(s+γ−1)/2}; both exponents are positive, so by Schur's test the sum is ≤ CΣa_j².
(2) *The weight.* ∬_{|v|≥τ'ω(x)}ω(x)^{−γ}|v|^{1−s}dνdν ≤ C_{δ,τ'}Σρ_j^{−γ}M_j: for x' ∈ B(0,4ρ_j) by definition, and for x' in a shell i ≥ j+2 the term is ≍ ρ_j^{−γ}ρ_i^{1−s}m_im_j = a_ia_j(ρ_j/ρ_i)^{δ}, summable by Schur with the constant C/δ.
(3) *Close pairs.* DX(z) = ω^{−γ}(I−γ z⊗z/ω²). ω is 1-Lipschitz. Let τ_1 = c_1δ and let ϕ_α ≥ 0 be smooth, Σϕ_α² = 1, supp ϕ_α ⊂ B_α = B(z_α,τ_1ω_α), ω_α = ω(z_α), |∇ϕ_α| ≤ C/(τ_1ω_α), bounded overlap. If ϕ_α(x)ϕ_α(x') ≠ 0, then v·(X(x)−X(x')) = v·DX(z_α)v+O(τ_1ω_α^{−γ}|v|²), and with f = z_α/|z_α|, γ_α = γ|z_α|²/ω_α² ≤ s−1−2δ,
 v·DX(z_α)v = ω_α^{−γ}{(γ_α/(s−1))[|v|²−(s−1)(v·f)²]+(1−γ_α/(s−1))|v|²}, 1−γ_α/(s−1) ≥ 2δ/(s−1).
Let τ' = c_2δτ_1, r_α := τ'ω_α. S1 for the measure ϕ_αν and the radius r_α gives (if c_1 is small)
 ½∬_{|v|≤r_α}ϕ_αϕ_α'K·(X−X')dνdν ≥ (δ/(2(s−1)))ω_α^{−γ}∬_{|v|≤r_α}ϕ_αϕ_α'|v|^{1−s}dνdν − Cω_α^{−γ}r_α^{1−s}ν(B_α)².
For τ ≤ τ_1 the last terms sum up to ≤ C_δΣρ_j^{−γ}M_j, since max(|v|,τρ_j) ≤ Cτ_1ω_α on B_α². For |v| ≤ r_α: 0 ≤ 1−Σ_αϕ_αϕ_α' = ½Σ(ϕ_α−ϕ_α')² ≤ C(τ'/τ_1)² ≤ Cc_2²δ², so replacing Σϕ_αϕ_α' by 1 costs ≤ Cc_2²δ²∬ω^{−γ}|v|^{1−s}, absorbed for small c_2. The pairs between r_α and τ'max(ω,ω') are treated as in (1).
(1), (2), (3) together: B(ν) ≥ cδ∫ω^{−γ}p_νdν − C_δΣρ_j^{−γ}M_j. ∎ (τ = τ(d,s,δ) may be any number ≤ τ'.)

**L3: PROVED, with the better constant δ/(s−1).** Let ν live on ℝ^k, k = floor(s)+1; α := k+1−s ∈ (1,2].
*Reduction to smooth ν.* The kernels |v|^{1−s}, K(v)·(X(x)−X(x')) and ω^{−γ}|v|^{1−s} are continuous off the diagonal and ≤ C|v|^{1−s}. For mollifications ν_ϵ = ν*η_ϵ in ℝ^k the mollified kernels stay ≤ C|v|^{1−s} (s−1 < k) and converge for v ≠ 0; so B(ν_ϵ) → B(ν), ∫ω^{−γ}p_{ν_ϵ}dν_ϵ → ∫ω^{−γ}p_νdν. Let ν have a density in C_c^∞.
*Extension, α < 2.* For P = (x,z) ∈ ℝ^k×(0,∞) let U(P) := ∫(|x−y|²+z²)^{(1−s)/2}dν(y), so U(x,0) = p_ν(x). The function |P|^{1−s} satisfies div(z^{1−α}∇|P|^{1−s}) = z^{1−α}(1−s)(k+2−α−(s+1))|P|^{−s−1} = 0, because k+2−α = s+1. Hence for Φ ∈ C¹ with moderate growth
(L3.1) ∬_{z>0}z^{1−α}∇U·∇Φ dx dz = c_2∫Φ(x,0)dν(x), c_2 = c_2(k,s) > 0.
(|U| ≤ C|P|^{1−s}, |∇U| ≤ C|P|^{−s} at infinity, near z = 0 U is bounded and z^{1−α}|∇U| is integrable, all integrals below converge at infinity like ∫R^{−γ−s−1}R dR·…, exponent −γ−s < −1.) For α = 2 (s an integer, k = s+1) no extension is needed: replace ∬z^{1−α}dx dz by ∫dx and U by p_ν everywhere below.
Let ω̂ := (|P|²+ρ_0²)^{1/2}, ĝ := ω̂^{−γ}, r̂ := |P|/ω̂ ≤ 1, X̂ := ĝP (tangential on {z = 0}), ∂_R = radial derivative, ⟨φ⟩ := ∬z^{1−α}ĝφ dx dz.
*The form B.* By symmetry B(ν) = ∫X·(K*ν)dν = −(1/(s−1))∫X·∇p_νdν. (L3.1) with Φ = X̂·∇U, DX̂ = ĝ(I−γP⊗P/ω̂²) and div(z^{1−α}X̂) = z^{1−α}ĝ(s+1−γr̂²) give after integration by parts
(L3.2) c_2(s−1)B(ν) = ⟨½(s−1−γr̂²)|∇U|²+γr̂²(∂_RU)²⟩ ≥ δ⟨|∇U|²⟩+γ⟨r̂²(∂_RU)²⟩.
*The weight.* (L3.1) with Φ = ĝU: c_2∫ω^{−γ}p_νdν = ⟨|∇U|²⟩+H, H := ∬z^{1−α}U∇U·∇ĝ = −γ⟨Ur̂∂_RU/ω̂⟩. Also H = −½∬U²div(z^{1−α}∇ĝ) = ½γ⟨U²ω̂^{−2}(s+1−(γ+2)r̂²)⟩ ≥ γδ⟨U²ω̂^{−2}⟩, as s+1−(γ+2) = 2δ. By Cauchy–Schwarz H ≤ γ⟨r̂²(∂_RU)²⟩^{1/2}(H/(γδ))^{1/2}, so δH ≤ γ⟨r̂²(∂_RU)²⟩. With (L3.2): c_2(s−1)B(ν) ≥ δ(⟨|∇U|²⟩+H) = δc_2∫ω^{−γ}p_νdν. ∎

**L4: PROVED.** Let supp ν ⊂ {|x_N| ≤ b_0ρ_0}, 𝓔(ν) := ∫ω^{−γ}p_νdν; a_j as in L2, so 𝓔(ν) ≥ cΣa_j² (pairs in one shell). Constants are chosen in the order δ, τ_1 = c_1δ, θ = c_2δτ_1, ϵ, Λ_1, Λ, b_0.
*Splitting.* ω̄² := ω²+ω'². |v|^{−s−1} = I^<+I^>, I^< := c_s∫_0^{θ²ω̄²}u^{−(s+3)/2}e^{−|v|²/4u}du. B = B^<+B^>, 𝓔 = 𝓔^<+𝓔^> accordingly (in 𝓔 the kernel ω^{−γ}|v|² I). I^> is smooth at the scale θω̄; as in L2(1), (2), moving every point x by ≤ ϵ'ω(x) changes B^>, 𝓔^> by ≤ C_θϵ'Σa_j² (Schur).
*Smoothed projection.* ν^♯ := ∫η_x dν(x), η_x = a fixed C_c^∞ probability density on L, centred at x_L, scaled to the radius ϵω(x). By L3 B(ν^♯) ≥ (δ/(s−1))𝓔(ν^♯). So, with b_0 ≤ ϵ,
(L4.1) B(ν) ≥ (δ/(s−1))𝓔(ν^♯)+B^<(ν)−B^<(ν^♯)−C_θϵΣa_j², 𝓔(ν) ≤ 𝓔^<(ν)+𝓔(ν^♯)+C_θϵΣa_j², 𝓔(ν^♯) ≥ cΣa_j².
*Localization of B^<.* With ϕ_α, z_α, γ_α, f_α of L2(3), H_α := I−γ_αf_αf_α^T, r_α := √2θω_α, k^α_H(v) := c_s∫_0^{r_α²}u^{−(s+3)/2}e^{−|v|²/4u}du·v·Hv:
B^<(ν) = ½Σ_αω_α^{−γ}∬k^α_{H_α}(v)ϕ_αϕ_α'dνdν+O(τ_1+(θ/τ_1)²)𝓔^<(ν).
(Errors: variation of DX and of ω̄ on B_α, relative size τ_1; 1−Σϕ_αϕ_α' ≤ C|v|²/(τ_1ω)². The Gaussian tails |v| ~ Rθω, R ≥ 1, are controlled by ∬_{|v|≤Rθω} ≤ CR^d∬_{|v|≤θω} for slowly varying weights, by covering with balls of radius θω/4.) The same holds for ν^♯, with the error ≤ C(τ_1+(θ/τ_1)²)𝓔(ν^♯). In the α-term of ν^♯ we may replace ϕ_αν^♯ by σ^♯ := (π_Lσ)*η_{ϵω_α}, σ := ϕ_αν: relative error τ_1+ϵ/τ_1, majorized by C∬_{|v|≤Cθω}ω^{−γ}max(|v|,ϵω)^{1−s}dνdν ≤ C𝓔^<(ν).
*Comparison.* k^α_H is positive definite for H = I−(s−1)ff^T (Section A) and for H = I (transform 4c[u^be^{−u|ξ|²}]_0^{r²}+2(s−1)c∫_0^{r²}u^{b−1}e^{−u|ξ|²}du ≥ 0), so also for H' := H_α−c_3δI, c_3 < 2/(s−1). Units r_α = 1: 0 ≤ k̂(ξ) ≤ C(1+|ξ|)^{s−1−d}, |σ| := σ(ℝ^d), β := Cb_0/θ. σ^♯ lives on L, so its transform is σ̂(ξ_L,0)η̂(ϵ_1ξ_L), ϵ_1 = ϵ/(√2θ). On {|ξ_L| ≤ Λ_1, |ξ_N| ≤ Λ}: |σ̂(ξ_L,0)|² ≤ |σ̂(ξ)|²+CΛβ|σ|². On {|ξ_N| > Λ}: ∫k̂dξ_N ≤ CΛ^{s−1−k}, ∫|η̂(ϵ_1ξ_L)|²dξ_L ≤ Cϵ_1^{−k}. On {|ξ_L| > Λ_1}: η̂(ϵ_1ξ_L) decays rapidly. As k > s−1,
∬k^α_{H'}dσdσ ≥ ∬k^α_{H'}dσ^♯dσ^♯ − ϵ_2r_α^{1−s}|σ|², ϵ_2 as small as we like (Λ_1, then Λ, then b_0).
Sum over α and add the parts c_3δI: B^<(ν)−B^<(ν^♯) ≥ c c_3δ𝓔^<(ν) − Cc_3δ𝓔(ν^♯) − C(τ_1+(θ/τ_1)²)(𝓔^<(ν)+𝓔(ν^♯)) − C_θ(ϵ_2+ϵ/τ_1)Σa_j². With c_3, c_1, c_2 small (depending on s, d), then ϵ, ϵ_2 small, (L4.1) gives B(ν) ≥ cδ(𝓔^<(ν)+𝓔(ν^♯)) ≥ c'δ𝓔(ν). ∎

**L5: PROVED.** Let y ∈ E, |y| ≤ T/64, 0 < ρ_0 ≤ R/8, R ≤ T/2^{12}; ω, X, ρ_j with the centre y; u_j := u(y,ρ_j), en_j := en(y,ρ_j), m_j := μ(B(y,ρ_j)) = ρ_j^{s−1}u_j. As p ≥ μ(B(y,ρ))(2ρ)^{1−s} on B(y,ρ): (L5.1) u(y,ρ)² ≤ C en(y,ρ). All energies are finite, because μ is nice (p ≤ CT).
Let X_R := χX, χ = 1 on B(y,R), supp χ ⊂ B(y,2R), |∇χ| ≤ 2/R, and ν := μ|_{B(y,R)}. supp X_R ⊂ B(0,T/16), and |X_R| ≤ ω^{1−γ}. In (LE) the pairs in B(y,R)² give exactly B(ν). So
B(ν) ≤ 𝓡+𝓕, 𝓡 := ½∬_{not both in B(y,R)}|v|^{−s}|X_R(x)−X_R(x')|dμdμ, 𝓕 := ∫|q+F||X_R|dμ.
*𝓡.* Pairs with |x−y|, |x'−y| ≥ R/2 and |v| ≤ R/4: ≤ CR^{−γ}|v|^{1−s}, together ≤ CR^{−γ}∫_{B(y,4R)}p dμ = CR^{2δ}en(y,4R). All others have |v| ≥ cR and |v| ≥ c·max(|x−y|,|x'−y|), one point in B(y,2R), the other one in B(0,T/8)∖B(y,R/2): together ≤ CΣ_{ρ_j≤4R}ρ_j^{1−γ}m_j·Σ_{2^i≥R/2}2^{−is}μ(B(y,2^i)) ≤ CR^{−1}(U(y,R)+en(y,4R)^{1/2})Σ_{ρ_j≤4R}ρ_j^{1+2δ}u_j, since ρ_j^{1−γ}ρ_j^{s−1} = ρ_j^{1+2δ} and 2^{−is}μ(B(y,2^i)) = 2^{−i}u(y,2^i); radii in [R/2,4R] are covered by C·en(y,4R)^{1/2} (L5.1). By ab ≤ κa²+b²/κ this is ≤ κΣ_{ρ_j≤R}ρ_j^{2δ}u_j² + C_{κ,δ}R^{2δ}(U(y,R)²+en(y,4R)).
*𝓕.* |F(x)| ≤ Ca|x| ≤ Ca(|y|+R) on B(y,2R). So 𝓕 ≤ C(|q|+a|y|+aR)Σρ_j^{1+2δ}u_j ≤ κΣ_{ρ_j≤R}ρ_j^{2δ}u_j²+C_{κ,δ}R^{2δ}{en(y,4R)+((|q|+a|y|)R)²+(aR²)²}.
*Lower bound.* L2 for ν and the centre y: B(ν) ≥ cδ∫ω^{−γ}p_νdν−C_δΣ_jρ_j^{−γ}M_τ(ν;ρ_j). For ρ_j ≤ 2R M_τ(ν;ρ_j) ≤ M(y,ρ_j); for ρ_j > 2R the terms are ≤ C_δρ_j^{−γ+1−s}μ(B(y,R))², with the sum ≤ C_δR^{2δ}u(y,R)². On B(y,R/2) p ≤ p_ν+CU(y,R)+C en(y,4R)^{1/2}. Since Σ_j ρ_j^{−γ}1{|x−y| ≤ ρ_j} ≤ Cω^{−γ} (γ ≥ ¾(s−1)),
Σ_{ρ_j≤R/2}ρ_j^{2δ}en_j = Σρ_j^{−γ}∫_{B(y,ρ_j)}p dμ ≤ C∫ω^{−γ}p_νdν+C(U(y,R)+en(y,4R)^{1/2})Σ_{ρ_j≤R}ρ_j^{2δ}u_j,
and the last term is again ≤ κΣρ_j^{2δ}u_j²+C_{κ,δ}R^{2δ}(U²+en(y,4R)). For R/2 < ρ_j ≤ R: en_j ≤ C en(y,4R).
Collect, use (L5.1), choose κ small (depending on δ), and divide by R^{2δ}: this is L5. In the flat case use L4 (constant cδ, no terms M) in place of L2. ∎

**P6: PROVED, without the logarithms:** p(y)² ≤ C_δ(R_*/ρ_min)^{2δ}Z(y)+Cρ_min² for y ∈ G.
ν := pμ, ρ_j := 2^jρ_min (0 ≤ j ≤ J, ρ_J ≤ R_* < 2ρ_J), en_j := en(y,ρ_j) = ρ_j^{1−s}ν(B(y,ρ_j)).
*(1) Heavy scales.* P_j(x) := ∫_{B(x,8ρ_j)}max(|x−x'|,τρ_j)^{1−s}dμ(x'). Then M(y,ρ_j) ≤ ∫_{B(y,4ρ_j)}P_jdμ and P_j ≤ p. For |x−x'| = r: Σ_{8ρ_j≥r}max(r,τρ_j)^{1−s} ≤ C_τr^{1−s}; so Σ_jP_j(x) ≤ C_τp(x). Let 𝓗_j := {x ∈ E: P_j(x) ≥ κ_1p(x)}. *Every x lies in at most n_1 := C_τ/κ_1 of the sets 𝓗_j.*
*(2) Typical centres.* Let ν_f := fν, D_j(y) := ν_f(𝓗_j∩B(y,4ρ_j))/ν_f(B(y,4ρ_j)). For every finite measure λ, ∫_{B(x,ρ)}dλ(y)/λ(B(y,ρ)) ≤ N_d (cover B(x,ρ) by N_d balls of radius ρ/2). So by Fubini ∫Σ_jD_jdν_f ≤ N_dΣ_jν_f(𝓗_j) ≤ N_dn_1ν_f(ℝ^d). Let G := {y ∈ Y: ΣD_j(y) ≤ 4N_dn_1}; then ν_f(Y∖G) ≤ ¼ν_f(ℝ^d). For y ∈ G call j *bad* if D_j(y) > κ_2; there are at most n_0 := 4N_dn_1/κ_2 bad j.
*(3) Good scales.* If j is not bad, then, as f is constant up to the factor 2 on E∩B(y,40R_*), ν(𝓗_j∩B(y,4ρ_j)) ≤ 4κ_2ν(B(y,4ρ_j)), and
M(y,ρ_j) ≤ κ_1ν(B(y,4ρ_j))+ν(𝓗_j∩B(y,4ρ_j)) ≤ κ_3ν(B(y,4ρ_j)), κ_3 := κ_1+4κ_2.
*(4) Between bad scales.* Let y ∈ G, b_1 > … > b_n the bad indices, b_0 := J+1, b_{n+1} := −1. Φ_m := sup_{b_m≤j≤J}(ρ_j/R_*)^{2δ}en_j (Φ_0 := 0). Consider b_{m+1} < j < b_m. If b_m−b_{m+1} ≤ 6, use en(y,ρ) ≤ (ρ'/ρ)^{s−1}en(y,ρ') (ρ < ρ'). Otherwise L5 with R := ρ_{b_m−2}, smallest radius ρ_{b_{m+1}+1}: only good scales occur in the first sum on the right. For j ≤ b_m−4 the terms are ≤ C_δκ_3(ρ_j/R)^{2δ}en_{j+2} and are absorbed for small κ_3 = κ_3(δ); for j = b_m−3,…,b_m−1 ρ_j^{1−s}M(y,ρ_j) ≤ C_τu(y,4ρ_j)² ≤ C_τU(y,R)². So
en_j ≤ C_δ(R/ρ_j)^{2δ}V(y,R) for b_{m+1} < j ≤ b_m−2, 4R = ρ_{b_m}.
Here en(y,4R) ≤ (R_*/R)^{2δ}Φ_m (for m = 0: ≤ C en(y,64R_*)), and by (L5.1) U(y,R) ≤ CU(y,R_*)+CΣ_{R≤ρ_i≤R_*}en_i^{1/2} ≤ CU(y,R_*)+C_δ(R_*/R)^δΦ_m^{1/2}. So V(y,R) ≤ C_δ{(R_*/R)^{2δ}Φ_m+Z(y)}, and (ρ_j/R_*)^{2δ}en_j ≤ C_δ(Φ_m+Z(y)). With the trivial step across b_{m+1}: Φ_{m+1} ≤ C_δ(Φ_m+Z(y)). After n+1 ≤ n_0+1 steps
(P6.1) en(y,ρ) ≤ C_δ(R_*/ρ)^{2δ}Z(y) for y ∈ G, ρ_min ≤ ρ ≤ R_*.
*(5) The potential.* ∫_{|x−y|<ρ_min}|x−y|^{1−s}dμ ≤ Cρ_min (μ is nice); the rest is ≤ CΣ_{ρ_min≤ρ_i≤R_*}u(y,2ρ_i)+CU(y,R_*) ≤ C_δ(R_*/ρ_min)^δZ(y)^{1/2} by (L5.1), (P6.1). ∎

**Preparations for A and B.** μ is fixed and T → ∞ ("T large" may depend on μ); c_μ := μ(B(0,1)) > 0. So M ≥ c_μ, a = Mt^{−s−1} ≥ c_μT^{−s−1}, t^{s+1} = M/a ≥ cc_μT → ∞, p ≤ CT, ar² ≥ at² = Mt^{1−s} ≥ c_μT^{1−s} for t ≤ r ≤ T. C_3 is large (depending on s), ρ_min := T^{−2s}.
(P1) U(x,ρ) ≤ CMρ^{1−s} = Cat²(t/ρ)^{s−1} for |x| ≤ T/4.
(P2) Let f = g^Λ on E, 0 ≤ g ≤ 1, supp f ⊂ B(0,T/64), |g(x)−g(x')| ≤ |v|/ℓ for x, x' ∈ E with |v| ≤ ℓ (and always |g−g'| ≤ 1), μ{g ≥ c_4} ≥ T^{−C_3}. Then I := ∫fp dμ ≥ c_4^ΛT^{−2C_3}T^{1−s}, ∫_{B(0,T/32)}p dμ ≤ CT^{s+1}. So for ϵ' > 0, Λ ≥ Λ(C_3,ϵ',c_4,s) and large T: ∫f^{1−1/Λ}p dμ ≤ T^{ϵ'}I (Hölder), and (2T^{−ϵ'})^Λ∫_{B(0,T/32)}p dμ ≤ I/8.
(A0) For unit vectors e: |½∬_{B(0,T/8)²}K(v)·e(f−f')dμdμ| ≤ (CΛ/ℓ)T^{ϵ'}I+Cat∫f dμ, because |f−f'| ≤ (Λ/ℓ)|v|(f^{1−1/Λ}+f'^{1−1/Λ}); pairs with |v| ≥ T/8 give ≤ CT^{−s}M∫f ≤ Cat∫f.

**Lemma U** (P6 in integrated form). Let f be as in (P2), R_* ≤ CT^{−2ϵ'}ℓ, ρ_min < R_* ≤ T/2^{20}. Assume U(x,R_*) ≤ H_1 for all x ∈ E with dist(x,supp f) ≤ 64R_*, and (|q|+a|y|)R_*+aR_*² ≤ H_2 on supp f. Then ∫fp dμ ≤ {T^{ϵ'}(H_1+H_2)+CT^{−2s}}∫f dμ.
*Proof.* J := ∫f dμ. If g(y) ≥ T^{−ϵ'}, then |g−g(y)| ≤ CT^{−ϵ'}g(y) on E∩B(y,64R_*), so y ∈ 𝒴. By (P2) the part of I over {g < T^{−ϵ'}} is ≤ I/8; with P6 ½I ≤ ∫_Gfp dμ, and p ≤ T^{ϵ'/4}Z^{1/2}+Cρ_min on G if δ = δ(ϵ',s) is small. Further
∫f(y)en(y,64R_*)dμ(y) = ∫p(x)(64R_*)^{1−s}∫_{B(x,64R_*)}f dμ dμ(x) ≤ CH_1∫f̃p dμ ≤ 3CH_1I, f̃(x) := sup_{E∩B(x,64R_*)}f,
because f̃ ≤ 2f where g ≥ T^{−ϵ'}, and f̃ ≤ (2T^{−ϵ'})^Λ elsewhere. Cauchy–Schwarz: I² ≤ CT^{ϵ'/2}J∫fZ dμ+CT^{−4s}J² ≤ CT^{ϵ'/2}J{H_1I+J(H_1+H_2)²}+CT^{−4s}J². Absorb I. ∎

**A1: PROVED,** in the form |q| ≤ C_ΛT^{ϵ'}P(r)/r+Car for every ϵ' > 0 (Λ large). f := f_{0,r} is admissible (0 ∈ E). (LE) with X = fe, e = q/|q|, (A0) with ℓ = r/2, and |F| ≤ Car on supp f give |q|∫f ≤ C_ΛT^{ϵ'}r^{−1}P(r)∫f+Car∫f. ∎

**A2: PROVED.** Let f = f_{x_0,h} be admissible for r. Lemma U with ℓ = h/2 ≥ ½T^{−ε/8}r, R_* = T^{−ε/4}r, ϵ' = ε/16. H_1: R_* ≥ t, so by (P1) H_1 = Cat² ≤ CT^{−2ε}ar². H_2: |y| ≤ 3r, and by A1 at the radius 8r |q|R_* ≤ CT^{ε/100−ε/4}(P(8r)+ar²). Hence ∫fp dμ ≤ CT^{ε/16+ε/100−ε/4}(P(8r)+ar²)∫f dμ (T^{−2s} is smaller than T^{−ε}ar²), and the exponent is < −ε/11. ∎

**A3: PROVED.** Apply A2 n times, n := [11(s+2)/ε]+2 (a constant, so 8^nr ≤ T^{1−ε/2} for large T): P(r) ≤ Σ_{i<n}T^{−(i+1)ε/11}64^iar²+T^{−nε/11}·CT ≤ 3T^{−ε/11}ar² ≤ T^{−ε/12}ar². A1 at r = T^εt (≤ T^{1−ε}) gives |q| ≤ T^{2ε}at. ∎

**Theorem B.** Conventions: ε_2 ≤ ε_1 ≤ ε_0/2, ε_2 < ε_0/4, sε_1 ≤ ε_0(s−1) (so t_+ ≤ T_1); r ∈ [t_+,T_1]. A3 is used with ε = ε_7/16 and once with ε_2 in place of ε. In particular |q| ≤ T^{2ε}at, so |q|/r ≤ T^{2ε−ε_2}a.

**Lemma TM (balls of tiny mass).** Let x_1 ∈ E, |x_1| ≤ T/64, t ≤ h ≤ T/64, μ(B(x_1,h)) < T^{−C_3}. There is a Lipschitz f ≥ 0, supp f ⊂ B(x_1,h/2), ∫f dμ > 0, with |∫(q+F)·e f dμ| ≤ C{T^{−C_3/s}h^{−1}+ah(t/h)^{s+1}}∫f dμ for all unit vectors e.
*Proof.* D := d+s. For μ-a.e. x_2 limsup_{ρ→0}ρ^{−d}μ(B(x_2,ρ)) > 0. Fix such an x_2 ∈ B(x_1,h/4); h_j := 2^{−j}h/4. Let j be the first index with μ(B(x_2,h_{j+1})) ≥ 2^{−D}μ(B(x_2,h_j)) (it exists, since D > d), ρ := h_j. Then μ(B(x_2,ρ')) ≤ C(ρ'/h)^DT^{−C_3} for ρ ≤ ρ' ≤ h/2. f(x) := (1−|x−x_2|/ρ)_+; ∫f dμ ≥ cμ(B(x_2,ρ)). In (LE) with X = fe the pairs with |v| ≤ ρ give ≤ (C/ρ)μ(B(x_2,ρ))·sup_x∫_{B(x_2,2ρ)}|x−x'|^{1−s}dμ(x') ≤ (C/ρ)∫f dμ·μ(B(x_2,2ρ))^{1/s} ≤ C∫f dμ·T^{−C_3/s}/h, as D ≥ s. The pairs with |v| > ρ give ≤ C∫f dμ·Σ_{2^i≥ρ}2^{−is}μ(B(x_2,2^{i+1})) ≤ C∫f dμ·(h^{−s}T^{−C_3}+h^{−s}M), and h^{−s}M = ah(t/h)^{s+1}. ∎

**B1: PROVED.** The d+1 intervals [η_*^{2^{i+1}}a,η_*^{2^i}a), 0 ≤ i ≤ d, are disjoint, so one of them contains no eigenvalue of **A**; hence η is bounded below in terms of d, s. On L the eigenvalues are < η²a, on N ≤ a. With m = dim L: (d−1−s)a = tr **A** ≤ mη²a+(d−m)a, m ≤ (s+1)/(1−η²), so m ≤ floor(s)+1 = k for small η_*. (N ≠ {0}, as s < d−1.) |b| ≤ |q|/(ηa) ≤ C_ηT^{2ε}t. ∎

**B2: PROVED.** Let x_1 ∈ E, |x_1| ≤ r, |(x_1)_N−b| ≥ η'r, e := **A**((x_1)_N−b)/|**A**((x_1)_N−b)| ∈ N. As (q+F(x))·e = **A**(x_N−b)·e+O(a|x|²/T), it is ≥ ηη'ar−Ca|x−x_1|−Car²/T ≥ ½ηη'ar on B(x_1,h), h := cηη'r (r/T ≤ T^{−ε_1}). If μ(B(x_1,h/2)) ≥ T^{−C_3}, f_{x_1,h} is admissible for r, and (LE), (A0), A3 give ½ηη'ar ≤ C_Λh^{−1}T^{ϵ'−ε/12}ar²+Cat, false for large T. If not, Lemma TM (radius h/2) gives ½ηη'ar ≤ C{T^{−C_3/s}/h+ah(t/h)^{s+1}}, false for large T (C_3 large). ∎

**B3: PROVED.** By B2 and B1 w ≤ 2η'r, |b| ≤ η'r. If x ∈ S, |x| ≥ r, then |x_L| ≥ (1−Cη')r and 2^7w²r^{−6}|x_L|^6 > w² ≥ |x_N−b|²; so Ψ < 0 there, and X := ½g(Ψ)∇Ψ·1_{|x|<r} is on E the restriction of a Lipschitz field with compact support. ½∇Ψ = (x_N−b)−3·2^7w²r^{−6}|x_L|⁴x_L.
*Pairs in S.* (all segments lie in |z| ≤ 2r) D²Ψ ≥ −Cw²r^{−2}, |D³Ψ| ≤ Cw²r^{−3}. With g = g(Ψ(x)), g' = g(Ψ(x')):
v·(g∇Ψ−g'∇Ψ') = ½(g+g')v·(∇Ψ−∇Ψ')+½(g−g')v·(∇Ψ+∇Ψ') ≥ −C(g+g')w²r^{−2}|v|²+(g−g')(Ψ−Ψ') ≥ −C(g+g')w²r^{−2}|v|².
Together ≥ −Cw²r^{−2}∫fp dμ.
*Pairs with |x| < r, |x'| ≥ 2r.* v_N·(x_N−b) ≥ −|x_N−b||x'_N−b| ≥ −w|x'_N−b|. For |x'| ~ ρ ≤ T_1 |x'_N−b| ≤ C(ρ/r)²Y^*; the sum is ≥ −C∫f·wY^*r^{−2}Σ_{ρ≥2r}ρ^{1−s}M ≥ −Ca(Y^*)²(t/r)^{s+1}∫f (s > 1, w ≤ Y^*). For ρ ≥ T_1: |x'_N−b| ≤ 2ρ, sum ≥ −CwMT_1^{−s}∫f = −Cwat(t/T_1)^s∫f ≥ −Cawr²T^{−1}∫f by the choice of ε_1. The part of ½∇Ψ in L gives ≤ Cw²r^{−1}|v|^{−s} ≤ Cw²r^{−2}|v|^{1−s}: ≤ Cw²r^{−2}∫fp dμ (and ≤ Caw²(t/r)^{s+1}∫f for |v| ≥ T/8).
*External term.* q+F = q_L+**A**x_L+**A**(x_N−b)+O(ar²/T), and x_L·**A**x_L ≤ η²ar²; so (q+F)·½∇Ψ ≥ ηa|x_N−b|²−Cw²(η²a+|q|/r)−Cawr²/T on supp f.
Insert this in (LE) and multiply by 2: B3. ∎

**B4: PROVED** (c = ε_2/2). Let m > c_0+θ_2w². Take g(u) := (u−c_0−½θ_2w²)_+, f as in B3; ∫f dμ > 0. Call x' ∈ S *low* if Ψ(x') ≤ c_0+¼θ_2w²; the other points of S ("top") have mass < T^{−C_3}. For f(x) > 0 and x' low, by Taylor
v·f(x)½∇Ψ(x) ≥ f(x){½(Ψ(x)−Ψ(x'))−Cw²r^{−2}|v|²} ≥ f(x){⅛θ_2w²−Cw²r^{−2}|v|²}, which is ≥ 0 for |v| ≤ c√θ_2 r. The low pairs with |v| ≥ c√θ_2 r cost ≤ Cw²r^{−2}·r^{1−s}M∫f = Caw²(t/r)^{s+1}∫f. The pairs top–top cost ≤ Cw²r^{−2}∫f(x)∫_{top}|v|^{1−s}dμ(x')dμ(x) ≤ Cw²r^{−2}T^{−C_3/s}∫f. So in B3 the right side may be replaced by Cw²{a(t/r)^{s+1}+r^{−2}T^{−C_3/s}}∫f dμ ≤ aw²T^{−ε_2}∫f dμ. On supp f |x_N−b|² ≥ Ψ ≥ ½θ_2w². Hence
ηθ_2aw² ≤ C_2η²aw²+2C_2T^{2ε−ε_2}aw²+Ca(Y^*)²T^{−ε_2(s+1)}+Cawr²/T.
For η_* ≤ θ_2/(4C_2) and large T: w² ≤ C_η{(Y^*)²T^{−ε_2(s+1)}+wr²/T}, so Y(2^{−8}r) ≤ w ≤ T^{−c}Y^*+C_ηr²/T. ∎

**B5: PROVED.** *c_0.* Let x ∈ E, |x| ≤ 2^{−8}r, |x_N−b| = Y(2^{−8}r) ≥ θ_0w. Ψ(x) ≥ θ_0²w²−2^{7−48}w² ≥ ¾θ_0²w² (θ_0² = 2^{−38}). So c_0 ≥ m−θ_2w² ≥ ½θ_0²w².
*Lemma U* for g := (Ψ−c_0/2)_+w^{−2} on E∩B(0,r), g := 0 on the rest of E; f = w^{2Λ}g^Λ (the factor does not matter). |∇Ψ| ≤ Cw on {|z_N−b| ≤ w, |z| ≤ 2r}, so ℓ = cw; g ≥ θ_0²/8 on {Ψ > ¾c_0}, a set of mass ≥ T^{−C_3}. R_* := T^{−ε_7}w > ρ_min, since w ≥ r²/T ≥ t²/T ≥ cT^{−1}; ϵ' := ε_7/3. H_2: |y| ≤ r and |q|R_* ≤ T^{2ε}at·T^{−ε_7}w, so H_2 ≤ CT^{2ε−ε_7}ar². H_1:
(i) w ≥ T^{−ε_7}t: by (P1) U(x,R_*) ≤ Cat²T^{2ε_7(s−1)} ≤ CT^{−2ε_2+2sε_7}ar² ≤ T^{−ε_7}ar² (ε_2 = 16sε_7).
(ii) w < T^{−ε_7}t: let x ∈ E, |x| ≤ 5r/4, R := ¼T^{−2sε_7}r (≥ t), ρ_0 := 2w/b_0(δ) ≤ R/8. As E∩B(x,2R) ⊂ S, |(x'−x)_N| ≤ 2w = b_0ρ_0 there (if dim L < k, enlarge L to dimension k), and the flat case of L5 gives en(x,ρ) ≤ C_δ(R/ρ)^{2δ}V(x,R) for ρ_0 ≤ ρ ≤ R. By (L5.1), and by u(x,ρ) ≤ C(ρ_0/ρ)^{s−1}u(x,ρ_0) for R_* ≤ ρ ≤ ρ_0,
U(x,R_*) ≤ C_δT^{ε_7(s−1)}T^{2δ}{V(x,R)^{1/2}+U(x,R)}.
Here (|q|+a|x|)R+aR² ≤ CT^{−2sε_7}ar², U(x,R) ≤ Cat² ≤ CT^{−2ε_2}ar². For en(x,4R): if μ(B(x,4R)) < T^{−C_3}, it is ≤ CT^{1−C_3}; if not, f_{x,8R} is admissible for r with ε_2 in place of ε (8R ≥ T^{−ε_2/8}r = T^{−2sε_7}r), and A3 gives en(x,4R) ≤ C ar²u(x,8R) ≤ C ar²·at² ≤ C(T^{−ε_2}ar²)². So U(x,R_*) ≤ CT^{ε_7(s−1)+2δ−2sε_7}ar² ≤ T^{−ε_7}ar² (δ small).
Lemma U: ∫fp dμ ≤ CT^{ε_7/3+ε_7/8−ε_7}ar²∫f dμ ≤ T^{−ε_7/5}ar²∫f dμ. ∎

**B6: PROVED.** If w < r²/T, or Y(2^{−8}r) < θ_0w, or the first case of B4 holds, B6 is clear (w ≤ Y^*). Otherwise take f of B5 in B3. On supp f |x_N−b|² ≥ c_0/2 ≥ ¼θ_0²w², so
½ηθ_0²aw² ≤ C_2η²aw²+C_2T^{2ε−ε_2}aw²+Ca(Y^*)²T^{−ε_2(s+1)}+Cawr²/T+CT^{−ε_7/5}aw².
With η_* ≤ θ_0²/(8C_2) and large T: w ≤ T^{−c}Y^*+C_ηr²/T ≤ θ_0Y^*+C_ηr²/T, and Y(2^{−8}r) ≤ w. ∎

**B7: PROVED.** Z(ρ) := Y(ρ)ρ^{−2}. For t_+ ≤ ρ ≤ 2^{−9}T_1 B6 with r = 2^8ρ reads Z(ρ) ≤ 2^{16−19+2}sup_{[2r,T_1]}Z+2^{16}C_η/T, the first factor is ½. For 2^{−9}T_1 ≤ ρ ≤ T_1 Z(ρ) ≤ 2/ρ ≤ 2^{10}/T_1. So sup_{[t_+,T_1]}Z ≤ C/T_1 = CT^{ε_1−1}. ∎

**S2: PROVED (level 2).** Given ε > 0 choose ε_1+3ε_2 < ε. For |x| ≤ t, x ∈ E: |x_N−b| ≤ Y(t_+) ≤ CT^{ε_1−1}T^{2ε_2}t² ≤ T^{ε−1}t²; P := b+L, dim P ≤ k. ∎

## D. Sources and checks
Sources: the sheet `problems/N055-*/problem.tex`; the text `n055_R_audit_version.md`, which the task allowed (I read it during the level 1 attempt; its final induction for Y(r)r^{−2} is the model of B7, which the level 2 list also states); the two input files. Standard facts used: Gaussian subordination, Schur's test, the extension with the weight z^{1−α}, and limsup ρ^{−d}μ(B(x,ρ)) > 0 for μ-a.e. x.
Checks by reading: L2, L4, L5, P6, Lemma U, Lemma TM and B2–B6 were read a second time line by line after they were written.
Checks by computer (sanity checks only, not part of the proof; min of B(ν)/∫ω^{−γ}p_νdν):
- L3, first test, (k,s) = (3,2.5), (3,2), (3,2.9), (5,4.3), (6,5): always ≥ 2.5δ/(s−1).
- L3, second test, chains of Gaussian blobs of radius βω along a line through the centre, exact averages of the kernels, minimum over positive weights, δ = 0.1: (k,s) = (3,2.5): 0.1031, 0.0931 for β = 0.02, 0.01, against δ/(s−1) = 0.0667; (4,3.5): 0.0486, 0.0448 against 0.0400; (7,6.2): 0.0292, 0.0265 against 0.0192. The values stay above δ/(s−1) and approach it, so this constant is nearly attained by radial filaments.
- L4: 3 to 5 parallel radial chains in slabs with b_0 = 0.03, 0.1, 0.5, for (d,s) = (5,3.5), (6,3.5), (8,6.2), (12,6.2): the minimum was above δ/(s−1) in all runs. This is a limited family of measures.
- Two earlier versions of these programs gave smaller or negative values. Both were errors of the programs: neighbouring blobs were treated as points (for uniform balls, d = 5, s = 3.5, this gives 0.0178 for a chain whose exact value is 0.0879), and two singular kernels were subtracted at very small distances.
Order of the constants in S2: ε, ε_0 → ε_1 → ε_2 → ε_7, ε → η_*, θ_2 → C_3 → ϵ', δ → Λ → T.
