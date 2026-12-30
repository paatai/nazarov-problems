Curated by Paata Ivanisvili

# Blind reconstruction N213 (A)

Started 30 December 2026, 00:41 PT. Level 1: only the statements file (md5 fb683ae2093522afe539dcb5dbc025d8) and the general rules (briefs/CHECK_BRIEF.md) were read; no published result on heat smoothing is used.

| claim | verdict | level | where |
|---|---|---|---|
| Theorem A, (A1) and (A2) | **PROVED**, c = 1/28 | 1 | section 3 |
| Theorem B, (B1) and (B2) | **PROVED**, in a stronger form: the absolute constant 1/75 instead of c_p | 1 | section 4 |
| Theorem C | **PROVED** exactly as stated | 1 | section 2 |
| Extensions to Hilbert space values | **PROVED**, same constants | 1 | section 5 |

**Main idea.** Let F be B along the line T = T(t). A Cauchy–Schwarz inequality for F′ with the right function Y gives F″F−(F′)² ≥ F·(something explicit). The dangerous mixed terms cancel exactly; what remains is an expression 𝒦(u) ≥ 0 (Lemma 1, a four point inequality that needs q ≤ 2, that is p ≤ 4) and a term controlled by a Taylor expansion (Lemma 2). This is Theorem C. As t → ∞ the quotient 𝒬 is at least d on average, so C bounds 𝒬 from below at every point, with the loss (1−e^{−2T})^{1/L}. The loss is bounded if L = log(e/T); this is where the logarithm comes from. A follows by integration along dT/dt = log(e/T), and B follows from A by comparing Dirichlet forms.

**Order of the constants.** All constants are explicit. In C the numbers L, T_1, t_1 are given. In A: p, f, s are given, then T = s/2, then T_0 < s/4, and L(T) is a fixed function. In (A2) and B: s = log(ed)/d.

## 1. Calculus on the cube

P_t = e^{−tΔ}; x^j is x with the j-th sign changed; ∂_jf(x) = x_j(f(x)−f(x^j))/2. Then ∂_jw_S = w_{S∖{j}} if j ∈ S and 0 otherwise, so ∂_jf does not depend on x_j and ∂_j∂_jf = 0; Δf = ½Σ_j(f−f(x^j)). P_t is the product over j of ½(1+e^{−t})·Id+½(1−e^{−t})·(flip of x_j); so it is symmetric, positivity preserving, P_t(1) = 1, and P_tf > 0 everywhere if t > 0, f ≥ 0, f ≠ 0.
Let Γ_1(f) = Σ_j(∂_jf)², Γ_2(f) = Σ_{i≠j}(∂_i∂_jf)².
(1.1) 2fΔf = Δ(f²)+2Γ_1(f), because ½Σ_j[2f(f−f(x^j))−f²+f(x^j)²] = ½Σ_j(f−f(x^j))² = 2Γ_1(f).
(1.2) ∂_jΔ = (Δ+1)∂_j (check on w_S). With (1.1) for ∂_jf: 2Σ_j∂_jf·∂_jΔf = ΔΓ_1(f)+2Γ_1(f)+2Γ_2(f).
(1.3) If ψ is nondecreasing, then Eψ(u)Δu = ¼Σ_jE(ψ(u)−ψ(u(x^j)))(u−u(x^j)) ≥ 0.

## 2. Theorem C: PROVED

Let 0 < β = q−1 ≤ 1, f ≠ 0, h = P_tf (≠ 0, as P_t is injective), T > 0, and
 u = P_T(h²) > 0, g = P_TΓ_1(h) ≥ 0, k = P_TΓ_2(h) ≥ 0, B = E u^q.
By (1.1), (1.2): ∂_Tu = −Δu, ∂_Tg = −Δg, ∂_tu = −P_T(2hΔh) = −Δu−2g, ∂_tg = −Δg−2g−2k. Let D = ∂_t+L∂_T be the derivative along T(t), and α = 1+L. Then
(2.1) Du = −αΔu−2g, Dg = −αΔg−2g−2k, D²u = α²Δ²u+4αΔg+4g+4k.
Let F(t) = B(t,T(t)). Hence
(2.2) F′ = −qE u^β(αΔu+2g) ≤ 0 (by (1.3)), F″ = qβE u^{β−1}(αΔu+2g)²+qE u^β(α²Δ²u+4αΔg+4g+4k).

**2.1. The right function for the Cauchy–Schwarz inequality.** Put
 Y = ½α[βu^{q/2−1}Δu+u^{1−q/2}Δ(u^β)]+q u^{q/2−1}g.
Since E uΔ(u^β) = E u^βΔu and β+1 = q, E u^{q/2}Y = (q/2)E u^β(αΔu+2g) = −F′/2. So (F′)² ≤ 4F·E Y². Now subtract; u^{q−2} = u^{β−1}, E u^βΔ²u = EΔuΔ(u^β), E u^βΔg = E gΔ(u^β):
- terms with α²: qβ−β² = β, q−2β = 1−β, so they give α²𝒦(u) with
 (2.3) 𝒦(u) = βE u^{β−1}(Δu)²+(1−β)EΔuΔ(u^β)−E u^{1−β}(Δ(u^β))²;
- terms with α: 4qβE u^{β−1}gΔu+4qE gΔ(u^β) occurs in F″ and in 4E Y², so they cancel;
- the rest: 4qβE u^{β−1}g²+4qE u^β(g+k)−4q²E u^{β−1}g² = 4qE u^β(g+k−g²/u).
Therefore
(2.4) F″−(F′)²/F ≥ F″−4E Y² = α²𝒦(u)+4qE u^β(g+k−g²/u).

**2.2. Lemma 1.** *If u > 0 on the cube and 0 < β ≤ 1, then 𝒦(u) ≥ 0.*
*Proof.* Let a = u^{(β−1)/2}Δu, b = u^{(1−β)/2}Δ(u^β). Then 𝒦(u) = E(a−b)(βa+b). Write u_j = u(x^j). As Δu = ½Σ_j(u−u_j), Δ(u^β) = ½Σ_j(u^β−u_j^β), we get 𝒦(u) = ¼Σ_{j,k}E R_{jk} with
 R_{jk} = (u_j^β−u^{β−1}u_j)·((1+β)u−βu_k−u^{1−β}u_k^β).
*j = k.* With r = u_j/u, R_{jj} = u^{1+β}(r^β−r)(1+β−βr−r^β). Both factors are ≥ 0 for r ≤ 1 and ≤ 0 for r ≥ 1. So R_{jj} ≥ 0.
*j ≠ k.* Expand: R_{jk} = (1+β)(u u_j^β−u^βu_j)−βu_j^βu_k+u_ju_k^β+βu^{β−1}u_ju_k−u^{1−β}(u_ju_k)^β. The first term changes its sign if x is replaced by x^j; its mean is 0. So E(R_{jk}+R_{kj}) is the mean of
 (1−β)(u_ju_k^β+u_j^βu_k)+2βu^{β−1}u_ju_k−2u^{1−β}(u_ju_k)^β.
We sum this over the four points x, x^j, x^k, x^{jk}, at which u has the values a, b, c, d (new meaning of a, b). At a and d the two neighbours have the values b, c; at b and c they have the values a, d. Let λ = bc/(ad). Since bc·a^{β−1} = λa^βd, (bc)^βa^{1−β} = λ^βad^β, ad·b^{β−1} = λ^{−1}b^βc, (ad)^βb^{1−β} = λ^{−β}bc^β, and the same with a ↔ d, b ↔ c, the sum is
 2(ad^β+a^βd)(1−β+βλ−λ^β)+2(bc^β+b^βc)(1−β+βλ^{−1}−λ^{−β}) ≥ 0,
because λ^β ≤ 1−β+βλ for all λ > 0. ∎

**2.3. Lemma 2.** *Let σ = 1−e^{−2T}. Then g² ≤ u(k+g/σ) at every point.*
*Proof.* Fix x. The kernel of P_T gives P_TG(x) = E G(y), where the signs y_j are independent with the means m_j = e^{−T}x_j. The variables ξ_j = (y_j−m_j)/√σ are independent with mean 0 and variance 1, so the products ξ_S are orthonormal. ∂_j is the partial derivative of the multilinear polynomial that represents a function, and the value of this polynomial for G at e^{−T}x is P_TG(x). Taylor's formula for G(m+√σξ) gives
 P_T(G²)(x) = Σ_Sσ^{|S|}(P_T∂_SG(x))².
Let π_S = σ^{|S|}(P_T∂_Sh(x))² ≥ 0. With G = h, ∂_jh, ∂_i∂_jh we obtain u = Σπ_S, σg = Σ|S|π_S, σ²k = Σ|S|(|S|−1)π_S. By the Cauchy–Schwarz inequality (σg)² ≤ u·Σ|S|²π_S = u(σ²k+σg). ∎

**2.4. End of the proof.** By Lemma 2, g+k−g²/u ≥ g−g/σ = −g/(e^{2T}−1). So (2.4), Lemma 1, (2.2) and E u^βΔu ≥ 0 give
 F″−(F′)²/F ≥ −(4q/(e^{2T}−1))E u^βg ≥ χF′, χ = 2/(e^{2T}−1), T = T(t).
Hence (log F)″ ≥ χ(log F)′, that is, 𝒬 = −(1/(2q))(log F)′ ≥ 0 satisfies 𝒬′ ≤ χ(T(t))𝒬. Therefore 𝒬(t) ≤ 𝒬(t_1)exp∫_{t_1}^tχ(T(s))ds, and
 ∫_{t_1}^tχ(T(s))ds = (1/L)∫_{T_1}^{T(t)}2dτ/(e^{2τ}−1) = (1/L)[log(1−e^{−2τ})]_{T_1}^{T(t)} ≤ −(1/L)log(1−e^{−2T_1}). ∎

## 3. Theorem A: PROVED with c = 1/28

For p = 2, ‖P_tf‖_2 ≤ e^{−dt}‖f‖_2 on T_d. Let p ∈ (2,4], q = p/2 ∈ (1,2], f ∈ T_d, f ≠ 0, B(t,T) = E[(P_T((P_tf)²))^q].

**3.1. Lemma 3.** *For t ≥ 0, T > 0, L > 0: −(∂_t+L∂_T)log B(t,T) ≥ 2qd(1−e^{−2T})^{1/L}.*
*Proof.* Apply Theorem C with t_1 = t, T_1 = T. For r ≥ t, 𝒬(r) ≤ K𝒬(t), K = (1−e^{−2T})^{−1/L}, so
 log B(t,T)−log B(r,T+L(r−t)) = 2q∫_t^r𝒬 ≤ 2qK(r−t)𝒬(t).
Since |P_rf| ≤ Σ_{|S|≥d}e^{−r|S|}|a_S| ≤ e^{−dr}Σ|a_S|, the second logarithm is ≤ −2qdr+const with a constant independent of r. Divide by r → ∞: d ≤ K𝒬(t). As 2q𝒬(t) = −(∂_t+L∂_T)log B(t,T), this is the claim. ∎

**3.2. Choice of L.** Let L(T) = log(e/T) for 0 < T ≤ 1 and L(T) = 1 for T ≥ 1; L ≥ 1 is continuous and nonincreasing. By concavity 1−e^{−2T} ≥ (1−e^{−2})T ≥ (6/7)T for T ≤ 1, and 1−e^{−2T} ≥ 6/7 for T ≥ 1. So −log(1−e^{−2T}) ≤ L(T) in both cases, and Lemma 3 gives
(3.1) −(∂_t+L(T)∂_T)log B(t,T) ≥ 2qd/e for all t ≥ 0, T > 0.

**3.3. Proof of (A1).** Let 0 < T_0 < T and τ = ∫_{T_0}^Tdr/L(r). On the curve that starts at (0,T_0) and satisfies dT/dt = L(T), T is reached at the time t = τ. By (3.1) B(τ,T) ≤ e^{−2qdτ/e}B(0,T_0). By Jensen's inequality B(0,T_0) ≤ E P_{T_0}(|f|^{2q}) = ‖f‖_p^p, and P_T(h²) ≥ (P_Th)² gives B(τ,T) ≥ ‖P_{τ+T}f‖_p^p. So
(3.2) ‖P_{τ+T}f‖_p ≤ e^{−dτ/e}‖f‖_p.
Let s > 0, T = s/2, 0 < T_0 < s/4. As L ≥ 1, τ ≤ s/2, so τ+T ≤ s and ‖P_sf‖_p ≤ ‖P_{τ+T}f‖_p. As L is nonincreasing, τ ≥ ∫_{s/4}^{s/2}dr/L(r) ≥ s/(4L(s/4)). For s ≤ 1, L(s/4) = log(e/s)+log 4 ≤ 2.4·log(e/s); for s ≥ 1, L(s/4) ≤ log(4e) ≤ 2.4. Since 9.6e < 27, (3.2) gives
(3.3) ‖P_sf‖_p ≤ exp(−ds/(27log(e/s)))‖f‖_p for 0 < s ≤ 1, ‖P_sf‖_p ≤ exp(−ds/27)‖f‖_p for s ≥ 1. ∎

**3.4. Proof of (A2).** Let s = log(ed)/d. Then 0 < s ≤ 1, because 1+log d ≤ d, and log(e/s) ≤ log(ed), because 1/s ≤ d. So ds/log(e/s) ≥ 1 and ‖P_sf‖_p ≤ e^{−1/27}‖f‖_p. On the other hand f−P_sf = ∫_0^sP_rΔf dr, so ‖f−P_sf‖_p ≤ s‖Δf‖_p. Hence ‖Δf‖_p ≥ (1−e^{−1/27})s^{−1}‖f‖_p ≥ (1/28)(d/log(ed))‖f‖_p. For p = 2 this is trivial. ∎

## 4. Theorem B: PROVED, with the absolute constant 1/75 in place of c_p

Let p ∈ [2,4], φ(a) = |a|^{p−2}a, ψ(a) = |a|^{p/2−1}a.

**4.1. Lemma 4.** *For real a, b: ¾(ψ(a)−ψ(b))² ≤ (a−b)(φ(a)−φ(b)) ≤ 2(ψ(a)−ψ(b))².*
*Proof.* Left: by the Cauchy–Schwarz inequality (ψ(a)−ψ(b))² = ((p/2)∫_b^a|s|^{p/2−1}ds)² ≤ (p²/4)(a−b)∫_b^a|s|^{p−2}ds = (p²/(4(p−1)))(a−b)(φ(a)−φ(b)), and p²/(4(p−1)) ≤ 4/3, because (p−4)(3p−4) ≤ 0. Right: by homogeneity and symmetry a = 1, b = ±v, 0 ≤ v ≤ 1. For b = v: 1+v^p−v−v^{p−1} ≤ 1+v^p−2v^{p/2} = (1−v^{p/2})². For b = −v: (1−v)(1−v^{p−1}) ≥ 0 gives v+v^{p−1} ≤ 1+v^p, so 1+v^p+v+v^{p−1} ≤ 2(1+v^p) ≤ 2(1+v^{p/2})². ∎

**4.2. Proof of (B1).** Let f ∈ T_d, A = Eφ(f)Δf, s > 0, P_sG(x) = Σ_yK_s(x,y)G(y) with K_s ≥ 0 symmetric, Σ_yK_s(x,y) = 1. Then by Lemma 4 (right)
 Eφ(f)(f−P_sf) = ½E_xΣ_yK_s(x,y)(f(x)−f(y))(φ(f(x))−φ(f(y))) ≤ 2Eψ(f)(ψ(f)−P_sψ(f)) ≤ 2sEψ(f)Δψ(f),
as 1−e^{−s|S|} ≤ s|S|. By Lemma 4 (left)
 Eψ(f)Δψ(f) = ¼Σ_jE(ψ(f)−ψ(f(x^j)))² ≤ (4/3)·¼Σ_jE(f−f(x^j))(φ(f)−φ(f(x^j))) = (4/3)A.
By Hölder's inequality Eφ(f)P_sf ≤ ‖f‖_p^{p−1}‖P_sf‖_p. Together:
(4.1) ‖f‖_p^p−‖f‖_p^{p−1}‖P_sf‖_p ≤ (8/3)sA.
Let s = log(ed)/d. By 3.4, ‖P_sf‖_p ≤ e^{−1/27}‖f‖_p, so (8/3)sA ≥ (1/28)‖f‖_p^p, that is
 E|f|^{p−2}fΔf ≥ (3/224)(d/log(ed))E|f|^p ≥ (1/75)(d/log(ed))E|f|^p. ∎

**4.3. Proof of (B2).** f_t = P_tf ∈ T_d, so (d/dt)E|f_t|^p = −pEφ(f_t)Δf_t ≤ −(p/75)(d/log(ed))E|f_t|^p. Integrate and take the p-th root. ∎

## 5. Extensions: PROVED with the same constants

A complex Hilbert space is a real one with the scalar product Re⟨·,·⟩ and the same norm, and P_t, Δ, ∂_j have real coefficients. So let the values lie in a real Hilbert space; |·| is the norm, squares become |·|², Γ_1(h) = Σ_j|∂_jh|², Γ_2(h) = Σ_{i≠j}|∂_i∂_jh|².
- **C.** (2.1) is linear in (u,g,k) and holds for every coordinate of h in an orthonormal basis of the span of the a_S, so it holds for the sums. Lemma 1 concerns only the positive function u. In Lemma 2 take π_S = σ^{|S|}|P_T∂_Sh(x)|². The rest of section 2 does not change.
- **A.** |P_Th|² ≤ P_T(|h|²) by the triangle inequality and Jensen's inequality; otherwise section 3 does not change.
- **B.** Lemma 4 for vectors: let |a| = 1, |b| = v ≤ 1, ⟨a,b⟩ = cv. Then ⟨a−b,φ(a)−φ(b)⟩ = 1+v^p−c(v+v^{p−1}) and |ψ(a)−ψ(b)|² = 1+v^p−2cv^{p/2} are affine in c ∈ [−1,1], so it is enough to check c = ±1, which is the real case b = ±v. In 4.2 and 4.3 products become scalar products, and ⟨φ(f),P_sf⟩ ≤ |f|^{p−1}|P_sf|. ∎

## 6. Remarks and checks

1. *Where p ≤ 4 is used.* Only in Lemma 1 (β = q−1 ≤ 1) and in the constant of Lemma 4. For β = 1 (p = 4), 𝒦(u) = 0 for all u. For β > 1 Lemma 1 is false: if n = 1 and u is not constant, then R_{11} < 0 at both points, so 𝒦(u) < 0.
2. *Slightly more is proved in C:* 𝒬(t) ≤ [(1−e^{−2T(t)})/(1−e^{−2T_1})]^{1/L}𝒬(t_1) for t ≥ t_1.
3. *(A2) also follows from (B1)* by Hölder's inequality (with 1/75), an independent check of the logic.
4. *Not proved here, and not claimed in the statements:* the rate c_pd for any p > 2; anything for p > 4; that the logarithm is necessary.
5. *Numerical checks (not used in the proofs).* (2.1), E u^{q/2}Y = −F′/2 and (2.4) as identities: 4000 random examples, n ≤ 5, relative errors below 1e−10. The four point formula in Lemma 1: 10⁶ examples, relative error 2e−15. Lemmas 1, 2 and 4: no violation. The inequality 𝒬′ ≤ χ𝒬 was attacked by random search with local minimisation for n ≤ 4: the minimum is 0 up to rounding. The final statements with the constants above: 6000 random f, n ≤ 7, scalar and vector values, no violation. This last test is weak: all these f decay at least at the rate d.
6. *Sources.* No published result was used beyond the inequalities of Cauchy–Schwarz, Hölder, Jensen and weighted arithmetic–geometric means. The published rate d/(log d)² was not used.

Finished 30 December 2026, 01:00 PT.
