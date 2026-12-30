Curated by Paata Ivanisvili

# N213, claim W2: in Gauss space the rate is exactly 2d/p for every p ≥ 2

Found 30 December 2026 while the paper on result W was prepared; it is the proof of W (constructor W, blind reader 1), done directly in Gauss space. **Status: hostile audit VALID (optimality and Section 5: VALID WITH FIXES), blind reconstruction PROVED at level 1; see AUDIT.md.** Corrected version, 30 December 2026, 10:15 PT: the audited text (md5 0bbf7e29fba954ec60c5a0e8c3235b11) with the changes of Issues 1 to 8 of `audit_hostile_W2.md`. No statement of an upper bound was changed. The final proofs are in the paper `heat-smoothing-gauss-space`. Notation: γ standard Gaussian measure on ℝⁿ, N the number operator, H_α monic Hermite polynomials, NH_α = |α|H_α.

> **Theorem W2.1.** Let p ≥ 2, n, d ≥ 1, and let f be a finite sum of Hermite polynomials of degrees ≥ d on ℝⁿ (complex coefficients). Then ‖e^{−tN}f‖_{L^p(γ)} ≤ e^{−2dt/p}‖f‖_{L^p(γ)} for all t ≥ 0, and Re E|f|^{p−2}f̄Nf ≥ (2d/p)E|f|^p.
> The constant 2/p is best possible for all d together, already for n = 1 (d → ∞; Cortooms, preprint 2612.03357v2, proof of Theorem 5; short proof in Section 6). For a fixed d this is not claimed; for d = 1 the constant 2(p−1)/(p²−2p+2) > 2/p is known (Heilman–Mossel–Oleszkiewicz, Trans. AMS 369 (2017), Theorem 1.2).
> *Values in a Hilbert space:* the bounds hold with the same constants (average over Gaussian combinations of the coordinates; audit, 3.4). *Flat space:* W2.1 implies the theorem of W on the torus with its sharp constant 1/(p−1) (audit, 3.5).
> **Theorem W2.2.** Let 1 < r < 2, and for τ > 0 let w_τ be the density on ℂⁿ ∋ ζ = y+iη of N(0,A·Id)⊗N(0,B·Id), A = (e^{2τ}+1)/2, B = (e^{2τ}−1)/2. For a polynomial f ≠ 0 on ℝⁿ let N*_τ(f) = sup{|∫fK dγ| : K entire, N_τ(K) ≤ 1}, N_τ(K) = (∫|K|^r w_τ)^{1/r}. Then τ ↦ log N*_τ(f) is convex on (0,∞).

W has 1/(p−1) in place of 2/p, because it goes through the torus, where 1/(p−1) is sharp. Note 2/p > 1/(p−1) for p > 2.

## 1. Notation
p > 2, r = p/(p−1), E = e^{2τ} = A+B, A−B = 1, A′ = B′ = E. φ = φ_τ = −log w_τ = |y|²/2A+|η|²/2B+(n/2)log(4π²AB); φ′, φ″ are τ-derivatives. ∂_j, ∂̄_j as usual. ∂_j∂̄_kφ = cδ_jk, c = (1/A+1/B)/4. Put v_j = ∂̄_j(−φ′/2) = (E/4)(y_j/A²+iη_j/B²); then ∂̄_kv_j = κδ_jk, κ = (E/8)(1/A²−1/B²), and
 (1.1) c^{−1}Σ|v_j|² − nκ²/(2c²) = φ″/4  (checked by computer algebra).
 (1.2) w′ = ½E(Δ_y+Δ_η)w = 2EΣ∂_j∂̄_jw.
(1.3) Every entire K with N_τ(K) < ∞ satisfies |K(ζ)|^r ≤ C sup_{|ξ−ζ|<1}w_τ(ξ)^{−1}·N_τ(K)^r (sub-mean value property). As r > 1, Kw_τ and all K·(polynomial)·w_τ decay like a Gaussian, and ∫fK dγ converges, because rA > 1.

## 2. The two ends
**(2.1)** N*_τ(f) ≤ ‖f‖_p. *Proof.* Let x ~ γ and let W be independent of x with density N(0,B·Id)⊗N(0,B·Id) on ℂⁿ. Then x+W has the density w_τ (A = 1+B). |K|^r is subharmonic and the law of W is rotation invariant, so E|K(x+W)|^r ≥ E|K(x)|^r, i.e. ‖K‖_{L^r(γ)} ≤ N_τ(K). Use Hölder. ∎
**(2.2)** If f has only degrees ≥ d, then N*_τ(f) ≤ C_f e^{−dτ} for all τ > 0. *Proof.* ζ̄_jw = −(A∂_{y_j}−iB∂_{η_j})w. For entire K (as in (1.3)) and polynomials G integration by parts gives ∫Kζ̄_jḠw = ∫[(A+B)∂_jK·Ḡ+(A−B)K·conj(∂_jG)]w. As H_{α+e_j} = ζ_jH_α−∂_jH_α and A−B = 1: ∫K·conj(H_{α+e_j})w = E∫∂_jK·conj(H_α)w. So
 ∫K·conj(H_α(ζ))w_τ = E^{|α|}∫∂^αK w_τ = E^{|α|}∫∂^αK dγ = e^{2|α|τ}∫KH_α dγ (mean value property, then integration by parts on ℝⁿ). By Hölder |∫KH_αdγ| ≤ e^{−2|α|τ}N_τ(K)(∫|H_α|^pw_τ)^{1/p} ≤ C_αe^{−|α|τ}N_τ(K), because A, B ≤ e^{2τ} and e^{2τ} ≥ 1 (C_α depends on α, n, p). Sum over the terms of f. ∎
**(2.3)** N*_τ(f) ≥ ‖e^{−(p/2)τN}f‖_{L^p(γ)}. *Proof.* It is enough to show N_τ(e^{−(p/2)τN}G) ≤ ‖G‖_{L^r(γ)} for polynomials G. Let a = p/2, K = e^{−aτN}G, Q = |K|²+ε, J(τ) = ∫Q^{r/2}w_τ. ∂_τK = aΣ(∂_j²K−ζ_j∂_jK). With D_j = A∂_{y_j}+iB∂_{η_j}: D_jw = −ζ_jw, D_jF = ∂_jF and D_jF̄ = E·conj(∂_jF) for holomorphic F. So
 ∫Q^{r/2−1}K̄(∂_j²K−ζ_j∂_jK)w = −∫∂_jK·D_j(Q^{r/2−1}K̄)w, and the real part of the right side is ≤ −∫Q^{r/2−2}|∂_jK|²{E(r|K|²/2+ε)−(1−r/2)|K|²}w. By (1.2) and ∂_j∂̄_jQ^{r/2} = (r/2)Q^{r/2−2}(r|K|²/2+ε)|∂_jK|² we get
 J′ ≤ r∫Q^{r/2−2}|∂K|²{(1−a)E(r|K|²/2+ε)+a(1−r/2)|K|²}w = r∫Q^{r/2−2}|∂K|²{−((p−r)/4)(E−1)|K|²−(p/2−1)Eε}w ≤ 0, since pr = p+r.
 So J(τ) ≤ J(0+) = ∫(|G|²+ε)^{r/2}dγ; let ε → 0. ∎ (Credit: this is a special case of S. Janson, *On complex hypercontractivity*, J. Funct. Anal. 151 (1997), Theorem 2, for x_j → e^{−pτ/2}ζ_j; his condition is Bernoulli's inequality 1+(p/2)(e^{2τ}−1) ≤ e^{pτ}.)
**W2.2 ⇒ W2.1.** Let ‖f‖_p = 1, F = log N*_τ(f). F(τ)+dτ is convex and bounded above on (0,∞) by (2.2), so it is non-increasing; by (2.1) it is ≤ 0. With (2.3): ‖e^{−(p/2)τN}f‖_p ≤ e^{−dτ}. Put t = pτ/2. The second claim is the derivative at t = 0. ∎

## 3. Balls and second variation
Ω_R = {|ζ| < R}, 2 ≤ R < ∞, Ω_∞ = ℂⁿ, 𝒪 = holomorphic functions, N_{τ,R}(K) = (∫_{Ω_R}|K|^rw_τ)^{1/r}, ℓ_R(K) = ∫_{|x|≤R/2}fK dγ, ℓ = ℓ_∞, N*_{τ,R}(f) = max{|ℓ_R(K)| : K ∈ 𝒪(Ω_R), N_{τ,R}(K) ≤ 1}. As in (1.3), |K(x)|^r ≤ Ce^{(|x|+1)²/2A}N_{τ,R}(K)^r for real |x| ≤ R/2, with C independent of R and of τ in a compact interval; since rA > 1, |fK|e^{−|x|²/2} has an integrable majorant that does not depend on R (3.1). By Montel's theorem and Fatou's lemma the maximum exists. It is positive for f ≠ 0: take K(ζ) = conj(f(conj ζ)), then ℓ_R(K) = ∫_{|x|≤R/2}|f|²dγ. On Ω_R we have w_τ/w_τ′ = 1+O_R(|τ−τ′|), so log N*_{τ,R}(f) is Lipschitz in τ on compact intervals.

**Lemma 3.2.** Let K_0, H ∈ 𝒪(Ω_R), N_{τ_0,R}(K_0) = 1, ∫_{Ω_R}|H|²|K_0|^{r−2}w < ∞ (w = w_{τ_0}), Φ(z) = ∫_{Ω_R}|K_0+zH|^rw_{τ_0+Re z}. The mean of Φ over |z| = ρ is 1+ρ²{∫|(r/2)H−½φ′K_0|²|K_0|^{r−2}w − ¼∫|K_0|^rφ″w}+o(ρ²).
*Proof.* Put q = H/K_0. On Ω_R: w_{τ_0+s}/w = 1−sφ′+½s²(φ′²−φ″)+O(s³) uniformly. For z = ρe^{iθ}, s = ρcos θ and fixed q the θ-mean of |1+zq|^r w_{τ_0+s}/w is 1+ρ²[(r²/4)|q|²−(r/2)φ′Re q+¼(φ′²−φ″)]+o(ρ²). The mean minus 1 is ≤ Cρ²(1+|q|²), so dominated convergence applies. ∎

**Lemma 3.3 (key lemma).** For every compact I ⊂ (0,∞) there is C such that for τ_0 ∈ I, R ≥ 2, K_0 ∈ 𝒪(Ω_R) with N_{τ_0,R}(K_0) = 1 there is H ∈ 𝒪(Ω_R) with
  ∫_{Ω_R}|(r/2)H−½φ′K_0|²|K_0|^{r−2}w ≤ ¼∫_{Ω_R}|K_0|^rφ″w + Cm,  m := ∫_{R−1<|ζ|<R}|K_0|^rw.
*Proof.* Let R−½ < R′ < R, Ω′ = Ω_{R′}, 0 < ε < 1, ψ = φ+(1−r/2)log(|K_0|²+ε). ψ is smooth on the closure of Ω′ and (∂_j∂̄_kψ) ≥ c·Id, because r ≤ 2. ‖·‖, ⟨·,·⟩: L²(Ω′,e^{−ψ}). Let u be the component of −½φ′K_0 orthogonal to the holomorphic functions, α_j = ∂̄_ju = v_jK_0.
 *(a) Duality and the Bochner–Morrey–Kohn formula.* u is a limit of ∂̄*β with β ∈ Dom ∂̄*, ∂̄β = 0. So ‖u‖² ≤ sup{2Re⟨α,β⟩−‖∂̄β‖²−‖∂̄*β‖²}, the supremum over β ∈ C^∞(closure of Ω′)∩Dom ∂̄* (Hörmander's density lemma). For these β, ‖∂̄β‖²+‖∂̄*β‖² ≥ Σ_{j,k}‖∂̄_kβ_j‖²+c‖β‖² (the ball is pseudoconvex). Hence ‖u‖² ≤ Σ_j sup_b{2Re⟨α_j,b⟩−‖∂̄_jb‖²−c‖b‖²}, b ∈ C^∞(closure of Ω′).
 *(b) One test function is enough.* Let T_j = ∂̄_j, T_j^* = −∂_j+(∂_jψ), and let h = χK_0 with χ ∈ C_c^∞(Ω_{R−1/2}), 0 ≤ χ ≤ 1, χ = 1 on Ω_{R−1}, |∇χ| ≤ 3. Write b = α_j/c+b′. As T_jα_j = κK_0,
   2Re⟨α_j,b⟩−‖T_jb‖²−c‖b‖² = c^{−1}‖α_j‖² − (c‖b′‖²+‖c^{−1}κK_0+T_jb′‖²).
 From c^{−1}κ⟨K_0,h⟩ = ⟨c^{−1}κK_0+T_jb′,h⟩−⟨b′,T_j^*h⟩ and Cauchy–Schwarz: the last bracket is ≥ κ²⟨K_0,h⟩²/(c(c‖h‖²+‖T_j^*h‖²)).
 *(c)* The commutator [T_j,T_j^*] = ∂_j∂̄_jψ gives ‖T_j^*h‖² = c‖h‖²+‖(∂̄_jχ)K_0‖²+δ_j(ε), δ_j(ε) = (1−r/2)∫χ²ε|∂_jK_0|²|K_0|²(|K_0|²+ε)^{r/2−3}w. **The zeros of K_0 do not matter:** the integrand tends to 0 outside the zeros and is ≤ |∂_jK_0|²|K_0|^{r−2}w, which is integrable on supp χ (in distributions ∂_j∂̄_j(|K_0|²+ε)^{r/2} ≥ (r²/4)(|K_0|²+ε)^{r/2−1}|∂_jK_0|², Fatou). So δ_j(ε) → 0.
 *(d)* Let a = ∫χ|K_0|^rw ≥ 1−m. For ε → 0: ⟨K_0,h⟩ → a, limsup‖h‖² ≤ a, limsup‖(∂̄_jχ)K_0‖² ≤ 9m (in fact (9/4)m). As a²/(2ca+9m) ≥ a/2c−9m/4c², (a), (b), (1.1) give
   ‖u‖² ≤ c^{−1}Σ_j∫_{Ω_R}|v_j|²|K_0|^rw − nκ²/(2c²)+Cm+o(1) = ¼∫_{Ω_R}|K_0|^rφ″w+Cm+o(1)   (ε → 0).
 *(e)* Take ε → 0, then R′ → R (a diagonal sequence). The functions u are bounded in L²_loc(Ω_R); a weak limit u_0 has ∂̄u_0 = ∂̄(−½φ′K_0), and by lower semicontinuity ∫_{Ω_R}|u_0|²|K_0|^{r−2}w ≤ ¼∫|K_0|^rφ″w+Cm. Put (r/2)H = ½φ′K_0+u_0. ∎

## 4. Convexity (proof of W2.2)
Let I be compact, F_R = log N*_{τ,R}(f), F = log N*_τ(f). F_R is continuous on I. Let m_R(τ) be the mass m of an extremal function.
**(4.1)** F_R → F pointwise and sup_I m_R → 0 for R → ∞. *Proof.* Let τ_j → τ in I, R_j → ∞, K_j extremal for (τ_j,R_j). A subsequence converges locally uniformly to an entire K; N_τ(K) ≤ 1 (Fatou), and N_τ(K)^r ≤ 1−δ if the masses near the boundary are ≥ δ > 0. By (3.1) |ℓ(K)| = lim N*_{τ_j,R_j}(f). On the other hand liminf N*_{τ_j,R_j}(f) ≥ N*_τ(f): for entire K̃ with N_τ(K̃) ≤ 1 and s < 1 let K̃_s = K̃(s·); then N_{τ_j}(K̃_s) → N_τ(K̃_s) ≤ s^{−2n/r} and ℓ(K̃_s) → ℓ(K̃) for s → 1. So N*_τ ≤ |ℓ(K)| ≤ N_τ(K)N*_τ. Hence δ > 0 is impossible, and the limit is N*_τ(f) > 0. ∎
**(4.2)** For large R, τ_0 inside I, K_0 extremal, H from Lemma 3.3: F_R(τ_0+Re z) ≥ log|ℓ_R(K_0+zH)|−(1/r)log Φ(z), and the first term is harmonic for small z. So the mean of F_R(τ_0+ρcos θ) is ≥ F_R(τ_0)−(C/r)m_R(τ_0)ρ²−o(ρ²). Therefore F_R+B_Rτ² with B_R = (2C/r)sup_I m_R+1/R has strictly larger means than values, to order ρ², and is convex on I. R → ∞: F is convex. ∎

## 5. Remark: the flat case
The same text with X = (ℂ/2πℤ)ⁿ, w_σ = γ_σ(η), Ω_R = {|η| < R}, c = 1/(4σ), v_j = iη_j/(4σ²), κ = −1/(8σ²) is a proof of the theorems of W (again (1.1) holds); three things change. In (2.2) the decay is e^{−(r/2)dσ}, and this gives the rate (r/p)d = d/(p−1). The functional ℓ_R is the full integral over the torus. In (4.1) there are no dilations; one uses the Fejér means of K̃ in the variable y, as in W, Section 6.2. So Lemma 3.3(b) replaces Sections 5.3 and 5.4 of W (one test function and Cauchy–Schwarz instead of the spectral theorem and Jensen; error Cm instead of C√m).

## 6. 2/p cannot be improved (n = 1)
**Lemma 6.1.** Let 1 < q < 2, δ > 0. For polynomials P of degree ≤ D on ℝ: ∫_{x>(1+δ)√(2qD)}|P|^qdγ ≤ ε_D∫|P|^qdγ, ε_D → 0 for D → ∞. *Proof.* Let a = √(2qD), M = sup|P(x)|e^{−x²/2q}. Let 𝒰 be the real part of a primitive of (ζ−√(ζ²−a²))/q on ℂ∖[−a,a], 𝒰(0) = 0. Then 𝒰(x) = x²/2q on [−a,a], 𝒰 = D log|ζ|+O(1) at ∞. By the maximum principle log|P| ≤ log M+𝒰, so for x > a: |P(x)|e^{−x²/2q} ≤ M exp(−(1/q)∫_a^x√(t²−a²)dt) = M exp(−2D∫_1^{x/a}√(v²−1)dv). And M^q ≤ C_qD^{1/2}∫|P|^qdγ: let M = |P(x_0)|e^{−x_0²/2q}, |x_0| ≤ a. As |∂_η𝒰| ≤ CD^{1/2} near x_0, the function g(ζ) = P(ζ)exp(−(2x_0ζ−x_0²)/2q) satisfies |g| ≤ CM for |ζ−x_0| ≤ D^{−1/2} and |g(x_0)| = M. By Cauchy's formula |g| ≥ M/2, hence |P(x)|e^{−x²/2q} ≥ M/3, for |x−x_0| ≤ cD^{−1/2}. ∎
**Proof of optimality.** Suppose ‖e^{−tN}f‖_p ≤ e^{−λdt}‖f‖_p for all d, t and all f with degrees ≥ d (n = 1). Let q = p/(p−1). The bound extends to all f ∈ L^p(γ) without Hermite components of degree < d: approximate f by polynomials and subtract their projection to degrees < d, which is bounded on L^p(γ). So by duality dist_{L^q(γ)}(e^{−tN}g, 𝒫_{d−1}) ≤ e^{−λdt}‖g‖_q. Take g = e_a, e_a(x) = e^{ax−a²/2}: e^{−tN}e_a = e_b, b = e^{−t}a, ‖e_a‖_q = e^{(q−1)a²/2}, and |e_b|^qdγ is ‖e_b‖_q^q times the normal law with mean qb and variance 1. Let b² = (1+δ)⁴·2d/q, so qb = (1+δ)²√(2qd). By Lemma 6.1 dist(e_b,𝒫_{d−1}) ≥ ½‖e_b‖_q for large d. Hence ½e^{(q−1)b²/2} ≤ e^{−λdt+(q−1)e^{2t}b²/2}, i.e. λ ≤ (q−1)(b²/d)(e^{2t}−1)/(2t)+(log 2)/(dt). Let d → ∞, t → 0, δ → 0: λ ≤ 2(q−1)/q = 2/p. ∎

## 7. Numerical checks (one core, small; nothing in the proof depends on them)
Lemma 3.3 on the whole plane, n = 1, p = 2, 2.5, 3, 4, 8, τ = 0.1, 0.3, 0.8, 90 random polynomials K_0: the quotient of the two sides is ≤ 1.000000 in all cases. Theorem W2.1, n = 1, p = 3, 4, 6, d = 2 … 80 (descent over real f): smallest value of E|f|^{p−2}fNf/(dE|f|^p): 0.790 (p = 3, 2/p = 0.667), 0.662 (p = 4, 2/p = 0.5), 0.515 (p = 6, 2/p = 0.333).

## 8. Points to attack
(2.3) (sign and the choice of D_j); (3.1) (rA > 1); Lemma 3.3 (a) density, (b) Cauchy–Schwarz, (c) zeros of K_0; (4.1) the dilation argument; the constant in (1.1). NOT claimed: the cube, p < 2, values in a Hilbert space.
