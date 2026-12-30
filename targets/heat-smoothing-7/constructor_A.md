Curated by Paata Ivanisvili

# N213, constructor A: heat smoothing for 2 < p ≤ 4 with one logarithm

> **Notes of the integrator, 30 December 2026, 01:05 PT.** This is the audited text (original md5 bd85a3eaa0077a230614b4e4d46b521c, `targets/heat-smoothing-7/constructor_A.md` of the exchange folder) with dated notes [N1]–[N6] at the places that the hostile audit
> (issues 1–6 in `audit_hostile_A.md`) asks to change. The original sentences are kept. The final proofs, mostly in the shorter form of the blind reconstruction, are in `paper/heat-smoothing-one-logarithm`. notes_A.md is not included: it is work in progress.


Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7/`.
Times (PT): start Tuesday 29 December 2026, afternoon; first decision 20:10; proof complete 21:30; this report 22:30.

**Status: PARTIAL.** Proved: for 2 ≤ p ≤ 4, on every discrete cube and for every tail function f of level d, ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(e/t))‖f‖_p for 0 < t ≤ 1 and ≤ exp(−c d t)‖f‖_p for t ≥ 1, with an absolute constant c > 0;
consequently ‖Δf‖_p ≥ c (d/log(ed))‖f‖_p and ‖e^{−tΔ}f‖_p ≤ exp(−c_p d t/log(ed))‖f‖_p for all t ≥ 0. The best rate known before is d/(log d)² (for all p ≥ 2). So one of the two logarithms is removed for 2 < p ≤ 4.
NOT claimed: the conjecture (rate c_p d) for any p > 2; any improvement for p > 4; that the remaining logarithm is necessary.

## 1. Claims (self-contained)

> **Setting.** n ≥ 1, {−1,1}^n with the uniform probability measure, E its mean, ‖f‖_p = (E|f|^p)^{1/p}. For f: {−1,1}^n → ℝ write f = Σ_S a_S w_S, w_S(x) = ∏_{j∈S}x_j. Δw_S = |S|w_S, e^{−tΔ}f = Σ_S e^{−t|S|}a_Sw_S.
> For 1 ≤ d ≤ n let T_d be the space of all f with a_S = 0 for |S| < d.
>
> **Theorem A.** There is an absolute constant c > 0 such that for all 2 ≤ p ≤ 4, all n ≥ d ≥ 1 and all f ∈ T_d
>   (A1) ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(e/t))‖f‖_p for 0 < t ≤ 1, and ‖e^{−tΔ}f‖_p ≤ exp(−c d t)‖f‖_p for t ≥ 1;
>   (A2) ‖Δf‖_p ≥ c (d/log(ed))‖f‖_p.
>
> [N6, 30 Dec 2026] (audit, issue 6) The proof in 4.6 gives c = 1/(18e) for 0 < t ≤ 1, because (2/t)^{1/L} ≤ e; the blind reconstruction gives c = 1/27 for (A1) and 1/28 for (A2).
>
> **Theorem B.** For every 2 < p ≤ 4 there is c_p > 0 such that for all n ≥ d ≥ 1 and all f ∈ T_d
>   (B1) E|f|^{p−2}f·Δf ≥ c_p (d/log(ed)) E|f|^p;   (B2) ‖e^{−tΔ}f‖_p ≤ exp(−c_p d t/log(ed))‖f‖_p for all t ≥ 0.
>
> [N1, 30 Dec 2026] The constant can be taken absolute for 2 ≤ p ≤ 4 (audit, issue 1; blind reconstruction: c = 1/75): the two-point quotient of section 4.7 lies in [3/4, 2] for all p ∈ [2,4].
>
> **Theorem C (monotone quantity).** Let 1 < q ≤ 2, f ≠ 0 any real function on {−1,1}^n, B(t,T) = E(e^{−TΔ}((e^{−tΔ}f)²))^q, t ≥ 0, T ≥ 0. Let L > 0, T_1 > 0, t_1 ≥ 0 and T(t) = T_1+L(t−t_1). Then
>   𝒬(t) := −(1/(2q))·(d/dt) log B(t,T(t)) ≥ 0 satisfies 𝒬(t) ≤ (1−e^{−2T_1})^{−1/L}𝒬(t_1) for all t ≥ t_1.

Remarks. The same statements hold for functions with values in a real or complex Hilbert space (|u|² in place of u²; section 4.8), and in Gauss space for the Ornstein–Uhlenbeck semigroup and finite Hermite expansions (section 4.8).

## 2. Claim ledger
- Theorems A, B, C: [proved] (section 4). Not audited yet.
- Numerical checks: every step on random functions, n ≤ 6 (code_A/check_thm1.py, check_p_general.py, check_C1_identity.py, c1_test.py), Theorems A and C on structured functions, n ≤ 8 (check_thmC_structured.py): [numerical, no failure].
- Full rate c_pd for some p > 2: [open]. Heuristic evidence that the last logarithm is an artefact of the method: notes_A.md, sections 1.26, 1.27 [heuristic].
- Attempts to remove it: notes_A.md, sections 1.12–1.30 [failed, reasons recorded]; summary in section 5.

## 3. Idea
B(t,T) mixes the heat flow of f (time t) with an average of the square of the solution (time T); B(t,0) = E|e^{−tΔ}f|^{2q}. On a line T = T_1+Lt the logarithm of B is convex up to the curvature term 2c_T𝒩, c_T = 1/(e^{2T}−1) (this is a two-parameter version
of the monotonicity of a parabolic frequency function; the curvature term comes from the kernel of e^{−TΔ}, a product measure). Its time integral is L^{−1}·log(1/T_1), and the price for a large slope L is a factor L in the initial value. With L = log(1/t) one logarithm is lost.
The argument uses no random restriction, no hypercontractivity and no polynomial approximation.

## 4. Proofs [proved]
### 4.0 Notation
σ_iu = u∘(flip of x_i), D_iu = (u−σ_iu)/2, Δ = ΣD_i (self-adjoint, D_i² = D_i, the D_i commute), P_t = e^{−tΔ}. P_tu(x) = E_y p_t(x,y)u(y) with p_t(x,y) = ∏_i(1+e^{−t}x_iy_i); so P_t preserves positivity, P_t1 = 1, and P_tu > 0 for t > 0 if 0 ≠ u ≥ 0.
Γ(u) = Σ_i(D_iu)², Γ_2(u) = Σ_i(D_iu)²+Σ_{i≠j}(D_iD_ju)², c_T = 1/(e^{2T}−1) for T > 0. 1 < q ≤ 2, a = q−1 ∈ (0,1].

### 4.1 Lemma 1 (identities). Δ(u²) = 2uΔu−2Γ(u), and 2Σ_iD_iu·D_iΔu = ΔΓ(u)+2Γ_2(u) for real u.
*Proof.* 2uD_iu−D_i(u²) = u²−uσ_iu−½(u²−(σ_iu)²) = ½(u−σ_iu)² = 2(D_iu)². For the second identity let v = D_iu. Then D_i(v²) = 0 because σ_iv = −v; D_iΔu = D_iv+Σ_{j≠i}D_jv = v+Σ_{j≠i}D_jv; and 2vD_jv = D_j(v²)+2(D_jv)² for j ≠ i.
So 2D_iu·D_iΔu = 2v²+Δ(v²)+2Σ_{j≠i}(D_jD_iu)². Sum over i. ∎
Consequently, for u = P_tf: ∂_t(u²) = −Δ(u²)−2Γ(u) and ∂_tΓ(u) = −ΔΓ(u)−2Γ_2(u).                                   (4.1)

### 4.2 Lemma 2 (local inequality). For real u, T > 0 and every point x: (P_TΓ(u))² ≤ P_T(u²)·(P_TΓ_2(u)+c_TP_TΓ(u)) at x.
*Proof.* Let ρ = e^{−T} and let W(y) = p_T(x,y), the density of a product probability measure whose i-th factor gives the two values of y_i the probabilities (1±ρ)/2. Let <·,·>, ‖·‖ be the scalar product and the norm of L²(W), and let Π_i be the orthogonal projection of L²(W) onto the functions whose W-mean in the variable y_i is 0.
The Π_i commute, and Π_i commutes with D_j for j ≠ i, because these operators act in different variables and W is a product.
For fixed other variables the W-variance of u in y_i is ((1−ρ²)/4)(difference of the two values)² = (1−ρ²)(D_iu)², and (D_iu)² does not depend on y_i. Hence E_W(D_iu)² = (1−ρ²)^{−1}‖Π_iu‖² = (1+c_T)‖Π_iu‖², because (1−e^{−2T})^{−1} = 1+c_T.
For i ≠ j apply this twice: E_W(D_iD_ju)² = (1+c_T)‖Π_iD_ju‖² = (1+c_T)‖D_jΠ_iu‖² = (1+c_T)²‖Π_jΠ_iu‖².
Let 𝓛 = (1+c_T)Σ_iΠ_i. Then <𝓛u,u> = (1+c_T)Σ‖Π_iu‖² = P_TΓ(u)(x), and since <Π_iu,Π_ju> = ‖Π_iΠ_ju‖²,
 ‖𝓛u‖² = (1+c_T)²[Σ_i‖Π_iu‖²+Σ_{i≠j}‖Π_iΠ_ju‖²] = P_TΓ_2(u)(x)+[(1+c_T)²−(1+c_T)]Σ_i‖Π_iu‖² = P_TΓ_2(u)(x)+c_TP_TΓ(u)(x).
The claim is the Cauchy–Schwarz inequality <𝓛u,u>² ≤ ‖u‖²‖𝓛u‖². ∎

### 4.3 Lemma 3 (positive functions). Let g > 0, B = E g^q, dπ = (g^q/B)dx, ν = Δg/g, ν_a = Δ(g^a)/g^a, μ = aν+ν_a. Then E_πν_a = E_πν, E_πμ = qE_πν, and E_π μ(ν−ν_a) ≥ 0.
*Proof.* E g^qν_a = E gΔ(g^a) = E g^aΔg = E g^qν, so E_πμ = (a+1)E_πν. For the inequality put r_i = σ_ig/g. Then ν = ½Σ_i(1−r_i), ν_a = ½Σ_i(1−r_i^a), and
 g^qμ(ν−ν_a) = ¼g^{1+a}Σ_{i,j}(r_i^a−r_i)·(a(1−r_j)+1−r_j^a).
The terms with i = j are ≥ 0: both factors are ≥ 0 if r_i ≤ 1 and ≤ 0 if r_i ≥ 1. Let i ≠ j and consider the sum of the (i,j)- and the (j,i)-term over the four points of a two-dimensional face in the directions i, j. Let g take there the values α, β, γ, δ, with α opposite to δ.
If x is a value and y, z are its two neighbours, the two terms at this point add up to ¼F(x;y,z), where
 F(x;y,z) = x^{1+a}[(r^a−r)(a(1−s)+1−s^a)+(s^a−s)(a(1−r)+1−r^a)], r = y/x, s = z/x,
          = (1+a)[x(y^a+z^a)−x^a(y+z)]+2a x^{a−1}yz−2x^{1−a}(yz)^a+(1−a)(yz^a+zy^a).
The first bracket is a sum over the two edges at x of xy^a−x^ay, which is antisymmetric in (x,y); so it cancels in the sum over the four points. With m = βγ and m' = αδ we have βγ^a = mγ^{a−1}, β^{1−a} = m^{1−a}γ^{a−1}, etc., and the rest is
 F(α;β,γ)+F(δ;β,γ)+F(β;α,δ)+F(γ;α,δ) = 2(α^{a−1}+δ^{a−1})[am+(1−a)m'−m^am'^{1−a}]+2(β^{a−1}+γ^{a−1})[am'+(1−a)m−m'^am^{1−a}].
Both brackets are ≥ 0 by the weighted inequality between the arithmetic and the geometric mean. Every pair i ≠ j and every point is covered by such faces. ∎

### 4.4 Lemma 4 (derivatives). Let f ≠ 0 be real, u = P_tf, g = P_T(u²), G = P_TΓ(u), K = P_TΓ_2(u), B(t,T) = E g^q, b = log B. For t ≥ 0, T > 0 let π, ν, ν_a, μ be as in Lemma 3 (g > 0 because u ≠ 0), θ = G/g, 𝒩 = E_πθ ≥ 0, κ = E_πν. Then
 (i) ∂_Tb = −qκ, ∂_tb = −qκ−2q𝒩;  (ii) ∂_T𝒩 = −Cov_π(θ,μ);  (iii) ∂_Tκ ≤ −q^{−1}Var_π(μ);  (iv) ∂_tκ = ∂_Tκ−2Cov_π(θ,μ);
 (v) ∂_t𝒩 ≤ −Cov_π(θ,μ)−2qVar_π(θ)+2c_T𝒩;  (vi) 0 ≤ κ ≤ 8𝒩.
*Proof.* All functions are smooth in t and T. By (4.1) ∂_Tg = −Δg, ∂_TG = −ΔG, ∂_tg = −Δg−2G, ∂_tG = −ΔG−2K. We use that Δ is self-adjoint and that E g^qν = E g^aΔg = Bκ, E g^aG = B𝒩, E_πμ = qκ (Lemma 3).
(i) ∂_TB = −qE g^aΔg and ∂_tB = −qE g^a(Δg+2G).
(ii) ∂_TE g^aG = −E[a g^{a−1}Δg·G+g^aΔG] = −E[a g^{a−1}Δg·G+G·Δ(g^a)] = −B E_πθμ. So ∂_T𝒩 = −E_πθμ+qκ𝒩 = −Cov_π(θ,μ).
(iii) ∂_TE g^aΔg = −E[a g^{a−1}(Δg)²+g^aΔ²g] = −E[a g^{a−1}(Δg)²+Δ(g^a)Δg] = −B E_πνμ. So ∂_Tκ = −E_πνμ+qκ². Since qν = aν+ν = μ+(ν−ν_a), Lemma 3 gives E_πνμ ≥ q^{−1}E_πμ², and q^{−1}(E_πμ)² = qκ².
(iv) ∂_tE g^aΔg = −E[a g^{a−1}(Δg+2G)Δg+g^aΔ(Δg+2G)] = ∂_TE g^aΔg−2B E_πθμ. So ∂_tκ = −E_πνμ−2E_πθμ+κ(qκ+2q𝒩) = ∂_Tκ−2Cov_π(θ,μ).
(v) ∂_tE g^aG = −E[a g^{a−1}(Δg+2G)G+g^aΔG+2g^aK] = −B(E_πθμ+2aE_πθ²)−2E g^aK. Lemma 2 says gK ≥ G²−c_TgG at every point, so E g^aK ≥ B(E_πθ²−c_T𝒩). Hence ∂_t𝒩 ≤ −E_πθμ−(2a+2)E_πθ²+2c_T𝒩+𝒩(qκ+2q𝒩), and 2a+2 = 2q.
(vi) Bκ = E g^aΔg = Σ_iE D_i(g^a)·D_ig. Fix i and a point, x = g, y = σ_ig. For 0 ≤ s ≤ 1 we have s^a ≥ s, so 1−s^a ≤ 1−s and 0 ≤ (x^a−y^a)(x−y) ≤ (x−y)²max(x,y)^{a−1}. Next D_ig = P_TD_i(u²) = P_T(D_iu·(u+σ_iu)), so
 (D_ig)² ≤ P_T((D_iu)²)·P_T((u+σ_iu)²) ≤ P_T((D_iu)²)·2(x+y) ≤ 4P_T((D_iu)²)max(x,y). Therefore 0 ≤ D_i(g^a)D_ig ≤ 4P_T((D_iu)²)(x^a+y^a). The function P_T((D_iu)²) is invariant under σ_i; so E D_i(g^a)D_ig ≤ 8E g^aP_T((D_iu)²). Sum over i. ∎

### 4.5 Proof of Theorem C
Let ℓ = L+1. On the line, (d/dt)b(t,T(t)) = ∂_tb+L∂_Tb = −2q(𝒩+(ℓ/2)κ), so 𝒬 = 𝒩+(ℓ/2)κ ≥ 0. By Lemma 4
 𝒬' = ∂_t𝒩+L∂_T𝒩+(ℓ/2)(∂_tκ+L∂_Tκ) ≤ −2qVar_π(θ)−2ℓCov_π(θ,μ)−(ℓ²/(2q))Var_π(μ)+2c_T𝒩 = −(1/(2q))Var_π(2qθ+ℓμ)+2c_T𝒩 ≤ 2c_{T(t)}𝒬.
Since 2c_τ = (d/dτ)log(1−e^{−2τ}), ∫_{t_1}^t2c_{T(s)}ds = L^{−1}log[(1−e^{−2T(t)})/(1−e^{−2T_1})] ≤ −L^{−1}log(1−e^{−2T_1}). Integrate the differential inequality. ∎

### 4.6 Proof of Theorem A
For p = 2 the claims follow from orthogonality. Let 2 < p ≤ 4, q = p/2, f ∈ T_d, ‖f‖_p = 1.
*Step 1: from 𝒬 to d.* Since f ∈ T_d, |P_tf| ≤ C_fe^{−dt} on the cube, so B(t,T) ≤ C_f^pe^{−pdt} for all t, T ≥ 0. With Theorem C, for t ≥ t_1: −pdt+p log C_f ≥ b(t,T(t)) ≥ b(t_1,T_1)−p(t−t_1)(1−e^{−2T_1})^{−1/L}𝒬(t_1). Divide by t and let t → ∞:
   d ≤ (1−e^{−2T_1})^{−1/L}𝒬(t_1).                                                                    (4.2)
*Step 2: a good starting point.* Let 0 < t ≤ 1 and κ_* = −t^{−1}log‖P_tf‖_p ≥ 0. For 0 < s < t the derivative of s ↦ b(s,t−s) is (∂_t−∂_T)b = −p𝒩(s,t−s). This function of s is continuous on [0,t], b(0,t) = log E(P_t(f²))^q ≤ log E|f|^p = 0, and b(t,0) = log E|P_tf|^p = −pκ_*t. So ∫_0^t𝒩(s,t−s)ds ≤ κ_*t,
and there is s_1 ∈ (0,t/2) with 𝒩(s_1,t−s_1) ≤ 2κ_*. Put t_1 = s_1, T_1 = t−s_1 ∈ [t/2,t].
*Step 3.* By Lemma 4 (vi) 𝒬(t_1) ≤ (1+4ℓ)𝒩(t_1,T_1) ≤ (4L+5)·2κ_*. Moreover 1−e^{−2T_1} ≥ 1−e^{−t} ≥ t/2. Take L = log(e/t) ≥ 1. Then (t/2)^{−1/L} ≤ 2e, and (4.2) gives d ≤ 2e·9L·2κ_* = 36e·log(e/t)·κ_*. This is (A1) for 0 < t ≤ 1.
For t ≥ 1 write P_tf = P_1^{[t]}P_{t−[t]}f, use (A1) at time 1 for the functions P_1^jP_{t−[t]}f ∈ T_d, that P_{t−[t]} is a contraction, and [t] ≥ t/2.
*(A2).* f = ∫_0^∞P_tΔf dt because f ∈ T_d, d ≥ 1. By (A1) for Δf ∈ T_d: ‖f‖_p ≤ ‖Δf‖_p(∫_0^1e^{−cdt/log(e/t)}dt+∫_1^∞e^{−cdt}dt). For t ≥ 1/d log(e/t) ≤ log(ed); so the bracket is ≤ 1/d+log(ed)/(cd)+1/(cd) ≤ C log(ed)/d. ∎

### 4.7 Proof of Theorem B
Let 2 < p ≤ 4, f ∈ T_d, ‖f‖_p = 1, Φ(x) = |x|^{p−2}x, h(x) = |x|^{p/2−1}x, k = EΦ(f)Δf.
*Two-point inequality.* For real α ≠ β the quotient (Φ(α)−Φ(β))(α−β)/(h(α)−h(β))² is positive and homogeneous of degree 0; on the circle α²+β² = 1 it is continuous off the diagonal and tends to 4(p−1)/p² at the diagonal. So it lies in [m_p,M_p] with 0 < m_p ≤ M_p < ∞.
Since EuΔv = Σ_iE D_iu·D_iv, the lower bound gives k ≥ m_pE h(f)Δh(f).                                              (4.3)
*Short times.* Let X, Y be e^{−s}-correlated uniform points of the cube, i.e. E[u(X)v(Y)] = E uP_sv. By the upper bound and (4.3)
 1−EΦ(f)P_sf = ½E(Φ(f(X))−Φ(f(Y)))(f(X)−f(Y)) ≤ M_pE h(f)(h(f)−P_sh(f)) ≤ M_ps·E h(f)Δh(f) ≤ (M_p/m_p)sk.
By Hölder's inequality EΦ(f)P_sf ≤ ‖P_sf‖_p. So ‖P_sf‖_p ≥ ½ for s := min{1, m_p/(2M_pk)}, and (A1) gives c d s/log(e/s) ≤ log 2.                    (4.4)
*Case s < 1.* Then 1/s = 2M_pk/m_p > 1 and (4.4) reads d ≤ C_pk·log(C_pk) with C_pk > e; hence k ≥ c_pd/log(ed).
*Case s = 1.* Then d ≤ C by (4.4), and it suffices that k ≥ c_p. Let m = E h(f), V = Var h(f). By (4.3) and the spectral gap of Δ, k ≥ m_pV. The inverse function h^{−1}(y) = sgn(y)|y|^{2/p} satisfies |h^{−1}(y)−h^{−1}(z)| ≤ 2|y−z|^{2/p}, and E f = 0 because d ≥ 1. So
 |m|^{2/p} = |E(f−h^{−1}(m))| ≤ 2E|h(f)−m|^{2/p} ≤ 2V^{1/p}, i.e. m² ≤ 2^pV, and 1 = E|f|^p = m²+V ≤ (2^p+1)V. This proves (B1).
*(B2).* (d/dt)E|P_tf|^p = −pEΦ(P_tf)ΔP_tf ≤ −p c_p(d/log(ed))E|P_tf|^p, because P_tf ∈ T_d. ∎

### 4.8 Two extensions [proved]
*Hilbert space values.* Let f take values in a real or complex Hilbert space H. Put Γ(u) = Σ|D_iu|², Γ_2(u) = Σ|D_iu|²+Σ_{i≠j}|D_iD_ju|², g = P_T(|u|²). Lemma 1 holds with Re<·,·> in place of the products, Lemma 2 with L²(W;H), Lemma 3 is about positive functions, and in Lemma 4 only (vi) uses u again:
D_i|u|² = Re<D_iu,u+σ_iu>, and the same estimates hold. In 4.7 the quotient is taken for vectors α, β in a plane; the same compactness argument works.
[N2, 30 Dec 2026] (audit, issue 2) For vectors the quotient has no limit at the diagonal; the limit depends on the direction. Simplest correct argument (blind reconstruction): by homogeneity |α| = 1, |β| = v ≤ 1, Re⟨α,β⟩ = cv; then Re⟨α−β,Φ(α)−Φ(β)⟩ = 1+v^p−c(v+v^{p−1}) and
|h(α)−h(β)|² = 1+v^p−2cv^{p/2} are affine in c ∈ [−1,1], so the bounds of the real case (c = ±1) hold for all c. For h^{−1} on H one has |h^{−1}(y)−h^{−1}(z)| ≤ 3|y−z|^{2/p}.
 So Theorems A, B, C hold for H-valued functions, with constants independent of H.
*Gauss space.* Let f be a finite sum of Hermite polynomials of degrees ≥ d on (ℝ^m,γ), N the Ornstein–Uhlenbeck number operator. Replace every variable by M^{−1/2}(sum of M independent signs) and every Hermite polynomial by the corresponding normalized elementary symmetric polynomial. Levels are preserved exactly, and all moments converge as M → ∞ (central limit theorem).
So Theorems A and B hold for (e^{−tN},N) and all such f, with the same constants.
[N3, 30 Dec 2026] (audit, issue 3) Theorem C also passes to Gauss space: on the line the quantity log B, as a function of the variable z = ∫exp(∫2c_T), is convex on every cube, and B converges pointwise for T > 0; a pointwise limit of convex functions is convex. Details in the paper, Section 7.


## 5. Bearing on the question; what stays open
The question asks for the rate c_pd for real tail functions, p > 2. Theorem A gives it up to the factor log(e/t) in the heat form and log(ed) in the weak form, for 2 < p ≤ 4. For times t ≥ t_0 > 0 the full rate c(t_0)d is contained in (A1) (this was known). Open: the last logarithm for every p > 2; for p > 4 even the improvement.
Smallest missing statement. In flat space (small T) the derivative of 𝒬 on a line of slope L = ℓ−1 is exactly (notes_A.md, 1.21; U = vector-valued solution, g = |U|², e = U/|U|, n = ∇e^T∇e, τ = tr n, Λ = ∇²log g, ϖ = −Δlog g−(q/2)|∇log g|², 𝗍 = weighted tension field of e)
 𝒬' = −(1/2q)Var_π(2qτ+(2aℓ+1)ϖ)−2E_π|𝗍|²−2aE_πΛ:n−(a/q)[(1−a)ℓ²−2ℓ+½]E_π|Λ|².
The only bad term is −2aE_πΛ:n: log-concavity of g along the wave directions. The conjecture for 2 < p < 4 would follow from a bound O(𝒬) for its time integral along one line of bounded slope. In product situations every direction loses only once and the integral is bounded; the missing step is the control of the
selection effect (E_π moves to regions that have not lost yet). Counterexample attempts with superpositions of beams fail because the gain at scale l is ≤ C(w_lκ_l)^{1/2} with Σw_l ≤ 1 and Σκ_l ≤ κ (notes_A.md, 1.26).

## 6. Literature and verdict
Read for this report: the sheet N213 with its references; the abstract, the introduction and the statements of Cortooms, Hexagon preprint 2612.03357v2 (17 December 2026; rate (p−1)d/(256p²(1+⌊log₂d⌋)²) for all p ≥ 2, also with values in a Hilbert space); Heilman–Ivanisvili, arXiv:2612.36345 (22 December 2026; failure for 1 < p < 2;
it quotes Cortooms' bound as the best for p > 2). Web search on 29 December 2026 for later improvements: none found.
- Theorems A, B: NEW AS FAR AS WE CAN TELL (improvement of (log d)² to log d for 2 < p ≤ 4, and of log d to log(e/t) in the heat form). [N5, 30 Dec 2026] (audit, issue 5) (B1) improves the form inequality Re E⟨|f|^{p−2}f,Δf⟩ ≥ λ‖f‖_p^p of Cortooms, Theorem 1, (1), which also covers Hilbert space values; credit for both belongs to him. For t ≥ 1 the bound (A1) was known (Meyer; Mendel–Naor).
- Theorem C: NEW AS FAR AS WE CAN TELL on the cube. Related: monotone parabolic frequency functions (Poon, Comm. Partial Differential Equations 21 (1996)); Γ_2-calculus (Bakry–Émery). The exact identity in Lemma 2 is elementary; we did not find it in this form.

## 7. Steps an auditor should attack hardest
1. Lemma 2: the constant in E_W(D_iD_ju)² = (1+c_T)²‖Π_iΠ_ju‖² and the bookkeeping (1+c_T)²−(1+c_T) = c_T(1+c_T).
2. Lemma 3: the expansion of F, the cancellation along edges, and the count of faces (every ordered pair i ≠ j and every x exactly once).
3. Lemma 4 (iii): the sign of E_πμ(ν−ν_a) and the passage to −q^{−1}Var_π(μ); Lemma 4 (v): 2a+2 = 2q.
4. Theorem C: the perfect square −(1/(2q))Var(2qθ+ℓμ); that ℓ = L+1 (not L) appears because the inner time t also acts on g.
5. Proof of Theorem A, Step 2: the derivative along (s,t−s) contains only 𝒩, and Step 1 is a limit t → ∞ for a fixed f (no uniformity in f is used).
6. That nothing depends on n: the only place where n enters is the constant C_f in Step 1, which disappears.

## 8. Proposed sheet text (LaTeX)
[N4, 30 Dec 2026] (audit, issue 4) Not used in this form. On the sheet the item is (ix), because (viii) is the Gauss space item; "increases by at most" must read "decreases by at most"; the constant in the bound with log(ed) is absolute. The text of the sheet: `problems/N213-…/problem.tex`, item (ix).
```latex
\item[(viii)] \emph{Exponents $2<p\le4$: one logarithm.} There is an absolute constant $c>0$ such that for $2\le p\le4$, all $n\ge d\ge1$ and all tail functions $f$ of level $d$
\[
\|e^{-t\Delta}f\|_p\le\exp\Big(-\frac{c\,d\,t}{\log(e/t)}\Big)\|f\|_p\quad(0<t\le1),\qquad
\|e^{-t\Delta}f\|_p\le e^{-cdt}\|f\|_p\quad(t\ge1),\qquad \|\Delta f\|_p\ge\frac{c\,d}{\log(ed)}\|f\|_p ,
\]
and for $2<p\le4$ also $\|e^{-t\Delta}f\|_p\le\exp(-c_pdt/\log(ed))\|f\|_p$ for all $t\ge0$. The constants do not change for functions with values in a Hilbert space, and the same holds in Gauss space.
This improves the factor $(\log d)^2$ of \cite{Cort26} to $\log d$ for $2<p\le4$; for $p>4$ nothing new is claimed.

\smallskip
\noindent\emph{Main ideas.} Let $q=\frac p2$, $u=e^{-t\Delta}f$, $g=e^{-T\Delta}(u^2)$, $B(t,T)=\E g^q$; so $B(t,0)=\E|e^{-t\Delta}f|^p$. With $\Gamma(u)=\sum_i(D_iu)^2$ and $\Gamma_2(u)=\sum_i(D_iu)^2+\sum_{i\ne j}(D_iD_ju)^2$ one has
$\partial_t(u^2)=-\Delta(u^2)-2\Gamma(u)$, $\partial_t\Gamma(u)=-\Delta\Gamma(u)-2\Gamma_2(u)$, and at every point
\[
\big(e^{-T\Delta}\Gamma(u)\big)^2\le e^{-T\Delta}(u^2)\Big(e^{-T\Delta}\Gamma_2(u)+\frac1{e^{2T}-1}\,e^{-T\Delta}\Gamma(u)\Big),
\]
which is the Cauchy--Schwarz inequality for an operator in $L^2$ of the product measure given by the kernel of $e^{-T\Delta}$. For positive $g$ and $a=q-1\in(0,1]$ a four-point inequality, which reduces to the weighted inequality of arithmetic and geometric means, controls
the powers $g^a$. These facts give, on a line $T=T_1+L(t-t_1)$, for $\mathcal Q=-\frac1p\frac{d}{dt}\log B(t,T(t))$ the differential inequality $\mathcal Q'\le\frac{2}{e^{2T}-1}\mathcal Q$, hence $\mathcal Q(t)\le(1-e^{-2T_1})^{-1/L}\mathcal Q(t_1)$. For $t\to\infty$ the left side is at
least $d$. Along $s\mapsto(s,t-s)$ the function $\log B$ increases by at most $-p\log\|e^{-t\Delta}f\|_p$ (for $\|f\|_p=1$), which gives a starting point with $T_1\ge\frac t2$ and $\mathcal Q(t_1)\le C(1+L)\cdot\frac1t|\log\|e^{-t\Delta}f\|_p|$. The choice $L=\log(e/t)$ gives the claim.
```
Proposed change in "What remains open": for 2 < p ≤ 4 the removal of one factor log d (in the heat form: of log(e/t)); for p > 4 of (log d)².
Bibliography entry, if the remark on frequency functions is kept: C.-C. Poon, Unique continuation for parabolic equations, Comm. Partial Differential Equations 21 (1996), no. 3–4, 521–539, DOI 10.1080/03605309608821195 (bibliographic data checked on the web).
