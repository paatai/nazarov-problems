Curated by Paata Ivanisvili

# N055, growth along a sequence of radii: the case s = 2, in every dimension. Self-contained proof

Self-contained text for auditors, 29 December 2026. **Status:** own result, not audited. A longer proof of a more general theorem (the same exponent 2s/3 for more values of s) was checked by a hostile reader. The text below is a second, shorter proof for 1 < s ≤ 3. Its author and one more person have read it completely; no gap is known.

## 0. Statement

Let 1 < s < d and K(v) = v|v|^{−s−1} on ℝ^d∖{0}. A Borel measure μ ≥ 0 on ℝ^d is *nice* if μ(B(x,r)) ≤ Λr^s for all x ∈ ℝ^d, r > 0, with some Λ < ∞. A nice μ is *reflectionless* (for the s-Riesz transform) if for every Lipschitz function f with compact support and ∫f dμ = 0
 ½∬K(x−y)[f(y)χ(x)−f(x)χ(y)]dμ(x)dμ(y)+∫(1−χ(x))∫K(x−y)f(y)dμ(y)dμ(x) = 0,
where χ is a Lipschitz function with compact support and χ = 1 near supp f; the value does not depend on χ. (Jaye–Nazarov; the definition of `paper/reflectionless-cubic-identity`, (1.2).)

**Theorem.** *Let 1 < s ≤ 3 and d > s, s and d otherwise arbitrary, and let μ ≠ 0 be nice and reflectionless. Then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < 2s/3.*

**The case s = 2, d ≥ 4.** For every g < 4/3 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^g. The exponent of Question 10.4 of Jaye and Nazarov (*Reflectionless measures for Calderón–Zygmund operators II*, J. Eur. Math. Soc. 21 (2019), 549–583) is s/2 = 1. So the bound R^{s/2+ε} holds along a sequence of radii, for every ε < 1/3, and ε depends neither on μ nor on Λ nor on d. This is the case of the version "along a sequence of radii" that the sheet names as open. The question as printed (all large R) is not answered.

Only the upper bound of the density is used: no lower bound, and no assumption that the Riesz transform is bounded on L²(μ).

**Quoted results.** (Q1) *Fourier transforms of homogeneous functions* (E. M. Stein, Singular Integrals and Differentiability Properties of Functions, 1970, Chapter III, §3): for a spherical harmonic Y_l of degree l and 0 < Re α < d the Fourier transform of |x|^{α−d}Y_l(x/|x|) is γ_{l,α}|x|^{−α}Y_l(x/|x|), γ_{l,α} = i^{∓l}π^{d/2−α}Γ((l+α)/2)/Γ((l+d−α)/2) (the sign depends on the convention and cancels below; for complex α by analytic continuation). (Q2) The Funk–Hecke formula, Plancherel's theorem, Stirling's formula, Fatou's lemma. No computer-assisted certificate and no theorem of another problem sheet is used.

**Order of choices.** d, s, μ (with Λ = 1), g and A are given; C depends on d, s and on the fixed functions Φ, φ only. *Step 1:* first η, then T → ∞, at the end η → 0. *Steps 3–5:* R ≥ 1 is fixed; in Step 4 first b → 0 for fixed a, then a → 0 (the error O(a) may depend on R); in Step 5 h → 0 for fixed R and φ, and C_φ depends neither on h nor on R nor on μ. *Step 6:* Φ is fixed; η is chosen from C and g alone; then C_η; the iteration is done for fixed R, and R → ∞ comes last. *Section 3:* a and T are fixed, R → ∞, then T → ∞.

## 1. Notation, assumption

K_σ(v) = v|v|^{−σ−1}, K_{s,δ}(v) = v·max(|v|,δ)^{−s−1}. Multiply μ by a constant so that Λ = 1; then θ(x,t) := t^{−s}μ(B(x,t)) ≤ 1, and by dyadic shells
(1) ∫_{|x−y|<r}|x−y|^{1−s}dμ(y) ≤ 2^s r for all x, r.
Suppose that the theorem is false. Then there are 0 < g < 2s/3 and A ≥ 1 with
(2) μ(B(0,r)) ≤ Ar^g for all r ≥ 1.
C denotes constants that depend on d, s and the auxiliary functions only, not on R, A, μ. As g < s, ∫(1+|y|)^{−s}dμ(y) < ∞; so 𝒯_δ := K_{s,δ}∗μ converges absolutely.

## 2. Proof

**Step 1 (𝒯_δ → 0 weakly; cf. Jaye–Nazarov II, Lemma 10.1).** For Lipschitz f with compact support let L(f) = ½∬K(x−y)(f(x)−f(y))dμ(x)dμ(y); by (1) and (2) it converges absolutely. If ∫f dμ = 0, let χ increase to 1 in the definition (Lipschitz constants → 0): L(f) = 0. So L(f) = c∫f dμ for all f, with a fixed vector c. Let f_T = 1 on B(0,T), f_T = 0 off B(0,2T), with Lipschitz constant 1/T, and let η > 0. The pairs with |x−y| < ηT contribute at most Cημ(B(0,2T)) to L(f_T) by (1), the others at most C_ηAT^{g−s}μ(B(0,2T)) by (2). There are arbitrarily large T with 0 < μ(B(0,2T)) ≤ 2^{s+1}μ(B(0,T)), since otherwise μ(B(0,2^kT)) would grow like 2^{(s+1)k}. For these T, |c|μ(B(0,T)) ≤ |L(f_T)| gives |c| ≤ C(η+C_ηAT^{g−s}). T → ∞ and then η → 0: c = 0. Hence for every Lipschitz f with compact support
 ∫f𝒯_δdμ = ½∬K_{s,δ}(x−y)(f(x)−f(y))dμdμ → L(f) = 0 (δ → 0).

**Step 2 (|𝒯_δ(x)| ≤ C for all x ∈ supp μ and δ > 0; cf. Jaye–Nazarov I, Lemma 7.1).** Call r good for x if 0 < μ(B(x,4r)) ≤ 4^{s+1}μ(B(x,r)). For a good r let f = 1 on B(x,r), f = 0 off B(x,2r), with Lipschitz constant 1/r. Since L(f) = 0,
 |∫f𝒯_rdμ| = |½∬[K_{s,r}−K](u−y)(f(u)−f(y))dμdμ| ≤ (1/r)∫_{B(x,3r)}∫_{|u−y|<r}|u−y|^{1−s}dμ(y)dμ(u) ≤ Cμ(B(x,3r)) ≤ C∫f dμ.
As |∇K_{s,r}(v)| ≤ C max(|v|,r)^{−s−1}, |𝒯_r(u)−𝒯_r(x)| ≤ C for |u−x| ≤ 2r; so |𝒯_r(x)| ≤ C. For any δ let r_j = 2^jδ (j ≥ 0) be the first good radius of the form 2^iδ; it exists, because θ(x,4r) > 4θ(x,r) for each r that is not good. For the same reason θ(x,r_i) < ¼θ(x,r_{i+2}) for i < j, so Σ_{i≤j}θ(x,r_i) ≤ C, and |𝒯_δ(x)−𝒯_{r_j}(x)| ≤ CΣ_{i≤j+1}θ(x,r_i) ≤ C. With Step 1 and by density: ∫f𝒯_δdμ → 0 for all f ∈ C_c(ℝ^d).

**Step 3 (the function V).** Let R ≥ 1, χ_R(y) = min{1,max{0,2−|y|/R}}, ν = χ_Rμ, and V(x) = ∫K(x−y)(χ_R(y)−χ_R(x))dμ(y). Then K_{s,δ}∗ν = V_δ+χ_R𝒯_δ, where V_δ is V with K_{s,δ} instead of K, and |V_δ−V| ≤ (1/R)∫_{|x−y|<δ}|x−y|^{1−s}dμ ≤ Cδ/R. So K_{s,δ}∗ν is bounded on supp ν uniformly in δ ≤ 4R (V is bounded by (3) below), and by Step 2 it tends to V weakly in L²(ν) as δ → 0. From |χ_R(y)−χ_R(x)| ≤ min{1,|x−y|/R}, for x ∈ supp ν,
(3) |V(x)| ≤ CΣ_{i≥0}2^{−i}θ(x,2^{−i}R)+CAR^{g−s} ≤ CA.

**Step 4 (the norms of K_{s−a}∗ν).** Let 0 < a ≤ h_0 := min{½,(s−1)/2} and X_a = K_{s−a}∗ν. Since K_{s−a} = ∫_0^∞K_{s,δ}dm_a(δ) with dm_a = a(1−a/(s+1))δ^{a−1}dδ, and since for a → 0 this measure has mass tending to 1 on every interval (0,ε) and to 0 on every compact subset of (0,∞), Step 3 shows: X_a is bounded on supp ν uniformly in a, and X_a → V weakly in L²(ν) as a → 0. (For δ > 4R the kernel is ≤ CRδ^{−s−1}, which gives a contribution O(a).) *Claim:* for 0 < a, b ≤ h_0, h = (a+b)/2, κ = (a−b)/2,
(4) |⟨X_a,X_b⟩−‖X_h‖²| ≤ C(κ²/h)R^{2h}ν(ℝ^d) (norm and product of L²(ν)).
*Proof.* Put σ = s−h; then K_{s−a}(v) = |v|^κK_σ(v) and K_{s−b}(v) = |v|^{−κ}K_σ(v). Exchange y and z and take the mean:
 ⟨X_a,X_b⟩−‖X_h‖² = ∭K_σ(x−y)·K_σ(x−z)[cosh(κ log(|x−y|/|x−z|))−1]dν³ = ⅓∭Σ dν³,
Σ the sum of the integrand over the three choices of the vertex. Let 𝗆 = |y−z| be the smallest and 𝖬 the largest distance. The terms with the vertices y and z add up to K_σ(y−z)·(Φ(y)−Φ(z)), Φ(u) = K_σ(u−x)[cosh(κ log(|u−x|/𝗆))−1], because K_σ is odd. As 𝗆 is the smallest distance, every point of the segment from y to z has distance ≥ c𝖬 from x; so the mean value theorem and the direct bound for the third term give
 |Σ| ≤ Cκ²(1+log(𝖬/𝗆))²(𝖬/𝗆)^{|κ|}𝖬^{−σ−1}𝗆^{1−σ}.
The triples with 𝖬 ≍ 2^i, 𝗆 ≍ 2^{i−j} have measure at most Cν(ℝ^d)2^{is}2^{(i−j)s}, so they contribute at most Cκ²(1+j)²2^{2hi}2^{−j(1+h−|κ|)}ν(ℝ^d). As |κ| ≤ h, the sum over j ≥ 0 and 2^i ≤ 8R is as stated. ∎
In (4) let b → 0 for fixed a: ⟨X_a,V⟩ = ‖X_{a/2}‖²+O(a) (R fixed). Then let a → 0 and use the weak convergence:
(5) lim_{h→0}‖X_h‖² = ∫|V|²dν.

**Step 5 (square function).** *Claim:* for φ ∈ C_c^∞((0,∞)) with ∫φ(t)t^{s−1}dt = 0,
(6) ∫∫_0^∞|r^{−s}∫φ(|y−x|/r)dν(y)|²(dr/r)dν(x) ≤ C_φ∫|V|²dν, C_φ independent of R and μ.
Let 0 < h ≤ h_0, σ = s−h, p = (1−σ)^{−1}|·|^{1−σ}∗ν. Then ∇p = X_h, and X_h is Hölder continuous with exponent h, since ν has growth s = σ+h. Put
 Q_x(ν) = ∫[(y−x)·∇p(y)−(p(y)−p(x))]|y−x|^{−σ−1}dν(y).
The bracket is O(|y−x|^{1+h}), and ∫_{|y−x|<τ}|y−x|^{h−σ}dν(y) ≤ C_hτ^{2h}; so the integral converges absolutely. Moreover ∫Q_xdν(x) = ‖X_h‖²: since σ < s, the two terms may be integrated separately; the second one is antisymmetric in x, y, and the first one is ∫∇p·X_hdν.
*(a) Sum of squares.* If ν has a bounded density and compact support, then for every x
(7) Q_x(ν) = Σ_{l,m}∫_ℝβ_l(ξ)|∫|y−x|^{−σ−iξ}Y_{lm}((y−x)/|y−x|)dν(y)|²dξ, β_l(ξ) = C_1ξ Im k_l(ξ)/(2π(σ−1)),
 C_1 = π^{d/2}Γ((d+1−σ)/2)/Γ((σ−1)/2), k_l(ξ) = Γ((l+σ+iξ)/2)Γ((l−1−iξ)/2)/[Γ((l+d−σ−iξ)/2)Γ((l+d+1+iξ)/2)],
(Y_{lm}) an orthonormal basis of the spherical harmonics. *Proof.* Let x = 0, y = e^tω, dν = e^{σt}H(t,ω)dtdω with H ∈ L²(ℝ×S^{d−1}) (since σ < d), q(t,ω·ω′) = |e^tω−ω′|^{1−σ}, α = e^{−t}(q−1)/(1−σ). Then p(y)−p(0) = e^tf with f = α∗H (convolution in t, integration over ω′), the bracket is e^t∂_tf, and Q_0(ν) = ∫∫∂_tf·H dtdω. The kernel ∂_tα = e^{−t}(∂_tq−q+1)/(1−σ) is O(e^{−|t|}) for |t| ≥ 1 and has an integrable singularity (σ < d). By the Funk–Hecke formula and Plancherel's theorem in t, Q_0(ν) = (2π)^{−1}Σ∫Re[(∂_tα_l)^(ξ)]|ĥ_{lm}(ξ)|²dξ, ĥ_{lm}(ξ) = ∫|y|^{−σ−iξ}Y_{lm}dν, where the index l denotes the Funk–Hecke multiplier. By (Q1), used for |z|^{1−σ} (l = 0, α = d+1−σ), |z|^{σ−d+ζ}Y_l (α = σ+ζ) and |z|^{1+ζ}Y_l (α = d+1+ζ), |z|^{1−σ}∗(|z|^{σ−d+ζ}Y_l) = C_1K_l(ζ)|z|^{1+ζ}Y_l for −σ < Re ζ < −1: the convolution converges absolutely, because 0 < Re α for the first two exponents and the sum of their real parts is d+1+Re ζ < d; the product of the two Fourier transforms is a multiple of the third one, the signs cancel, and the powers of π give π^{d/2}. With z = ω and polar coordinates z′ = e^{−t}ω′ this says for −σ < Re ζ < −1
 ∫q_l(t)e^{−(1+ζ)t}dt = C_1K_l(ζ), K_l(ζ) = Γ((l+σ+ζ)/2)Γ((l−1−ζ)/2)/[Γ((l+d−σ−ζ)/2)Γ((l+d+1+ζ)/2)], K_l(iξ) = k_l(ξ);
hence ∫(q_l′−q_l)e^{−(1+ζ)t}dt = ζC_1K_l(ζ). Continue this analytically to ζ = iξ. For l = 0 one crosses the simple pole ζ = −1, and this replaces q_0′−q_0 by q_0′−q_0+|S^{d−1}|, which is the constant in ∂_tα. For l = 1 no pole is crossed, since q_1′−q_1 = O(e^{3t}) at −∞, and ζK_1(ζ) is regular at 0. For l ≥ 2 the first pole is ζ = l−1 ≥ 1. So (∂_tα_l)^(ξ) = iξC_1k_l(ξ)/(1−σ), and its real part is C_1ξ Im k_l(ξ)/(σ−1). ∎
*(b) Positivity.* Let ξ > 0, η = ξ/2 and let A(a) = arg Γ(a+iη) be the continuous branch that tends to 0 for η → 0 if a > 0. Then A′(a) = Σ_{n≥0}η/((a+n)²+η²) > 0, so A is increasing on ℝ. The argument of k_l(ξ) is
 Θ_l = A((l+σ)/2)+A((l+d−σ)/2)−A((l−1)/2)−A((l+d+1)/2).
*Θ_l > 0:* Θ_l = ∫_0^{(d+1−σ)/2}[A′((l−1)/2+v)−A′((l+σ)/2+v)]dv, and A′(u) > A′(u+(σ+1)/2) for u ≥ −½, term by term. *Θ_l < π:* A(a) = A(a+2)−arg(a+iη)−arg(a+1+iη), and for a ≥ −½ the two arguments have a sum ≤ π; with a = (l−1)/2
(8) π−Θ_l ≥ [A((l+3)/2)−A((l+σ)/2)]+[A((l+d+1)/2)−A((l+d−σ)/2)] > 0, because σ ≤ 3: the first bracket is ≥ 0 and the second one is > 0. (This includes σ = s = 3, which is needed for the compactness in (c).)
So β_l(ξ) > 0 for all l and all ξ ≠ 0, in every dimension d > σ (β_l is even).
*(c) Lower bound for l = 0.* As η → 0, Θ_0 → π, and by (8) π−Θ_0 ≥ A((d+1)/2)−A((d−σ)/2) ≥ cη for 0 < η ≤ 1; so sin Θ_0 ≥ cη and β_0(ξ) ≥ cξ² for small ξ. For ξ → ∞ Stirling's formula gives |k_0(ξ)| ≍ ξ^{σ−1−d} and Θ_0 ≍ 1/ξ, so β_0(ξ) ≍ ξ^{σ−d−1}. All this holds uniformly for σ ∈ [s−h_0,s], since d > s. By compactness
(9) β_0(ξ) ≥ c·min{ξ²,|ξ|^{−d}} with c = c(d,s) > 0 for all σ ∈ [s−h_0,s) (here −d ≤ σ−d−1).
*(d) From densities to ν.* Keep x fixed and mollify only the measure: ν_ε = ν∗ϖ_ε, ϖ_ε = ε^{−d}ϖ(·/ε), 0 ≤ ϖ ∈ C_c^∞(B(0,1)), ∫ϖ = 1. Then K_σ∗ν_ε = X_h∗ϖ_ε has no larger Hölder norm, and ν_ε(B(x,r)) ≤ Cr^s with C independent of ε, so ∫_{|y−x|<τ}|y−x|^{h−σ}dν_ε ≤ C_hτ^{2h}; hence Q_x(ν_ε) → Q_x(ν). All terms of (7) are ≥ 0. Keep only l = 0 and use Fatou's lemma in ξ; then integrate over x with respect to ν:
(10) ∫∫β_0(ξ)|∫|y−x|^{−σ−iξ}dν(y)|²dξdν(x) ≤ C‖X_h‖².
*(e) Conclusion.* Let φ_σ ∈ C_c^∞((0,∞)) with ∫φ_σ(t)t^{σ−1}dt = 0. By Plancherel's theorem in log r the integral ∫_0^∞|r^{−σ}∫φ_σ(|y−x|/r)dν(y)|²dr/r equals (2π)^{−1}∫|M(ξ)|²|∫|y−x|^{−σ−iξ}dν(y)|²dξ, M(ξ) = ∫φ_σ(t)t^{σ+iξ}dt/t. M is rapidly decreasing and M(0) = 0, so |M|² ≤ Cβ_0 by (9). Choose φ_σ → φ in C_c^∞ as h → 0 (subtract a small multiple of a fixed function), and use (10), Fatou's lemma and (5). This is (6). ∎

**Step 6 (iteration).** Let Φ ∈ C_c^∞((½,4)), 0 ≤ Φ ≤ 1, Φ = 1 on [1,2], and φ(t) = sΦ(t)+tΦ′(t); then φ(t)t^{s−1} = (t^sΦ)′, so ∫φt^{s−1}dt = 0. Let
 F_r(x) = r^{−s}∫Φ(|y−x|/r)dμ(y), U_r(x) = −r∂_rF_r(x) = r^{−s}∫φ(|y−x|/r)dμ(y),
and let 𝒮(R) be the left side of (6) for ν = χ_Rμ. A nice measure has no atoms, so θ(x,t) ≤ Σ_{j≥1}2^{−js}F_{2^{−j}t}(x). For x ∈ supp ν and t ≤ R, F_t(x) = F_R(x)+∫_t^RU_τ(x)dτ/τ, F_R(x) ≤ CAR^{g−s}. Insert this in (3) and use s > 1 and the Cauchy–Schwarz inequality:
(11) |V(x)|² ≤ CA²R^{2(g−s)}+C∫_0^R(τ/R)^{1/2}|U_τ(x)|²dτ/τ.
For x ∈ B(0,2R) and τ ≤ R, U_τ(x) depends only on μ in B(0,6R); so it is the same for the measure χ_{6R}μ ≥ ν. For ηR ≤ τ ≤ R, |U_τ(x)| ≤ C_ηAR^{g−s}. With ν(ℝ^d) ≤ CAR^g, (6) and (11) give for 0 < η ≤ 1, R ≥ 1
(12) 𝒮(R) ≤ Cη^{1/2}𝒮(6R)+C_ηA³R^{3g−2s}, and by (3) also 𝒮(R) ≤ CA³R^g.
Choose η with Cη^{1/2}6^g ≤ ½ and iterate (12): the first term tends to 0, and as 3g < 2s the second ones form a convergent series: 𝒮(R) ≤ C′A³R^{3g−2s} → 0 as R → ∞. By Fatou's lemma ∫∫_0^∞|U_τ(x)|²(dτ/τ)dμ(x) = 0. As μ ≠ 0, there is a point x for which F_r(x) does not depend on r. By (2) F_r(x) → 0 as r → ∞, so F_r(x) = 0 for all r, and μ(ℝ^d∖{x}) = 0. So μ is a point mass; but a nice measure has no atoms. This is a contradiction. ∎

## 3. The end point g = 2s/3

*Also limsup_{R→∞}R^{−2s/3}μ(B(0,R)) = ∞.* Suppose that (2) holds with g = 2s/3, so 3g = 2s. Steps 1–5 use only g < s and remain valid. Let 𝒜(R) = sup_{t≥R}t^{−g}μ(B(0,t)) ≤ A, a decreasing function of R ≥ 1.
*(a)* In Step 6 only balls of radius ≥ R about 0 enter with (2): for x ∈ supp ν the last term of (3) and F_R(x) are ≤ C𝒜(R)R^{g−s}, |U_τ(x)| ≤ C_η𝒜(R)R^{g−s} for ηR ≤ τ ≤ R, and ν(ℝ^d) ≤ C𝒜(R)R^g. So 𝒮(R) ≤ Cη^{1/2}𝒮(6R)+C_η𝒜(R)³. As 𝒜(6R) ≤ 𝒜(R) and Cη^{1/2}6^g ≤ ½, the iteration gives 𝒮(R) ≤ C𝒜(R)³ for all R ≥ 1. By Fatou's lemma 𝒮_∞ := ∫∫_0^∞|U_τ(x)|²(dτ/τ)dμ(x) ≤ CA³ < ∞.
*(b)* Fix 0 < a < s/3 and put w(τ) = min{(τ/R)^s,(τ/R)^{2a}}. By (2) F_t(x) = ∫_t^∞U_τ(x)dτ/τ. For x ∈ B(0,R), R^{−s}μ(B(0,R)) ≤ 2^sθ(x,2R) ≤ C∫_0^∞min{(τ/R)^s,1}|U_τ(x)|dτ/τ, so by the Cauchy–Schwarz inequality (R^{−s}μ(B(0,R)))² ≤ C∫_0^∞w(τ)|U_τ(x)|²dτ/τ. Integrate over B(0,R):
 (R^{−g}μ(B(0,R)))³ = R^{−2s}μ(B(0,R))³ ≤ C∫_{B(0,R)}∫_0^∞w(τ)|U_τ(x)|²(dτ/τ)dμ(x).
For T > 1 the part τ < R/T is ≤ CT^{−s}𝒮_∞. The part R/T ≤ τ ≤ TR is ≤ CT^{2a}∫∫_{R/T}^∞|U_τ|²(dτ/τ)dμ → 0 as R → ∞. For τ > TR, |U_τ(x)| ≤ Cτ^{−s}μ(B(0,5τ)) ≤ CAτ^{g−s}, so this part is ≤ CA³R^gR^{−2a}(TR)^{2a+2g−2s} = CA³T^{−2(s/3−a)}. Let R → ∞, then T → ∞: R^{−g}μ(B(0,R)) → 0, that is, 𝒜(R) → 0.
*(c)* By (a) 𝒮(R) → 0, so all U_τ vanish μ-almost everywhere, and the contradiction is the same as at the end of Step 6. ∎

## 4. For the auditor

1. *What is quoted* stands in Section 0. The positivity in Step 5 (b) is also Corollary 1.3(a) of `paper/riesz-square-function`; it is proved here.
2. *The bound (9) with ξ² must not be replaced by a quotation of Section 4.3 of `paper/riesz-square-function`:* the lemma there holds for all pairs that are positive in the weak sense and gives only ξ⁴ near 0; the square functions there have a second vanishing moment. The function φ of Step 6 has only one.
3. The places to look at first: (4); the passage from densities to ν in (d); (8) and (9).
4. *Tests* (second reader, own programs): (7) on the measure e^{−|y|²/2}ℋ² on a plane in ℝ⁴ with all harmonics up to l = 400, σ = 1.5, 1.8, 1.95: direct value and sum of squares agree to 4·10⁻⁸. (5) for the same measure: ‖X_h‖² = 31.40, 33.33, 33.568 for h = 0.1, 0.01, 0.001, and ∫|V|²dν = 33.594. The bound for |Σ| in Step 4: quotient ≤ 0.80 in 4·10⁵ random triangles for each choice of d = 3, 4, 6 and h = 0.1, 0.01, 0.001. 0 < Θ_l < π and (8) on grids for d = 2–20, 30, 45, 58, 80, l ≤ 60, 10⁻³ ≤ ξ ≤ 10³, 1.02 ≤ σ ≤ 3. For the range 2 < s ≤ 3: (7) on the measure e^{−|y|²/2}ℋ³ on a hyperplane in ℝ⁴, σ = 2.2, 2.6, 2.95: agreement to 3·10⁻⁸; β_0/min{ξ²,|ξ|^{−d}} is bounded below up to σ = 3.
