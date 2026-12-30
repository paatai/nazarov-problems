Curated by Paata Ivanisvili

# N213, Line P (P2): blind reconstruction of S1–S11

Wednesday 30 December 2026 (Pacific time; started 14:08). STATE: complete.

Input: only EX/blind_inputs/n213_P2.md (md5 95d7cc050d20b08b3e87e273cb62c109). No other file on this problem was opened except my own report EX/n213_D1_blind_reconstruction.md.
*Hints.* The first version of the statements file (md5 above) contained two optional hints, for S1 and for S6. I had read both before they were removed. So S1 and S6 are at level 2 from the start; all other statements are at level 1.
Order of work: S3–S7 (cube, matrix-valued flat space), S8–S11 (p = 4), then S1, S2.

## 0. Verdicts
| statement | verdict | level | main idea |
|---|---|---|---|
| S1 | PROVED | 2 | entropy of the density of the hint is superharmonic up to a linear term; de Bruijn and Stam at z = σ |
| S2 | PROVED | 1 | f = abs(x)^{2m}·(Bessel function of dimension n+2m), m/n → 1/2−1/p; exact formula (7.2) |
| S3 | PROVED | 1 | slope at infinity ≤ −d, test functions at 0, pointwise inequality |
| S4 | PROVED | 1 | three lines theorem for a sum of log-subharmonic functions |
| S5 | PROVED | 1 | implicit function theorem; second and third order expansion |
| S6 | PROVED | 2 | cosh^α is not entire, so its Hermite coefficients do not decay exponentially |
| S7 | PROVED | 1 | commuting involutions; the trace identity holds for every y |
| S8 | PROVED | 1 | exact identity (4.3) and Schur's theorem |
| S9 | PROVED | 1 | exact identity (4.5) and Schur's theorem |
| S10 | PROVED | 1 | positivity of analytic kernels propagates (Lemma 5.1); diagonal values |
| S11 | PROVED | 1 | algebraic identity |

## 1. Attempts to refute (programs in code_n213_P2_blind_reconstruction)
- *S5:* 60-digit maximization on random chains with 3–4 states, central differences: M′(0), M″(0) and, for constant 𝓔, M‴(0) agree with the formulas to 10–12 digits.
- *S3:* the pointwise inequality of Step 4 for seven p from 2.001 to 30: no violation beyond rounding. *S4:* 60 random chains, f ≥ 0: no negative second difference of M_f.
- *S6:* f = normalized e_k (elementary symmetric polynomial), p = 3, n = 6, k = 4: M_f(σ) exceeds M_f(0)−kσ by 0.017 at σ = 2.1, against (C) below. So convexity fails already on {−1,1}⁶ (numerical; the value of M_f is a lower bound from explicit u, v).
- *S1 (n = 1):* a first search gave right−left = −5·10^{−3} at σ = 0.02. This was the quadrature (61 nodes for a layer of width σ): with 1001 to 32001 nodes the same functions give +4·10^{−4} or more. With a resolved quadrature no violation; 0 for Gaussians.
- *S2:* the quotient of Section 7 for p = 3, 4, 6 and n ≤ 600: identity (7.2) agrees with direct integration and tends to 1/(1+2pμ).
- *S7–S9:* norms and Laplacian; the decompositions (4.3), (4.5) as exact identities for random matrices and random a, β, γ without any sign (9 digits or more). *S11:* 4000 random kernels, no negative eigenvalue beyond rounding.

## 2. Cube and general semigroups
(2.0) *M_f(0) = log‖f‖_p with p = 2/(1−α), for α < 1.* Indeed E fu^αv ≤ ‖fu^α‖₂ and, by Hölder's inequality with the exponents 1/(1−α), 1/α, E f²(u²)^α ≤ (E|f|^p)^{1−α}(E u²)^α = ‖f‖_p². Equality holds for u ~ |f|^{p/2}, v ~ |f|^{p/2}sgn f.
### 2.1 S3
*Step 1 (large σ).* If u ≥ 0, ‖u‖₂ = 1 on {−1,1}^n, then E u ≥ E u²/max u ≥ 2^{−n/2}. So P_σu = E u·(1+h), h = Σ_{S≠∅}e^{−σ|S|}û(S)W_S/E u, and for σ ≥ σ_n the series (1+h)^α = Σ_j binom(α,j)h^j converges with Σ_{S≠∅}2^{n/2}e^{−σ|S|} ≤ ½. A product W_{S₁}…W_{S_j} is W_T with |T| ≤ Σ|S_i|, and e^{−σΣ|S_i|} ≤ e^{−σ|T|}e^{σ_nn}e^{−σ_nΣ|S_i|}. So the coefficient of W_T in (P_σu)^αP_σv is O_n(e^{−σ|T|}), uniformly in u, v, and since f̂(T) = 0 for |T| < d: M_f(σ) ≤ C_f−dσ for σ ≥ σ_n.
*Step 2 (convexity).* For 0 < σ < σ₁: (M_f(σ)−M_f(0))/σ ≤ (M_f(σ₁)−M_f(0))/σ₁. With σ₁ → ∞
 (C) M_f(σ) ≤ M_f(0)−dσ for all σ ≥ 0, if M_f is convex and f̂(S) = 0 for |S| < d.
*Step 3 (σ → 0).* We have |f| = |R|^{1−α}. The test functions u = |R|/‖R‖₂, v = R/‖R‖₂ give M_f(σ) ≥ log E f(P_σ|R|)^αP_σR−(1+α)log‖R‖₂, with equality at σ = 0 by (2.0). Only points with f ≠ 0 contribute, and there |R| > 0; so the right side is differentiable at 0 with derivative −(αE|R|N|R|+E RNR)/E R². By (C) it is ≤ −d. This is the first claim.
*Step 4.* As E gNh = ½Σπ(x)J(x,y)(g(x)−g(y))(h(x)−h(y)), the second claim follows from the first one and, for a, b ∈ ℝ, R_a := |a|^{p/2}sgn a, from
 (|a|^{p−2}a−|b|^{p−2}b)(a−b) ≥ (2/p)[(R_a−R_b)²+α(|R_a|−|R_b|)²].
*Same sign,* a > b ≥ 0: the right side is (4(p−1)/p²)(a^{p/2}−b^{p/2})², and a^{p/2}−b^{p/2} = (p/2)∫_b^a x^{p/2−1}dx, so by Cauchy–Schwarz (…)² ≤ (p²/4)(a−b)(a^{p−1}−b^{p−1})/(p−1). *Opposite signs,* a ≥ 0, b = −c ≤ 0: the left side is a^p+c^p+a^{p−1}c+c^{p−1}a, the right side is (4(p−1)/p²)(a^p+c^p)+(8/p²)(ac)^{p/2}. As 1−4(p−1)/p² = (p−2)²/p² ≥ 0, the arithmetic–geometric inequality bounds the difference below by (ac)^{p/2}(2(p−2)²+2p²−8)/p² ≥ 0. ∎

### 2.2 S4
For z = σ+iτ, σ ≥ 0, let P_z = e^{−zN}; ‖P_{iτ}u‖₂ = ‖u‖₂. Let u ≥ 0, v real, norms 1, and G(z) := E f|P_zu|^α|P_zv|. For each x ∈ X the functions P_zu(x), P_zv(x) are entire in z, so f(x)|P_zu(x)|^α|P_zv(x)| is 0 or has a subharmonic logarithm (f ≥ 0, α ≥ 0), and sums of such functions have this property too. So log G is subharmonic; it is bounded above on strips. P_σ is positivity preserving, so |P_zu| ≤ P_σ|P_{iτ}u|, and since f ≥ 0
 G(σ+iτ) ≤ E f(P_σ|P_{iτ}u|)^αP_σ|P_{iτ}v| ≤ e^{M_f(σ)}.
Let σ₀ < σ < σ₁, σ = (1−θ)σ₀+θσ₁. By the three lines theorem for subharmonic functions log E f(P_σu)^αP_σv ≤ log G(σ) ≤ (1−θ)M_f(σ₀)+θM_f(σ₁). Take the supremum over u, v. (M_f > −∞: take u = v = 1.) ∎ (α ≤ 1 is not used.)

### 2.3 S5
Let μ = r²π (a probability measure), A = Nr/r, B = sN(sr)/r, so 𝓔 = αA+B. Since |f| = r^{1−α}, E f(P_σu)^αP_σv = E_μ(P_σu/r)^α(sP_σv/r).
*α = 0.* Then f = sr and M_f(σ) = log‖P_σf‖₂ = ½log E fP_{2σ}f, so M_f′(0) = −E fNf, M_f″(0) = 2(E(Nf)²−(E fNf)²); if 𝓔 = Nf/f is constant, M_f is linear. These are the claims for α = 0. Let now 0 < α < 1.
*Smoothness.* Write u = r(1+g), v = sr(1+h). At σ = 0, E_μ(1+g)^α(1+h) ≤ (E_μ(1+g)^{2α})^{1/2}(E_μ(1+h)²)^{1/2} ≤ (E_μ(1+g)²)^{α/2}(E_μ(1+h)²)^{1/2} (Cauchy–Schwarz, Jensen), with equality only for constant 1+g, 1+h > 0. So M_f(0) = 0, (r,sr) is the only normalized maximizer, and by compactness maximizers for σ → 0 tend to it. Let
 Φ(σ;g,h) = log E_μ(P_σ(r(1+g))/r)^α(sP_σ(sr(1+h))/r) − (α/2)log E_μ(1+g)² − ½log E_μ(1+h)²,
smooth near 0 (r > 0) and invariant under scaling of 1+g and of 1+h; so restrict it to E_μg = E_μh = 0. From E rN²r = E(Nr)² = E_μA², E srN²(sr) = E_μB² and N symmetric one gets, with Var = Var_μ, up to terms of order 3,
 (2.1) Φ = −σE_μ𝓔 + ½σ²Var 𝓔 − σE_μ(αg+h)𝓔 − ½[α(2−α)E_μg²−2αE_μgh+E_μh²].
(For g = h = 0: E_μ[1−σ𝓔+½σ²(αN²r/r+α(α−1)A²+sN²(sr)/r+2αAB)] = 1−σE_μ𝓔+½σ²E_μ𝓔².) The form in brackets is positive definite, because α² < α(2−α). By the implicit function theorem there is for small σ exactly one critical point ζ(σ) near 0; it is smooth in σ and is the maximizer. So M_f(σ) = Φ(σ;ζ(σ)) is smooth on some [0,σ_f).
*M_f″(0).* The quadratic problem in (2.1) has the solution g = h = −σ(𝓔−E_μ𝓔)/(1−α), and its value is half of the linear term, ½σ²((1+α)/(1−α))Var 𝓔. So M_f(σ) = −σE_μ𝓔+σ²(½+½(1+α)/(1−α))Var 𝓔+O(σ³) = −σE_μ𝓔+σ²Var 𝓔/(1−α)+O(σ³). As E_μ𝓔 = E r²𝓔, these are the claims.
*M_f‴(0) for 𝓔 = λ constant.* The mixed term in (2.1) vanishes, so ζ(σ) = O(σ²), ∂_ζΦ(σ;0) = O(σ²) and M_f(σ) = Φ(σ;0)+O(σ⁴). Let a_k = N^kr/r, b_k = sN^k(sr)/r. Then
 α log(P_σr/r)+log(sP_σ(sr)/r) = −σλ+½σ²C₂−(σ³/6)C₃+O(σ⁴), C₂ = α(a₂−a₁²)+b₂−b₁², C₃ = α(a₃−3a₁a₂+2a₁³)+b₃−3b₁b₂+2b₁³.
The first term is constant, so M_f‴(0) = −E_μC₃. Now E_μa₃ = E Nr·N²r = E_μa₁a₂, so with rA = Nr
 E_μ(a₃−3a₁a₂+2a₁³) = −2(E (rA)N(rA)−E rA²Nr) = −Σπ(x)J(x,y)r(x)r(y)(A(x)−A(y))²,
because (r_xA_x−r_yA_y)²−(r_xA_x²−r_yA_y²)(r_x−r_y) = r_xr_y(A_x−A_y)². The same for sr gives −ΣπJ s_xs_yr_xr_y(B_x−B_y)², and B = λ−αA. Together M_f‴(0) = αΣπ(x)J(x,y)r(x)r(y)(1+αs(x)s(y))(A(x)−A(y))². ∎

### 2.4 S6 (level 2: I had read the hint)
Let g(x) = cosh(x)^α, γ the standard Gaussian measure, h_k = He_k/(k!)^{1/2}, ĝ(k) = ∫gh_kdγ. Fix σ with q := (p−1)^{1/2}e^{−σ} < 1. *Suppose M_f is convex for all n and f.*
*Test functions.* On {−1,1}^n let ω = (x₁+…+x_n)/√n, f_k = binom(n,k)^{−1/2}Σ_{|S|=k}W_S, v = ±1, u = cosh(a_nω)/‖cosh(a_nω)‖₂ with tanh(a_n/√n) = e^σtanh(1/√n) (n large). Since P_σ∏e^{θx_i} = (cosh θ/cosh θ′)^n∏e^{θ′x_i} for tanh θ′ = e^{−σ}tanh θ, P_σu is a multiple of cosh ω, and (P_σu)^α = κ_n g(ω) with κ_n → κ := (e^{(a²−1)/2}/(½(1+e^{2a²}))^{1/2})^α > 0, a = e^σ. κ does not depend on k.
*Consequence of convexity.* f_k ⊥ W_S for |S| < k, and ‖f_k‖_p ≤ (p−1)^{k/2} (hypercontractivity). By (C) and (2.0) κ_n|E f_kg(ω)| ≤ e^{M_{f_k}(σ)} ≤ ‖f_k‖_pe^{−kσ} ≤ q^k. For n → ∞, k fixed, f_k is a polynomial in ω whose coefficients tend to those of h_k (generating function ∏(1+ζx_i/√n) → e^{ζω−ζ²/2}), ω → γ in law, and E e^{θω} ≤ e^{θ²/2}. Hence |ĝ(k)| ≤ κ^{−1}q^k for all k.
*Contradiction.* From He_k(z)/k! = (2πi)^{−1}∮e^{ζz−ζ²/2}ζ^{−k−1}dζ on |ζ| = √k and Stirling's formula |h_k(z)| ≤ Ck^{1/4}e^{√k|z|}. So Σĝ(k)h_k(z) converges locally uniformly on ℂ to an entire function g̃, and g̃ = g on ℝ. In the strip |Im z| < π/2 we have Re cosh z = cosh x cos y > 0, so g̃ = cosh^α there (principal branch), and g̃(iy) = (cos y)^α. This tends to 0 for y ↑ π/2, so g̃(iπ/2) = 0 and |g̃(iy)| = O(π/2−y); but (cos y)^α is of order (π/2−y)^α with 0 < α < 1. ∎
So for every p > 2 convexity fails for some f_k, k even. (Explicit case: Section 1.)

## 3. S7
X(y)* = X(y), X(y)² = 1, tr X(y) = 0, −X″ = X. So X_j(y) = 1⊗…⊗X(y_j)⊗…⊗1 are commuting self-adjoint involutions with tr∏_{j∈S}X_j = 0 for S ≠ ∅: under tr their joint distribution is uniform on {−1,1}^n. F(y) = f(X₁(y),…,X_n(y)) is normal, so tr|F(y)|^p = E|f|^p for every y. −Δ∏_{j∈S}X(y_j) = |S|∏_{j∈S}X(y_j), so −ΔF belongs to Nf. The non-zero entries of ⊗X(y_j)^{1_{j∈S}} are e^{i⟨ξ,y⟩} with ξ ∈ {−1,0,1}^n, supp ξ = S, |ξ|² = |S|. So F̂(ξ) ≠ 0 implies f̂(supp ξ) ≠ 0 and |ξ|² ≥ d. ∎

## 4. The case p = 4: S8 and S9
### 4.1 Quartic forms
Let F = ΣF_ξe^{i⟨ξ,y⟩}, s_i = |ξ_i|². For real ψ(ξ₁,…,ξ₄), invariant under ξ ↦ −ξ, let Q_ψ(F) := Σψ(ξ₁,…,ξ₄)tr F_{ξ₁}F_{ξ₂}*F_{ξ₃}F_{ξ₄}*, summed over ξ₁−ξ₂+ξ₃−ξ₄ = 0, and ψ′(ξ₁,ξ₂,ξ₃,ξ₄) := ψ(ξ₂,ξ₃,ξ₄,ξ₁). Then ∫tr|F|⁴ = Q₁(F), ∫tr|F|²F*(−ΔF) = Q_{s₁}(F). The trace is cyclic and conjugation reverses the order, so Re Q_ψ does not change when ψ is averaged over (1234), (3412), (4321), (2143); hence Re∫tr|F|²F*(−ΔF) = Q_{S/4}(F). From (F*)_ζ = (F_{−ζ})*
 (4.1) Q_ψ(F*) = Q_{ψ′}(F).
Fix η. If K(p,q) is positive semidefinite on the pairs p = (ξ₁,ξ₂), q = (ξ₄,ξ₃) with ξ₁−ξ₂ = ξ₄−ξ₃ = η, then
 (4.2) Σ_{p,q}K(p,q)tr(F_{ξ₁}F_{ξ₂}*)(F_{ξ₄}F_{ξ₃}*)* ≥ 0,
because (tr A_pA_q*) is a Gram matrix (Schur product theorem). The symmetries of a, β make all kernels below symmetric.
### 4.2 S8
For p, q as above let m_p = (ξ₁+ξ₂)/2, m_q = (ξ₄+ξ₃)/2, u = |η|², u′ = |ξ₂−ξ₃|². Then ⟨m_p,η⟩ = δ_p, ⟨m_q,η⟩ = δ_q, |m_p|² = (s₁+s₂)/2−u/4; so δ_p² ≤ u((s₁+s₂)/2−u/4), and only pairs as in the hypothesis occur. As ξ₂−ξ₃ = m_p−m_q, u′ = S/2−u/2−2⟨m_p,m_q⟩. On the set of summation |ξ₃−ξ₄|² = u and β″ = β, so (β′u)′ = βu′, (βu′)′ = β′u, and by (4.1) Q_{β′u}−Q_{βu′} has the sum 0 over G ∈ {F,F*}. With a+a′ = S/2−2c
 (4.3) 2(Re∫tr|F|²F*(−ΔF)−c∫tr|F|⁴) = Q_{a+a′}(F) = Σ_GQ_a(G) = Σ_GQ_{a+β′u−βu′}(G),
 a+β′u−βu′ = [a+(β′+½β)u−½βS+2βδ_pδ_q/u] + 2β(⟨m_p,m_q⟩−δ_pδ_q/u) for u > 0; = [a−½βS]+2β⟨m_p,m_q⟩ for u = 0.
u > 0: the bracket is positive semidefinite by hypothesis; ⟨m_p,m_q⟩−δ_pδ_q/u is the Gram matrix of the components of m_p orthogonal to η, and its Schur product with β ⪰ 0 is positive semidefinite. u = 0: then ξ₁ = ξ₂, the pairs are (s,s); only finitely many s occur, and for small u all these pairs satisfy the condition, so β ⪰ 0 on them. By (4.2) the right side of (4.3) is ≥ 0. ∎ (The proof works for arbitrary frequencies ξ ∈ ℝ^n, with mean values in place of integrals.)
### 4.3 S9
Let Q_ψ(f) be the same form over quadruples of sets with A₁△A₂△A₃△A₄ = ∅, s_i = |A_i|; (4.1) and (4.2) hold (T := A₁△A₂ in place of η). Each j lies in 0, 2 or 4 of the sets; let n₄ be the number of j in all four. So |∪A_i| = S/2−n₄, and E tr|E_jf|⁴ is the part of the sum with j ∉ ∪A_i:
 (4.4) Σ_j(E tr|f|⁴−E tr|E_jf|⁴) = Q_{S/2−n₄}(f).
Let t = |T|, t′ = |A₂△A₃|. For p = (A₁,A₂) let I_p = A₁∩A₂ and ε_p ∈ {−1,1}^T, ε_p = 1 on A₁∖A₂, −1 on A₂∖A₁; likewise for q = (A₄,A₃). Then s₁+s₂ = t+2|I_p|, Σε_p = s₁−s₂ = 2δ_p, n₄ = |I_p∩I_q|, and
 t′ = |I_p△I_q|+#{ε_p ≠ ε_q} = (S/2−t−2n₄)+½(t−⟨ε_p,ε_q⟩).
As before Q_{β′t}−Q_{βt′} has the sum 0 over G ∈ {f,f*}, and Σ_GQ_{γn₄}(G) = Q_{(γ+γ′)n₄}(f) = 0. With a+a′ = S−2c
 (4.5) 2(Q_{S/2−n₄}(f)−cE tr|f|⁴) = Σ_GQ_{a−n₄}(G) = Σ_GQ_{a−n₄+γn₄+β′t−βt′}(G),
 a−n₄+γn₄+β′t−βt′ = [a+(β′+½β)t−½βS+2βδ_pδ_q/t] + (2β+γ−1)|I_p∩I_q| + ½β(⟨ε_p,ε_q⟩−4δ_pδ_q/t),
for t = 0 without the terms with 1/t and ε. For fixed T the three kernels are positive semidefinite: the first by hypothesis (|s₁−s₂| ≤ t ≤ s₁+s₂, s₁+s₂−t = 2|I_p|); |I_p∩I_q| is a Gram matrix that vanishes unless |I_p|, |I_q| ≥ 1, that is s₁+s₂ ≥ t+2, and there 2β+γ−1 ⪰ 0; ⟨ε_p,ε_q⟩−4δ_pδ_q/t is the Gram matrix of the components of ε_p orthogonal to (1,…,1), and β ⪰ 0. So (4.5) is ≥ 0, which with (4.4) is the first claim. Second claim: Re E tr|f|²f*Nf = Q_{S/4}(f) = ½Q_{S/2−n₄}(f)+½Q_{n₄}(f), and Q_{n₄}(f) ≥ 0 by (4.2). ∎

## 5. S10 and S11
**Lemma 5.1.** Let U ⊂ ℝ^m be open and connected, K a real-analytic function on U×U, and let K be a positive semidefinite kernel on some non-empty open V ⊂ U. Then K is positive semidefinite on U.
*Proof.* (i) Let x₀ ∈ U and let the Taylor series ΣK_{αβ}(x−x₀)^α(y−x₀)^β of K at (x₀,x₀) converge absolutely for |x−x₀|_∞, |y−x₀|_∞ < r(x₀); r can be bounded below locally uniformly in x₀. If K is positive semidefinite near x₀, then so is the matrix (K_{αβ}) (use difference quotients), that is K_{αβ} = ⟨e_α,e_β⟩ in a Hilbert space. For ϱ < r(x₀) the numbers |e_α|²ϱ^{2|α|} = K_{αα}ϱ^{2|α|} are bounded, so Ψ(x) := Σ(x−x₀)^αe_α is real-analytic in the cube |x−x₀|_∞ < r(x₀), and K(x,y) = ⟨Ψ(x),Ψ(y)⟩ there. In particular K is positive semidefinite on this cube.
(ii) Given finitely many points of U, take a path in U that starts in V and passes through them. By (i) there is a finite chain of such cubes B₀,…,B_k ⊂ U, with maps Ψ_i, whose union contains the path and in which the centre of B_{i+1} lies in B_i.
(iii) On W = B_i∩B_{i+1} we have ⟨Ψ_{i+1}(x),Ψ_{i+1}(y)⟩ = ⟨Ψ_i(x),Ψ_i(y)⟩. So Ψ_{i+1}(x) ↦ Ψ_i(x), x ∈ W, extends to a linear isometry of the closed span of Ψ_{i+1}(W). This is the closed span of Ψ_{i+1}(B_{i+1}), because a vector orthogonal to Ψ_{i+1}(W) defines an analytic function on B_{i+1} that vanishes on W. Composing Ψ_{i+1} with the isometry, we may assume that Ψ_{i+1} = Ψ_i on W, for i = 0, 1, … successively.
(iv) Then K(x,y) = ⟨Ψ_i(x),Ψ_j(y)⟩ for x ∈ B_i, y ∈ B_j, i ≤ j: this is clear for j = i, and if it holds for j−1, both sides are analytic in y ∈ B_j and agree on B_{j−1}∩B_j. So K is positive semidefinite on the given points. ∎
**S10.** a+a′ = S/2−2c, β″ = β and the symmetries hold on [1,∞)⁴, hence on (s₀,∞)⁴ by analyticity. Fix u > 0. D := {(s₁,s₂) ∈ (s₀,∞)²: δ² ≤ u((s₁+s₂)/2−u/4)} is convex (in the coordinates s₁+s₂, δ the condition describes the inside of a parabola). Its interior U is non-empty, connected and dense in D, and D∩[1,∞)² has interior points. Both kernels of S8 are real-analytic on U×U (also β′), so by the lemma they are positive semidefinite on U, and by continuity on D. For a−½βS on the pairs (s,s) use the lemma with (s₀,∞) and (1,∞). So the hypotheses hold for 𝒮 = (s₀,∞) and c.
*c ≤ s₀.* Let s > s₀. At (s,s,s,s) a = a′, so a = s−c; β(s,s,s,s) ≥ 0 (pair (s,s), u ≤ 4s). The condition for a−½βS at the pair (s,s) is 0 ≤ s−c−2sβ(s,s,s,s) ≤ s−c. So c ≤ s for all s > s₀. For s₀ = 0 this contradicts c > 0. ∎
**S11.** We have |ττ′| < 1, δδ′ = σσ′ττ′/4 and E(1−ττ′) = εττ′−ε(1−θ)(ττ′)²/(1−θττ′). Hence the kernel is
 (1/2u)[E(u−σ)(u−σ′)+σσ′(εττ′−E(1−ττ′))] = (1/2u)[E(u−σ)(u−σ′)+ε(1−θ)σσ′(ττ′)²/(1−θττ′)].
E = εΣ_{k≥0}θ^k(ττ′)^{k+1} and (ττ′)²/(1−θττ′) are sums of kernels g(p)g(q) with coefficients ≥ 0, and so are their products with (u−σ)(u−σ′) and σσ′. ∎ (Also for θ = 1.)

## 6. S1 (level 2: I had read the hint)
Let R̂(ξ) = (2π)^{−n/2}∫Re^{−iξ·x}dx, R_τ = e^{iτΔ}R. For z = σ+iτ, σ > 0, w = y+iη ∈ ℂ^n let G(z,w) = (2π)^{−n/2}∫R̂(ξ)e^{−z|ξ|²+iξ·w}dξ, that is (e^{zΔ}R)(w). G is holomorphic in (z,w), ∂_zG = Σ_jG_{jj} (G_j = ∂_{w_j}G). Put φ = |η|²/(2σ)+(n/2)log(2πσ). All integrals ∫ without bounds are over w ∈ ℂ^n.
(6.1) ∫|G|²e^{−φ} = 1 and ∫|η|²|G|²e^{−φ} = nσ+4σ²‖∇R‖₂² (Plancherel in y, Gaussian integral in η).
(6.2) e^{−|η|²/4σ}G(z,y+iη) = (2π)^{−n/2}∫R̂(ξ)e^{−σ|ξ+η/2σ|²}e^{iξ·y−iτ|ξ|²}dξ. So |G|² ≤ C₁e^{|η|²/2σ} for all z, with C₁ = (2π)^{−n}‖R̂‖₁², and for z in compact sets all derivatives of G, multiplied by e^{−|η|²/4σ}, are O((1+|w|)^{−k}) for every k. This justifies all integrations by parts below.
*Step 1: E(z) := ∫|G|²log|G|²e^{−φ} is subharmonic in σ > 0.* Let Ξ be a smooth function on ℂ, P holomorphic in (z,w), with enough decay. Then, with G_j* the complex conjugate of G_j,
 (6.3) ∂_{z̄}∫Ξ(G)Pe^{−φ} = −∫Ξ_{ḠḠ}(G)P(ΣG_j²)*e^{−φ}.
Indeed the left side is ∫(Ξ_ḠΣG_{jj}*−φ_{z̄}Ξ)Pe^{−φ}. Since G_{jj}* = ∂_{w̄_j}G_j* and Ξ_ḠG_j* = ∂_{w̄_j}Ξ(G), two integrations by parts in w̄_j give ∫Ξ_ḠG_{jj}*Pe^{−φ} = −∫Ξ_{ḠḠ}(G_j*)²Pe^{−φ}+∫Ξ(φ_{w̄_j}²−φ_{w̄_jw̄_j})Pe^{−φ}, and Σ_j(φ_{w̄_j}²−φ_{w̄_jw̄_j}) = −|η|²/4σ²+n/4σ = φ_{z̄}.
For ε > 0 let ϑ(t) = (t+ε)log(t+ε)−ε log ε, Θ(G) = ϑ(|G|²), E_ε = ∫Θ(G)e^{−φ}. The conjugate of (6.3) with P = 1 gives ∂_zE_ε = −∫Θ_{GG}(ΣG_j²)e^{−φ}; then (6.3) with Ξ = Θ_{GG}, P = ΣG_j² gives
 ∂_{z̄}∂_zE_ε = ∫Θ_{GGḠḠ}|ΣG_j²|²e^{−φ} ≥ 0, since Θ_{GGḠḠ} = ((d/dt)t(d/dt))²ϑ = 2ε²/(t+ε)³ at t = |G|².
(Decay: |Θ| ≤ C_ε|G|²(1+|η|²/σ), |Θ_G| ≤ C_ε|G|(1+|η|²/σ), |Θ_{GG}| ≤ 1, and the third and fourth derivatives of Θ are bounded; with (6.2) all integrands and boundary terms are harmless, and E_ε is C².)
As ∂ϑ/∂ε = log((t+ε)/ε) ≥ 0, E_ε decreases to E for ε ↓ 0, and E is finite by (6.2). So E is subharmonic.
*Step 2: limsup E(z) ≤ −S_{τ₀} for z → iτ₀.* With η = σ^{1/2}ζ, E(z) = ∬T log T dy dγ(ζ), T = |G(z,y+iσ^{1/2}ζ)|², γ standard Gaussian. Here T ≤ C₁e^{|ζ|²/2}, T → |R_{τ₀}(y)|² pointwise, ∬T = 1, ∬T|ζ|² = n+4σ‖∇R‖₂² → n. Apply Fatou's lemma to (log C₁+½|ζ|²)T−T log T ≥ 0.
*Step 3.* k(z) := −E(z)+2σ‖∇R‖₂² is superharmonic. By (6.1), (6.2) E(z) ≤ log C₁+n/2+2σ‖∇R‖₂², so k ≥ −C₂, C₂ := log C₁+n/2; liminf k ≥ S_τ at the boundary point iτ; S_τ is continuous in τ and ≥ −log C₁ (|R_τ|² ≤ C₁), so S_τ+C₂ > 0. Let b be continuous with compact support, 0 ≤ b ≤ S_τ+C₂. Then k+C₂ minus the Poisson integral of b is superharmonic with lower limits ≥ 0 at all boundary points and at ∞, hence ≥ 0. With b ↑ S_τ+C₂
 (6.4) ∫S_τσ/(π(σ²+τ²))dτ ≤ k(σ).
*Step 4: k(σ) ≤ S₀+n log(1+4σ‖∇R‖₂²/n).* Let ϱ = |G(σ,·)|²e^{−φ}, a probability density on ℝ^{2n}, and h the differential entropy. By (6.1) k(σ) = h(ϱ)−(n/2)log(2πeσ). *Marginal in η:* its second moment is nσ(1+4σ‖∇R‖₂²/n), so its entropy is ≤ (n/2)log(2πeσ)+(n/2)log(1+4σ‖∇R‖₂²/n). *Marginal in y:* from G(σ,y+iη) = (4πσ)^{−n/2}e^{|η|²/4σ}∫R(x)e^{−|y−x|²/4σ−iη·(y−x)/2σ}dx and Plancherel in η it is g_σ, where g_s := |R|²∗N(0,s·1). Let I(g) = ∫|∇g|²/g; I₀ := I(|R|²) = 4∫|∇|R||² ≤ 4‖∇R‖₂². By de Bruijn's identity (d/ds)h(g_s) = ½I(g_s), and by Stam's inequality 1/I(g_s) ≥ 1/I₀+s/n. Since h(g_s) → S₀ for s → 0 (uniform rapid decay of g_s), h(g_σ) ≤ S₀+½∫₀^σ(1/I₀+s/n)^{−1}ds = S₀+(n/2)log(1+σI₀/n). The entropy of ϱ is at most the sum of the entropies of the marginals. ∎
With (6.4) this is the first inequality of S1; the second one is log(1+x) ≤ x.
*Gaussians.* For R = ce^{−|x|²/4v}, |R_τ|² is Gaussian with variance (v²+τ²)/v per coordinate, so S_τ = S₀+n log|1+iτ/v|. log|1+z/v| is harmonic in σ > 0, with logarithmic growth; so the left side is S₀+n log(1+σ/v), and 4‖∇R‖₂²/n = 1/v: equality. ∎

## 7. S2
Let n ≥ 3, m ≥ 1, λ = n/2−1+m, j(s) = s^{−λ}J_λ(s) and f(x) := |x|^{2m}j(|x|), a real smooth function on ℝ^n.
*Spectrum.* j(|x|) = c∫_{|ξ|<1}(1−|ξ|²)^{m−1}e^{iξ·x}dξ. So f̂ is a multiple of (−Δ_ξ)^m[(1−|ξ|²)_+^{m−1}]. As (1−|ξ|²)^{m−1} is a polynomial of degree 2m−2, this vanishes for |ξ| < 1, and also for |ξ| > 1: f̂ is supported on the sphere |ξ| = 1.
*Size.* f and all its derivatives are O((1+|x|)^{m−(n−1)/2}). We assume (7.1) p((n−1)/2−m) > n.
*Exact formula.* j″+((n+2m−1)/s)j′+j = 0 gives −Δf = f−2m(n−2)|x|^{−2}f−2m|x|^{−2}x·∇f. Multiply by |f|^{p−2}f and integrate; as div(x|x|^{−2}) = (n−2)|x|^{−2},
 (7.2) Q(f) := ∫|f|^{p−2}f(−Δf)dx/∫|f|^pdx = 1−2m(n−2)(1−1/p)A, A := ∫|f|^p|x|^{−2}dx/∫|f|^pdx.
*Asymptotics.* Fix 0 < μ < ½−1/p, m = ⌊μn⌋, n → ∞; (7.1) holds for large n. We show
 (7.3) liminf n²A ≥ 1/r_*, r_* := (2μ+1/p)(1−1/p).
Then limsup Q(f) ≤ 1−2μ/(2μ+1/p) = 1/(1+2pμ), and this tends to 1/(p−1) for μ ↑ ½−1/p.
*Proof of (7.3).* Let s = e^t, ′ = d/dt from now on, ρ = J_λ′/J_λ. From J_λ″ = (λ²−s²)J_λ: J_λ and J_λ′ are positive for s ≤ λ; let s₁ = e^{t₁} > λ be the first zero of J_λ′. For t < t₁ ρ > 0, ρ′ = λ²−s²−ρ², and ρ = λ−s²/(2λ+2)+O(s⁴) for s → 0. Let κ = −ρ′; then κ′ = 2s²−2ρκ and κ = s²/(λ+1)+O(s⁴). At a first zero of κ we would have κ′ = 2s² > 0, which is impossible; so κ > 0. In the same way θ := s²−ρκ, θ′ = 2s²+κ²−2ρθ, θ = s²/(λ+1)+O(s⁴), stays positive. So 0 < κ < s²/ρ, that is
 (7.4) λ²−s² < ρ² < λ²−s²+s²/ρ for t < t₁, and ρ is decreasing.
We have |f|^ps^n = e^{W(t)} with W′ = p(ρ−ρ_*), ρ_* := n/2−1−m−n/p, and ∫|f|^ps^{n−1}ds = ∫e^Wdt. For large n 0 < ρ_* < λ. ρ decreases from λ to 0, so ρ(t_*) = ρ_* for one t_* < t₁; W increases before t_* and decreases on [t_*,t₁]. By (7.4) at t_*, with s_* = e^{t_*},
 λ²−ρ_*² < s_*² < (λ²−ρ_*²)/(1−1/ρ_*), λ²−ρ_*² = (2m+n/p)(n−2−n/p); so s_*²/n² → r_*.
r_* = (½+μ)²−(½−μ−1/p)² < lim(λ/n)²; so for small ε > 0 and large n t_*+2ε < t₁. If ρ(t_*+ε) ≥ ρ_*/2, then (7.4) and λ² < ρ_*²+s_*² give ρ(t_*+ε)² < ρ_*²−s_*²(e^{2ε}(1−2/ρ_*)−1) ≤ ρ_*²−c n². So in any case ρ ≤ ρ_*−c_εn and W′ ≤ −pc_εn on [t_*+ε,t₁), c_ε > 0. Hence
 ∫_{t_*}^{t_*+ε}e^Wdt ≥ εe^{W(t_*+ε)}, ∫_{t_*+2ε}^{t₁}e^Wdt ≤ e^{W(t_*+ε)}e^{−pc_εεn}/(pc_εn).
For s > λ the function J_λ²+(J_λ′)²/(s²−λ²) is decreasing, so |J_λ(s)| ≤ J_λ(s₁) for s ≥ s₁ and e^{W(t)} ≤ e^{W(t₁)}e^{−pρ_*(t−t₁)}; the integral over t ≥ t₁ is ≤ e^{W(t₁)}/(pρ_*) ≤ e^{W(t_*+ε)}e^{−pc_εεn}/(pρ_*). So the part s > s_*e^{2ε} is negligible, and A ≥ (1−o(1))s_*^{−2}e^{−4ε}. Let n → ∞, then ε → 0. ∎
*Schwartz functions.* Choose μ, then n, with Q(f) ≤ 1/(p−1)+δ/2. Let χ ∈ 𝒮 be real, χ(0) = 1, supp χ̂ ⊂ {|ξ| ≤ 1}, f_ε(x) := f((1+ε)x)χ(εx) ∈ 𝒮. supp f̂_ε ⊂ {|ξ| = 1+ε}+{|ξ| ≤ ε} ⊂ {|ξ| ≥ 1}. For ε → 0, f_ε and Δf_ε converge pointwise to f and Δf and are O((1+|x|)^{m−(n−1)/2}) uniformly; by (7.1) and dominated convergence Q(f_ε) → Q(f). So f_ε with small ε has all properties in S2. ∎
*Remark.* Hardy's inequality for |f|^{p/2} gives A ≤ p²Q/((p−1)(n−2)²), so Q(f) ≥ 1/(1+2pm/(n−2)): within this family (7.3) is sharp.

## 8. Remarks
1. S2 also explains S6: in flat space it violates the conclusion of S3 (with 2/p > 1/(p−1)). I did not write out the transfer to the cube; Section 2.4 does not need it.
2. S5 gives M_f″(0) ≥ 0, and M_f‴(0) ≥ 0 when 𝓔 is constant; so the non-convexity in S6 is not visible at σ = 0.
3. S8 and S9 are implications. I did not examine for which 𝒮 and c such a, β, γ exist.
4. Standard facts used without proof: three lines theorem for subharmonic functions; hypercontractivity on the cube (S6); Schur's product theorem (S8, S9); de Bruijn's identity, Stam's inequality, subadditivity of entropy (S1); Bessel functions as Fourier transforms of (1−|ξ|²)_+^{m−1}, Hardy's inequality only in a remark (S2).
