Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in all sufficiently large dimensions (problem N112)

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, started 10:56 PT.

**Status: PROVED: there is n₀ such that for every n ≥ n₀ the answer to Problem 5 is yes.** The number n₀ is an absolute constant; it is not computed (one of the theorems used has a constant that is not explicit). Nothing is claimed for small n, in particular not for n = 3.

> **Theorem 1.** There is an absolute constant n₀ with the following property. Let n ≥ n₀, and let K = −K ⊂ ℝⁿ be a convex body such that h_K(u)·|K∩u^⊥| = C for all u ∈ S^{n−1}, with a constant C. Then K is an ellipsoid.
>
> **Proposition 2 (every convex body, every dimension).** Let K ⊂ ℝⁿ, n ≥ 2, be a convex body with 0 in its interior, h its support function and ρ its radial function. Then ⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0 almost everywhere on S^{n−1} (∇ = gradient on the sphere).
>
> **Proposition 3 (a necessary condition in every dimension n ≥ 3).** Let K = −K ⊂ ℝⁿ satisfy the equation of Theorem 1. Let q = ρ^{n−1}, let q_l be its part of degree l in spherical harmonics, a = Rq the mean of q over the great subsphere u^⊥, ν_l the multipliers of R, and λ_l = l(l+n−2). If Σ_lλ_l|ν_l|‖q_l‖² < ∞, then Σ_lλ_lν_l‖q_l‖² + (n−1)·mean[aq(1−ρ/h)] ≤ 0.

**Idea.** For X = ∇h(v) ∈ K and ξ = ∇‖v‖_K ∈ K° we have ⟨X,ξ⟩ ≤ 1. On the sphere this is Proposition 2. For a solution 1/h is, up to a factor, the Radon transform of ρ^{n−1}, a very smooth function in high dimensions. Integration by parts gives upper bounds for h−ρ by the Laplacian of 1/h. This Laplacian is small, because the part of degree 4 of ρ^{n−1} is given by a quartic form without trace, and such forms concentrate on a convex body in a suitable position. The two estimates contradict each other unless K is extremely close to a ball, and then an L² argument finishes the proof.

---

# 1. Notation, normalization, and what is used from the literature

S = S^{n−1} with the normalized measure σ; E f = ∫f dσ, ‖f‖_k = (E|f|^k)^{1/k}. ∇, Δ are the gradient and the Laplacian of S. f_l is the projection of f to the spherical harmonics of degree l; −Δf_l = λ_lf_l. Rf(u) is the mean of f over S∩u^⊥. R is self-adjoint, commutes with Δ, and Rf_l = ν_lf_l with ν_l = 0 for odd l and ν_l = (−1)^{l/2}∏_{j=1}^{l/2}(2j−1)/(n−3+2j) for even l. So ν_2 = −1/(n−1), ν_4 = 3/((n−1)(n+1)), ν_6 = −15/((n−1)(n+1)(n+3)), and |ν_l| decreases for even l.
𝔼, ℙ, Var refer to a random vector X in ℝⁿ. c, C > 0 are absolute constants that may change from line to line, and n ≥ n₀, where n₀ is large enough for all finitely many requirements below. ‖·‖ without index is the Hilbert–Schmidt norm of a tensor, ω_n = |B|, B the unit ball.

*The equation.* Let q = ρ^{n−1}, m = Eq, p = q/m, b = Rp. As |K∩u^⊥| = ω_{n−1}Rq(u), the equation says h·b = const. If K is replaced by tK, then p and b do not change and h is multiplied by t. So after a dilation

 (1.1) b = Rp = 1/h, hence E(1/h) = Ep = 1.

The class of solutions is invariant under linear maps. Let r = min h = min ρ and R₀ = max h = max ρ. By E(1/h) = 1, r ≤ 1 ≤ R₀.

*From the literature.*
- **(L1)** [Hensley 1980; Fradelizi 1999; Kla23, (1.1)] If Z is log-concave and isotropic (𝔼Z = 0, 𝔼Z⊗Z = I), the density of ⟨Z,u⟩ at 0 is between 1/√12 and 1/√2, u ∈ S. If Z is symmetric, the density of ⟨Z,u⟩ is largest at 0.
- **(L2)** [Kla23, Theorem 1.2 and (1.4)] If Z is log-concave and isotropic in ℝⁿ, then Var f(Z) ≤ ϖ𝔼|∇f(Z)|² for all locally Lipschitz f, with ϖ ≤ C log n. (We take ϖ ≥ 1. Any bound ϖ ≤ Cn^{1/2−c} would be enough below.)
- **(L3)** Urysohn's inequality |K| ≤ ω_n(Eh)ⁿ. **(L4)** (Borell) If ξ is a symmetric log-concave real random variable, (𝔼|ξ|^k)^{1/k} ≤ Ck(𝔼ξ²)^{1/2} for k ≥ 2.

---

# 2. The pointwise inequality

**Proof of Proposition 2.** h and ‖·‖_K are convex, positively homogeneous of degree 1. Let v ∈ S be a point where both are differentiable (almost every point). Let X = ∇_{ℝⁿ}h(v), ξ = ∇_{ℝⁿ}‖·‖_K(v). Then X ∈ K (it is the boundary point with normal v), ξ ∈ K°, so ⟨X,ξ⟩ ≤ 1. By homogeneity X = h(v)v+∇h(v) and ξ = ρ(v)^{−1}v+∇(1/ρ)(v) = ρ^{−1}v−ρ^{−2}∇ρ. So h/ρ−ρ^{−2}⟨∇h,∇ρ⟩ ≤ 1. ∎

Put L = (n−1)log ρ = log q, D = 1−ρ/h ∈ [0,1).

**Lemma 2.1.** *Let (1.1) hold and Δb ∈ L²(S). Let g: ℝ → ℝ be nondecreasing, Lipschitz and piecewise C¹. Then for every constant κ*
 (2.1) (n−1)E[g′(L)bD] ≤ E[g(L)Δb] ≤ ‖g(L)−κ‖₂·‖Δb‖₂.
*Proof.* E[g(L)Δb] = −E⟨∇b,∇g(L)⟩ = E[h^{−2}g′(L)⟨∇h,∇L⟩] = (n−1)E[h^{−2}g′(L)ρ^{−1}⟨∇h,∇ρ⟩] ≥ (n−1)E[h^{−2}g′(L)(h−ρ)]. EΔb = 0. (At a point t₀ where g is not differentiable, g′(t₀) may be any number: on {L = t₀} we have ∇ρ = 0 almost everywhere, hence D = 0 by Proposition 2.) ∎

**Proof of Proposition 3.** Apply the computation with g(t) = e^t, without the normalization (1.1): 1/h = a/c₀ with c₀ = ha, so −⟨∇a,∇q⟩ ≥ (n−1)aq(1−ρ/h) almost everywhere, and the mean of ⟨∇a,∇q⟩ is Σλ_lν_l‖q_l‖². ∎

---

# 3. The position

**Lemma 3.1.** *Let K = −K satisfy the equation. After a linear map (K is again a solution), with X uniformly distributed in K:*
(i) *p₂ = 0, that is, E[p v⊗v] = I/n;* (ii) *c√n B ⊂ K ⊂ C√n B;* (iii) *Var f(X) ≤ Cϖ𝔼|∇f(X)|² for locally Lipschitz f;*
(iv) *Σ := 𝔼X⊗X satisfies cI ≤ Σ ≤ CI, and ‖Σ−s²I‖_op ≤ C(ϖ/n)^{1/2} for some s > 0.*
*(For the dilation (1.1), (ii) gives R₀/r ≤ C, so c ≤ r ≤ 1 ≤ R₀ ≤ C.) The ball √n B has the properties (i)–(iv) as well.*

*Proof.* (a) Let K₀ be the linear image of K for which the uniform random vector Z is isotropic. By the equation h_{K₀}(u)·|K₀∩u^⊥|/|K₀| does not depend on u, and the second factor is between 1/√12 and 1/√2 by (L1). So max h_{K₀} ≤ √6 min h_{K₀}. As n = 𝔼|Z|² ≤ (max h_{K₀})² and 𝔼|Z|² ≥ (n/(n+2))(min h_{K₀})², K₀ lies between the balls of radius (n/6)^{1/2} and C√n.
(b) *Small balls.* Let T be positive definite, det T = 1. As |{z: |Tz| ≤ t}| = ω_ntⁿ and |K₀| ≥ ω_n(n/6)^{n/2},
 (3.1) ℙ(|TZ| ≤ t) ≤ (√6 t/√n)ⁿ, t > 0.
So with δ = 1/10, for j ∈ {1,3,6}, 𝔼[|TZ|^{−j}; |TZ| ≤ δ√n] ≤ (1/8)n^{−j/2}, and 𝔼|TZ|^{−j} ≤ Cn^{−j/2}.
(c) *A maximum.* Let φ(T) = 𝔼|TZ|^{−1}. φ(I) ≥ (𝔼|Z|²)^{−1/2} = n^{−1/2}. By (b), for M > 0, φ(T) ≤ (1/8)n^{−1/2}+10n^{−1/2}ℙ(|TZ| ≤ M√n)+M^{−1}n^{−1/2}, and if t₁ is the largest eigenvalue of T, ℙ(|TZ| ≤ M√n) ≤ √2M√n/t₁ by (L1). So φ(T) < n^{−1/2} if t₁ is large, and φ has a maximum over all positive definite T with det T = 1, and by polar decomposition over all T with det T = 1, at some positive definite T; φ(T) ≥ n^{−1/2}. With M = 4 we get ℙ(|TZ| ≤ 4√n) ≥ 1/20.
Let X = TZ. For symmetric M₁ of trace 0 the derivative of φ(e^{sM₁}T) at s = 0 vanishes: 𝔼|X|^{−3}⟨M₁X,X⟩ = 0. So 𝔼[|X|^{−3}X⊗X] = αI with α = φ(T)/n ∈ [n^{−3/2},Cn^{−3/2}]. In polar coordinates ∫_K|x|^{−3}x⊗x dx = (n−1)^{−1}∫_Sρ^{n−1}v⊗v, up to the normalization of the measure. This is (i) for K := TK₀.
(d) *T is bounded.* Let t_i be the eigenvalues of T and Z_i the coordinates of Z in the eigenbasis: t_i²𝔼[|X|^{−3}Z_i²] = α. For the largest one: ℙ(|Z₁| ≤ η) ≤ √2η by (L1), so with η = 1/(40√2), ℙ(|Z₁| > η, |X| ≤ 4√n) ≥ 1/40 and 𝔼[|X|^{−3}Z₁²] ≥ cn^{−3/2}; hence t₁² ≤ C. For every i: 𝔼[|X|^{−3}Z_i²] ≤ (𝔼|X|^{−6})^{1/2}(𝔼Z_i⁴)^{1/2} ≤ Cn^{−3/2} by (b) and (L4); hence t_i² ≥ c.
So (ii) holds, cI ≤ Σ = T² ≤ CI, and (iii) follows from (L2) for f(T·).
(e) *(iv).* By (iii) for f = |x|², Var|X|² ≤ Cϖn. Let s₀² = 𝔼|X|² = tr Σ ∈ [cn,Cn]. If |X| ≥ c₁√n, then ||X|^{−3}−s₀^{−3}| ≤ Cn^{−5/2}||X|²−s₀²|. By (ii), ℙ(|X| ≤ t) ≤ (Ct/√n)ⁿ; so for a small absolute c₁
 (3.2) 𝔼[|X|^{−j}; |X| < c₁√n] ≤ e^{−2n}, 0 ≤ j ≤ 6.
Hence ‖|X|^{−3}−s₀^{−3}‖_{L²} ≤ Cϖ^{1/2}n^{−2}. For e ∈ S, 𝔼⟨X,e⟩⁴ ≤ C, so |s₀^{−3}⟨Σe,e⟩−α| = |𝔼(s₀^{−3}−|X|^{−3})⟨X,e⟩²| ≤ Cϖ^{1/2}n^{−2}. Multiply by s₀³ ≤ Cn^{3/2} and put s² = αs₀³. For the ball everything is clear, (iii) from (L2). ∎

**3.2. From K to the sphere.** ∫_KH(x/|x|)|x|^{−1}dx is proportional to ∫_SHρ^{n−1}. So E[pH] = 𝔼[|X|^{−1}H(X/|X|)]/𝔼|X|^{−1}, and by (ii) and (3.2), for bounded measurable H ≥ 0 on S,
 (3.3) E[pH] ≤ C𝔼[H(X/|X|); |X| ≥ c₁√n]+e^{−n}sup H.
The same holds for p = 1 with X uniform in √n B.

---

# 4. Quartic forms without trace

A symmetric tensor B = (B_{ijkl}) is *traceless* if Σ_iB_{iikl} = 0 for all k,l. Let B[x] = B(x,x,x,x).

**Lemma 4.1.** *Let X be as in Lemma 3.1, B symmetric and traceless, ‖B‖ = 1, and let k ≥ 2 be a power of 2. Then (𝔼|B[X]|^k)^{1/k} ≤ C(ϖ√n+k⁴ϖ²).*

*Proof.* (a) *Poincaré in L^k.* If f is locally Lipschitz, 𝔼f(X) = 0 and k = 2^i ≥ 2, then
 (4.1) (𝔼|f|^k)^{1/k} ≤ Ckϖ^{1/2}(𝔼|∇f|^k)^{1/k}.
Let G be the last factor and A_j = (𝔼|f|^j)^{2/j}. (iii) for |f|^{j/2}, 4 ≤ j ≤ k, and Hölder's inequality give A_j^{j/2} ≤ A_{j/2}^{j/2}+Cϖj²A_j^{(j−2)/2}G² ≤ A_j^{(j−2)/2}(A_{j/2}+Cϖj²G²). So A_j ≤ A_{j/2}+Cϖj²G²; and A₂ ≤ CϖG². Sum over j = 4,8,…,k.
(b) *Four functions.* Let f₃(x) = ‖B(x,·,·,·)‖, f₂(x) = ‖B(x,x,·,·)‖, f₁(x) = |B(x,x,x,·)|, F(x) = B[x]. Then |∇f₃| ≤ 1, |∇f₂| ≤ 2f₃, |∇f₁| ≤ 3f₂, |∇F| = 4f₁.
(c) *Second moments.* 𝔼f₃² ≤ ‖Σ‖_op‖B‖² ≤ C. For fixed k,l let B_{kl} be the matrix (B_{ijkl})_{ij}; tr B_{kl} = 0. By (iii) and (iv) 𝔼⟨B_{kl}X,X⟩² ≤ 4Cϖ𝔼|B_{kl}X|²+(tr(B_{kl}(Σ−s²I)))² ≤ Cϖ‖B_{kl}‖²+‖B_{kl}‖²·n‖Σ−s²I‖²_op ≤ Cϖ‖B_{kl}‖². Sum over k,l: 𝔼f₂² ≤ Cϖ. The functions F_l(x) = B(x,x,x,e_l) are odd, so 𝔼F_l(X) = 0, and Σ_l|∇F_l|² = 9f₂²; by (iii) 𝔼f₁² = ΣVar F_l ≤ Cϖ·9𝔼f₂² ≤ Cϖ².
(d) *The mean of F.* By (iii) the functional g ↦ 𝔼X_ig(X) is bounded by (Cϖ)^{1/2}(𝔼|∇g|²)^{1/2} on the functions g ∈ W^{1,2}(K) with mean 0. By the theorem of Riesz there is u_i with 𝔼X_ig(X) = 𝔼⟨∇u_i,∇g⟩ for all g ∈ W^{1,2}(K) and 𝔼|∇u_i|² ≤ Cϖ. By homogeneity
 4𝔼F(X) = Σ_i𝔼X_i∂_iF(X) = Σ_{i,j}𝔼[∂_ju_i ∂_i∂_jF] ≤ (Σ_i𝔼|∇u_i|²)^{1/2}(𝔼‖D²F‖²)^{1/2} ≤ (Cϖn)^{1/2}·12(𝔼f₂²)^{1/2} ≤ Cϖ√n,
and the same for −F.
(e) By (4.1) and (c), with ‖·‖_k for the norm in L^k(ℙ): ‖f₃‖_k ≤ Ckϖ^{1/2}; ‖f₂‖_k ≤ Cϖ^{1/2}+Ckϖ^{1/2}‖f₃‖_k ≤ Ck²ϖ; ‖f₁‖_k ≤ Cϖ+Ckϖ^{1/2}‖f₂‖_k ≤ Ck³ϖ^{3/2}; ‖F‖_k ≤ |𝔼F|+Ckϖ^{1/2}‖f₁‖_k ≤ Cϖ√n+Ck⁴ϖ². ∎

**Corollary 4.2.** *Let K be as in Lemma 3.1, B as in Lemma 4.1, w ∈ S. For k = 2^i ≥ 2, and in the second line for all real k ≥ 2,*
 (4.2) (E[(p+1)|B[v]|^k])^{1/k} ≤ Cn^{−2}(ϖ√n+k⁴ϖ²)+Ce^{−n/k},
 (4.3) (E[(p+1)|⟨v,w⟩|^k])^{1/k} ≤ Ckn^{−1/2}+Ce^{−n/k}.
*Proof.* |B[v]| ≤ ‖B‖ = 1. By (3.3) with H = |B[v]|^k, B[X/|X|] = |X|^{−4}B[X], and Lemma 4.1, for K and for √n B. The second line in the same way with (L4), since ⟨X,w⟩ is symmetric and log-concave with variance ≤ C. ∎

---

# 5. The Laplacian of b is small

In Sections 5–7 K is a solution as in Lemma 3.1, dilated so that (1.1) holds. Put

 θ = E|p−1| ∈ [0,2], ε = ‖Δb‖₂ = ‖ΔRp‖₂.

p is bounded and sup_lλ_l|ν_l| < ∞ for n ≥ 6, so ε < ∞. As p₀ = 1 and p₂ = 0, b−1 has only parts of degree l ≥ 4, and

 (5.1) ‖b−1‖₂ ≤ ε/λ_4 ≤ ε/(4n).

**Lemma 5.1.** *Let k = 2^i, 2 ≤ k ≤ 4n^{1/8}. Then ε ≤ Cθ^{1−1/k}(ϖn^{−1/2}+k⁴ϖ²n^{−1}+k³n^{−1/2})+e^{−c√n}.*

*Proof.* (a) *The kernel.* If u is uniform in S∩v^⊥ and then w uniform in S∩u^⊥, then t = ⟨v,w⟩ has a density proportional to (1−t²)^{(n−4)/2}, while for w uniform in S it is proportional to (1−t²)^{(n−3)/2}. So R² has the kernel k(t) = c_n(1−t²)^{−1/2}, c_n ∈ (0,1). For functions of t the Laplacian is (1−t²)f″−(n−1)tf′; with z = 1−t²
 Δz^{−s} = 2s(n−2−2s)z^{−s}−2s(n−3−2s)z^{−s−1},
hence Δ²k = Θ with
 (5.2) Θ(t) = c_n[(n−3)²z^{−1/2}−(n−4)(4n−18)z^{−3/2}+3(n−4)(n−6)z^{−5/2}].
Near t = ±1 the functions z^{−1/2}, z^{−3/2}, z^{−5/2} are of the order dist^{−1}, dist^{−3}, dist^{−5} on a manifold of dimension n−1 > 7; so there are no further terms in the sense of distributions, Θ(⟨v,·⟩) ∈ L¹(S), and by the Funk–Hecke formula convolution with Θ multiplies f_l by λ_l²ν_l². Therefore, as ΔR1 = 0,
 (5.3) ε² = ∬(p−1)(v)(p−1)(w)Θ(⟨v,w⟩)dσ(v)dσ(w).
(b) *The power series.* Let e_j = 4^{−j}·binom(2j,j) ≤ 1. The coefficients of t^{2j} in z^{−1/2}, z^{−3/2}, z^{−5/2} are e_j, (2j+1)e_j, (2j+1)(2j+3)e_j/3. So Θ = Σθ_jt^{2j} with |θ_j| ≤ C(j+1)²n². For j = 0 the integral of (p−1)(v)(p−1)(w)t^{2j} is 0; for j = 1 it is ‖E[(p−1)v⊗v]‖² = 0 by (i); for j = 2 it is ‖W‖², W = E[(p−1)v^{⊗4}]. As |Σ_{j≥3}θ_jt^{2j}| ≤ Cn²t⁶(1−t²)^{−3},
 (5.4) ε² ≤ Cn²‖W‖²+Cn²∬|p−1|(v)|p−1|(w)t⁶(1−t²)^{−3}dσdσ, t = ⟨v,w⟩.
(c) *The tensor W* is symmetric, and traceless, because |v| = 1 and E[(p−1)v⊗v] = 0. So ‖W‖ = E[(p−1)B[v]] for a traceless symmetric B with ‖B‖ = 1 (if W ≠ 0). By Hölder's inequality and (4.2)
 ‖W‖ ≤ θ^{1−1/k}(E[(p+1)|B[v]|^k])^{1/k} ≤ θ^{1−1/k}(Cn^{−2}(ϖ√n+k⁴ϖ²)+Ce^{−n/k}).
(d) *The part |t| ≤ 1/2 of (5.4).* By Hölder's inequality for the measure |p−1|⊗|p−1| of mass θ² and (4.3) with the exponent 6k, it is at most Cn²θ^{2−2/k}(∬(p+1)(v)(p+1)(w)|t|^{6k})^{1/k} ≤ Cn²θ^{2−2/k}(kn^{−1/2})⁶ = Cθ^{2−2/k}k⁶/n.
(e) *The part |t| > 1/2.* For fixed v we estimate ∫_{|t|>1/2}(p(w)+1)(1−t²)^{−3}dσ(w). By (ii) p ≤ (R₀/r)^{n−1} ≤ Cⁿ, and ∫_{1−t²≤η}(1−t²)^{−3}dσ(w) ≤ C√n η^{(n−9)/2} for 0 < η ≤ 1/4. For a small absolute η the set {1−t² ≤ η} contributes at most e^{−n}. The rest is at most η^{−3}E[(p+1)1_{|⟨v,w⟩|>1/2}] ≤ e^{−c√n} by (4.3) with an exponent c√n and Chebyshev's inequality. So this part of (5.4) is at most e^{−c√n}.
Take square roots. The terms with e^{−n/k} are smaller than e^{−c√n}. ∎

---

# 6. p is close to 1

**Lemma 6.1.** *If ε(log n)² ≤ 1, then θ ≤ Cε.*

*Proof.* Let M_h = (n−1)log h = −(n−1)log b, so L ≤ M_h. By (ii) h, ρ, b ∈ [c,C]. Hence |log b| ≤ C|b−1|, and by (5.1) ‖M_h‖₂ ≤ Cε. Moreover (n−1)D = (n−1)(1−e^{−(M_h−L)/(n−1)}) ≥ c(M_h−L), because 0 ≤ (M_h−L)/(n−1) = log(h/ρ) ≤ C. So Lemma 2.1 gives for nondecreasing g and every constant κ
 (6.1) E[g′(L)(M_h−L)] ≤ Cε‖g(L)−κ‖₂.

(a) *Very small values of q.* For integers M ≥ 1 let F(M) = σ(L ≤ −M) and A_M = {−M−1 < L ≤ −M}. Let g(t) = min(0,max(−1,t+M)), so g′ = 1 on (−M−1,−M] and 0 elsewhere, and ‖g(L)‖₂² ≤ F(M). On A_M, M_h−L ≥ M−|M_h|. By (6.1) with κ = 0
 Mσ(A_M) ≤ CεF(M)^{1/2}+‖M_h‖₂σ(A_M)^{1/2} ≤ CεF(1)^{1/2}.
As L ≥ −Cn, F(1) = Σ_{1≤M≤Cn}σ(A_M) ≤ CεF(1)^{1/2}Σ_{M≤Cn}1/M. So F(1) ≤ Cε²(log n)².

(b) *q is not much smaller than 1.* Let ϑ = E(1−q)₊ ≤ 1. Take g(t) = −(1−e^t)₊, g′(t) = e^t1_{t<0}, ‖g(L)‖₂² ≤ ϑ ≤ 1. By (6.1) E[e^L1_{L<0}|L|] ≤ Cε+E|M_h| ≤ Cε. On {−1 < L < 0} 1−q ≤ |L| ≤ e·e^L|L|. So ϑ ≤ F(1)+Cε ≤ Cε, since ε(log n)² ≤ 1.

(c) *The mean of q.* E(1/b) = 1+E[(1−b)²/b] ≤ 1+C‖b−1‖₂² ≤ 1+Cε²/n², because Eb = 1. By Urysohn's inequality Eρⁿ = |K|/ω_n ≤ (Eh)ⁿ. So m = Eρ^{n−1} ≤ (Eh)^{n−1} ≤ 1+Cε². Also m ≥ 1−ϑ. Hence E|q−1| = m−1+2ϑ ≤ Cε and |m−1| ≤ Cε. If ε is small, m ≥ 1/2 and θ = E|q/m−1| ≤ 2(E|q−1|+|m−1|) ≤ Cε; otherwise the assertion is trivial, as θ ≤ 2. ∎

---

# 7. Proof of Theorem 1

**7.1. θ is extremely small.** *Claim: θ < exp(−n^{1/10}).* Suppose not. Let k ≥ 2 be the smallest power of 2 with k ≥ log(e/θ); then k ≤ 2+2(1+n^{1/10}) ≤ 4n^{1/8} and θ^{−1/k} ≤ e. As ϖ ≤ C log n, Lemma 5.1 gives
 ε ≤ Cθ(n^{−1/2}log n+n^{−3/5}(log n)²+n^{−1/5})+e^{−c√n} ≤ n^{−1/10}θ.
In particular ε(log n)² ≤ 1, and Lemma 6.1 gives θ ≤ Cε ≤ Cn^{−1/10}θ, a contradiction, since θ > 0 and n ≥ n₀.

**7.2. b is uniformly close to 1.** b = 1/h is Lipschitz on S with a constant C, because h ≥ c and |∇h| ≤ R₀ ≤ C. Let u₀ ∈ S, 0 < s ≤ 1, and let Q be the cap with centre u₀ and radius s. The mean of b over Q is E[p·R1_Q]/σ(Q). The function R1_Q/σ(Q) has mean 1 and is at most 4/sin s: its largest value is the measure of a cap of radius s in S^{n−2} divided by σ(Q), that is
 (I_n/I_{n−1})·∫_0^s sin^{n−3}/∫_0^s sin^{n−2}, I_j = ∫_0^π sin^{j−2}, and I_n ≤ I_{n−1}, ∫_0^s sin^{n−2} ≥ sin(s/2)∫_{s/2}^s sin^{n−3} ≥ ¼ sin s∫_0^s sin^{n−3}.
So |b(u₀)−1| ≤ Cs+4θ/sin s. With s = θ^{1/2} (if θ = 0, let s → 0): |b−1| ≤ Cθ^{1/2} ≤ n^{−2} on S, by 7.1.

**7.3. The end.** So 1−2n^{−2} ≤ h ≤ 1+2n^{−2} on S. Since min ρ = min h and max ρ = max h, the same holds for ρ. So |L| ≤ 4/n, |q−1| ≤ 8/n, |p−1| ≤ 20/n ≤ 1/2, D ≤ 4n^{−2}.
Let V = ‖p−1‖₂². For p ∈ [1/2,3/2], (p−1)log p ≥ ½(p−1)². As E(p−1) = 0 and log p = L−log m,
 ½V ≤ E[(p−1)L] = −(n−1)E[(p−1)log b]−E[(p−1)(M_h−L)].
*First term.* |log b−(b−1)| ≤ (b−1)², and E[(p−1)(b−1)] = Σ_{l≥4}ν_l‖p_l‖² ≥ −|ν_6|V. Hence −(n−1)E[(p−1)log b] ≤ (n−1)|ν_6|V+n·(20/n)·‖b−1‖₂² ≤ 15n^{−2}V+20ν_4²V ≤ Cn^{−2}V.
*Second term.* 0 ≤ M_h−L = −(n−1)log(1−D) ≤ 2(n−1)D. By (2.1) with g(t) = e^t (on the range of L), (n−1)E[qbD] ≤ E[qΔb] = mE[pΔRp] = −mΣλ_lν_l‖p_l‖² ≤ mβV, where β = max{λ_l|ν_l| : l = 6,10,14,…} ≤ C/n². [For even l ≥ 6, λ_{l+4}|ν_{l+4}|/(λ_l|ν_l|) = (1+4/l)(1+4/(l+n−2))(1−(n−2)/(l+n−1))(1−(n−2)/(l+n+1)) < 1 if n ≥ 25, so β = λ_6|ν_6| = 90(n+4)/((n−1)(n+1)(n+3)).] As qb ≥ 1/2, E(M_h−L) ≤ Cn^{−2}V. So |E[(p−1)(M_h−L)]| ≤ Cn^{−3}V.
Together ½V ≤ Cn^{−2}V. For n ≥ n₀ this gives V = 0. So p = 1, ρ is constant, and K is a ball. Undoing the linear maps, the original body is an ellipsoid. ∎

---

# 8. Edge cases and sanity checks

1. *Where the equation is used:* in Lemma 3.1 (a) (bounded ratio of h in the isotropic position, by (L1)), and in the form b = 1/h, b = Rp. *Where K is convex:* Proposition 2, and the concentration on K. No smoothness of K is assumed.
2. *Radon curves.* In the plane R is not smoothing (|ν_l| = 1 for even l), and there are non-elliptic solutions. The proof needs λ_l|ν_l| → 0 in a strong sense; for n = 3, λ_l|ν_l| grows like l^{3/2}, so the method gives only Proposition 3 there.
3. *Degree 2.* λ_2|ν_2| = 2n/(n−1) is not small. The position (i) removes this degree. The linear invariance of the equation is what makes this possible.
4. *Why the logarithm in 6.1(a) is harmless:* the ratio R₀/r is bounded, so log q ≥ −Cn; between the levels −1 and −Cn there are only log n dyadic scales.
5. *Test of Lemma 6.1 on the flat ball B^{n−1}×{0}:* 1/h = (1−u₁²)^{−1/2}, and ‖Δ(1/h)‖₂ is of order 1, so ε is not small, as it must be.
6. *Test of Lemma 4.1 on the cube:* B = traceless part of n^{−1/2}Σe_i^{⊗4}; then |𝔼B[X]| is of order √n. So the factor √n is of the right order.
7. *The number n₀.* All steps are effective, except that the constant in (L2) is not given explicitly in [Kla23].

# 9. Numerical checks (evidence only)

- `code_A/check_basic.py`: Proposition 2 for random symmetric polytopes in ℝ³, ℝ⁵ (minimum of the difference −1·10⁻¹⁵) and ℓ_p balls in ℝ³, ℝ⁵, ℝ⁸; the multipliers of Θ in (5.2) are λ_l²ν_l² for n = 9, 14, 30, l = 0,…,8 (all printed digits).
- `code_A/check_integrated.py`: (2.1) for four functions g and smooth bodies of revolution in ℝ⁴, ℝ¹⁰, ℝ⁴⁰: it holds, the quotient of the two sides is about 1/2; θ/ε is between 0.08 and 0.38 in all cases.

# 10. Bearing on the sheet N112

*New:* Problem 5 has a positive answer in all dimensions n ≥ n₀ (Theorem 1), without symmetry or closeness assumptions. *Open:* every fixed small dimension, in particular n = 3; a value for n₀. Proposition 3 is a new necessary condition for solutions in every dimension; the proof needs Σλ_l|ν_l|‖q_l‖² < ∞, which holds for n ≥ 4 because q is Lipschitz and |ν_l| ≤ 1, and for n = 3 for the same reason.

Proposed sentence for the sheet (after the checks): "For all sufficiently large n the answer is yes: there is n₀ such that every origin-symmetric convex body K ⊂ ℝⁿ, n ≥ n₀, with h_K(u)|K∩u^⊥| = const is an ellipsoid. The number n₀ is not computed."

# 11. Novelty, credit, literature

- *Credit.* The question is from [BP56]. The local theorem (n ≥ 3, near the ball) is [ANRY21]. The choice of the position with q₂ = 0 and the use of the covariance of q and 1/h with the small multipliers ν_4, ν_6 are the coordinator's proposal (`/tmp/coord/N112_linear.md`). The bound R/r ≤ √6 for solutions is item (x)(c) of the sheet (Hensley). Lemma 4.1 (d) is the argument for Stein kernels under a Poincaré inequality (Courtade, Fathi, Pananjady 2019), written out for our case.
- *New as far as I can tell:* Theorem 1; the use of ⟨X,ξ⟩ ≤ 1 at a common direction as a differential inequality for h and ρ (Proposition 2; it is elementary and may be known); Proposition 3; Lemmas 5.1 and 6.1. According to the sheet (openness checks up to December 2026) no global result was known in any dimension n ≥ 3 without symmetry assumptions.
- *References.* [BP56] H. Busemann, C. M. Petty, Math. Scand. 4 (1956), 88–94. [ANRY21] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, Adv. Math. 390 (2021), 107920. [Kla23] B. Klartag, *Logarithmic bounds for isoperimetry and slices of convex sets*, Ars Inveniendi Analytica (2023), Paper No. 4; arXiv:2303.14938 (Theorem 1.2, (1.1) and (1.4) read at the source). D. Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625. M. Fradelizi, Arch. Math. 72 (1999). T. Courtade, M. Fathi, A. Pananjady, Ann. Inst. H. Poincaré Probab. Stat. 55 (2019).

# 12. What an auditor should attack hardest

1. **Lemma 6.1 (a):** the levels M ≥ 1, the use of the same ε for all levels, L ≥ −Cn, and (6.1) with g′ at break points.
2. **Lemma 5.1:** (5.2)–(5.4); that the degree-4 term is a traceless form and that all other terms gain n^{−1/2}; the region |t| > 1/2, where p may be as large as Cⁿ.
3. **Lemma 3.1:** existence of the maximum, (c)–(e); in particular that t₁ ≤ C does not use an upper bound for 𝔼|TZ|².
4. **Lemma 4.1 (c), (d):** the traces, the mean of F.
5. **7.1:** the dependence of k on θ, and that Lemma 5.1 is applied only for k ≤ 4n^{1/8}.
6. **7.3:** signs of ν_l, the choice of g(t) = e^t in (2.1).
7. **(L2):** the only deep input; its use for K after the linear map T with ‖T‖ ≤ C.
