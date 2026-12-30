Curated by Paata Ivanisvili

# N096 (also N225), power of the variance: hints of level 2 (statements and definitions only, no proofs)

Order of use. *Theorem 1:* A0 bounds the number of terminals; A1, A2 are the set-up; A5, A6, A7 give A4; A3 and A4 bound EΣσ_pb_p from above; A8 bounds the main term of A4(2) from below; A9. *Theorem 3:* B1, B2, then the identity B3; B4 is its main term, B6 and B7 (with B5) bound the rest; B8. Theorem 1 is used in Part B only to fix Y₀. *Theorem 2 in the plane:* Part C. Part D: corrections that must be observed. Letters are local to each part.

## 0. Conventions and jets

Notation of level 1. d*(x,y) = min{d(x,y),d(x,−y)} on X, |x−y| in the plane. P(x,y) = E g(x)g(y). ℋ: the functions h(x) = h_n(x/n), h_n a spherical harmonic of degree n, with the scalar product for which P is the reproducing kernel; dim ℋ = 2n+1; P_x := P(x,·) is a unit vector, ⟨h,P_x⟩ = h(x); f is the standard Gaussian vector of ℋ. *Reduced 2-jet* of g at x: (g, ∇g, ½(∂₁₁−∂₂₂)g, ∂₁₂g)(x) ∈ ℝ⁵. D_r := B(o,r). 𝔼_x[Φ] := E[|det∇²f(x)|Φ | f(x) = 0, ∇f(x) = 0] for functionals Φ. C, c₅ > 0: constants that do not depend on n, R, x.

(J1) |∂_x^α∂_y^βP(x,y)| ≤ C_{αβ}(1+d*(x,y))^{−1/2}.
(J2) For d₀ > 0 and n ≥ n₀(d₀) the covariance matrix of the reduced 2-jets at ≤ 4 points with mutual distances d* ≥ d₀ is ≥ c(d₀)·Id.
(J3) Let h = d(p,p′) ≤ 1, n ≥ n₀. The density of (f(p),∇f(p),f(p′),∇f(p′)) is ≤ Ch^{−5}, that of (reduced 2-jet at p; f(p′),∇f(p′)) is ≤ Ch^{−8}.
(J4) For 0 < ε ≤ 1, n ≥ n₀ and a disc 𝔻 of radius 1 the mean number of pairs of critical points p ∈ 𝔻, p′ with 0 < d(p,p′) ≤ 1, |f(p)|, |f(p′)| ≤ ε is ≤ Cε².
(J5) If n ≥ 5 and ±x, ±x′, ±q are three different pairs (at any distances), then P_q; P_x, ∂₁P_x, ∂₂P_x; P_{x′}, ∂₁P_{x′}, ∂₂P_{x′} are linearly independent. In the plane the reduced 2-jets at finitely many different points are linearly independent.

## A. Theorem 1

**A0. The input that replaces Russo–Seymour–Welsh estimates (quoted).** An r-arc is a subset of {F = 0} homeomorphic to [0,1] with end points x, y, |x−y| = r, contained in the closed disc of radius r about x; x is its start. Let M_r be the largest number of r-arcs with start in the closed disc of radius r about 0 such that every common point of two of them is an end point of both. *There are c_Q ∈ (0,1] and C with E M_r² ≤ Cr^{2−2c_Q} for all r ≥ 1.* (Theorem 8 of the paper *On the boundedness of nodal domains of planar Gaussian fields* of this project; two paper audits, and its proof was checked again in the audit of this target. It uses isotropy and a spectral measure in an annulus, no positive association. You may quote it; say so.)

To be derived from it: let κ₀ = 1/32, c₀ = c_Q/400. For 1 ≤ R ≤ κ₀n let 𝒦_R be the largest number of pairwise disjoint arcs of {f = 0} in {R/2 ≤ d(o,·) ≤ R} that join the two circles. **Then E𝒦_R ≤ CR^{1−c₀}.** (Compare f and F only on discs of radius ≤ Cn^{1/400}; for a suitable coupling E‖f−F‖²_{C²(B(0,ρ))} ≤ Cρ⁵n^{−1/2}, 1 ≤ ρ ≤ n^{1/3}.) *A first moment is enough below; your 3.1 asked for a second one.*

**A1. Splitting.** Fix o ∈ X, R₀ ≤ R ≤ κ₀n. Parameters: **c = R^{−c₀/4}** (in Part A c is always this number), δ = c/R, M = log R, λ = R^{−0.3}, λ₁ = R^{−1/40}. Let u, v be independent copies of f, f = αu+δv, g = −δu+αv, α²+δ² = 1 (f, g are independent copies, too). ‖h‖_* := supremum over D_{2R+1} of the derivatives of h of order ≤ 4. D := derivative with respect to v ∈ ℋ. Let 𝒰 be the event (for u only): (U1) ‖u‖_* ≤ M; (U2) no point of D_{2R+1} has |u| ≤ 8Mδ, |∇u| ≤ λ², |∇²u| ≤ λ; (U3) two critical points of u in D_{2R+1} with |u| ≤ 8Mδ have distance ≥ 1. *P(𝒰^c) ≤ CR^{−κ₁}, κ₁ = min{0.07,c₀/3}.*

S := {p ∈ D_{R+1}: ∇u(p) = 0, |u(p)| ≤ 5Mδ}, A_p := |det∇²u(p)|^{1/2}. *For u ∈ 𝒰 and ‖v‖_* ≤ 2M:* every p ∈ S has exactly one critical point y_p of f in B(p,ζ₀A_p/M) (ζ₀ small, absolute); |y_p−p| ≤ CMδ/A_p; every critical point y ∈ D̄_R of f with |f(y)| ≤ 2Mδ is one of them. Put **s_p := f(y_p)/δ**, P_p := P_{y_p}. Then Ds_p = P_p, U_p := DP_p is symmetric, ‖U_p‖_{HS} ≤ Cδ/A_p, and given u the joint density of the s_p for at most four different p, on {‖v‖_* ≤ 2M}, is ≤ C.

**A2. Switches.** S* := {p ∈ S∩D_{R/4}: |u(p)| ≤ δ, A_p ≥ λ₁}. Let w = ω², ω ∈ C_c^∞((−1,1)) even, w ≤ ½, w₀ := ∫₀¹w > 0; θ(v) = θ₁(v)², θ₁ a smooth function of ‖v‖_*/M, θ = 1 for ‖v‖_* ≤ M/2, θ = 0 for ‖v‖_* ≥ M. Given (u,v), select each p ∈ S* independently with the probability π_p := θ(v)w(s_p/c); Λ := set of the selected points; σ_p := −sign s_p. For p ∈ Λ remove the rectangle {|ξ₁| < r_p, |ξ₂| < 2r_p}, r_p = ζ₀A_p/M, ξ the normal coordinates at p along the axes of ∇²u(p), ξ₁ for the positive eigenvalue; its midpoints are m_p^± = (±r_p,0). (For |s_p| ≤ 2, ‖v‖_* ≤ 2M: in it {f > 0} is connected if s_p > 0 and has two parts, one at each midpoint, if s_p ≤ 0.)

*Graph Γ (without the signs):* vertices are the components of {f > 0}∩(D̄_R minus the rectangles) that contain a midpoint; p ∈ Λ is an edge between those of m_p^+ and m_p^−; *terminals* are the vertices that meet ∂D_R, k their number. Edge p is open if σ_p = −1, closed if σ_p = +1. *Clusters:* components of the graph with the open edges only. b_p ∈ {0,1,2}: number of clusters that contain an end of p and a terminal.
*k ≤ 1+𝒦_R, and N := E[1_𝒰|Λ|] satisfies c₅c²R ≤ N ≤ Cc²R; so N ≍ R^{1−c₀/2} is much larger than E k.*

**A3. Entropy inequality.** Let a finite graph with l ≥ 1 edges and k marked vertices be given, Q any law of the signs σ_1,…,σ_l, 𝔇 its entropy relative to independent fair signs, b_i as above. Then
 |E_QΣ_iσ_ib_i| ≤ 5(2l[(k+1)log 2+𝔇])^{1/2},  𝔇 ≤ (log 2)Σ_iE_Q|E_Q[σ_i | σ_j, j ≠ i]|.
It is applied to the conditional law of (σ_p)_{p∈Λ} given (u,Γ).

**A4. The signs are almost fair (main proposition).** Let err := C₃cM², C₃ a large absolute constant. For all functions F_p = F_p(u,Γ,(σ_{p′})_{p′∈Λ∖{p}}), |F_p| ≤ 1, which do not depend on the own sign σ_p,
 (1) |E1_𝒰Σ_{p∈Λ}σ_pF_p| ≤ err·N,
 (2) E1_𝒰Σ_{p∈Λ}σ_pb_p ≥ w₀c·𝒟−err·N, 𝒟 := E_u1_𝒰Σ_{p∈S*}E_v[θ δ₀(s_p)1{A*_R(y_p)}].
Here A*_R(y_p): the two positive sectors at the zero saddle y_p lie in two different components of {f > 0}∩D̄_R that both meet ∂D_R; E_v[Φδ₀(s_p)] is the density at 0 of the measure B ↦ E_v[Φ1{s_p ∈ B}].
*Use:* (1) with F_p = sign E[σ_p | u,Γ,(σ_{p′})_{p′≠p}] and the second inequality of A3 give E[1_𝒰𝔇] ≤ err·N; then the first one gives |E1_𝒰Σσ_pb_p| ≤ C(N(R^{1−c₀}+err·N))^{1/2}.

**A5. Directions.** Scales τ = c, c/2, …, c2^{−J}, τ₀ := c2^{−J−1} ∈ [c/R,2c/R). β smooth, decreasing, β = 1 on [0,1], 0 on [2,∞); α_τ(s) := β(|s|/τ)−β(2|s|/τ). ψ = χ², χ smooth, even, 0 ≤ χ ≤ 1, χ = 1 on [−2,2], 0 off [−3,3];
 m^τ(s) := ψ(s/τ)((s/τ)²+R^{−6})^{−1/3}, so m^τ(0) = R², ∫m^τ ≤ Cτ, |(m^τ)′| ≤ (C/τ)(m^τ)^{5/2} where m^τ ≥ 1, ((m^τ)′)² ≤ (C/τ²)m^τ where m^τ < 1.
For u ∈ 𝒰, p ∈ S*, y ∈ S, with m_z = m^τ(s_z):
 h_p^τ := (I+Σ_{z∈S∖{p}}m_zP_z⊗P_z)^{−1}P_p, **V_p := P_p+Σ_τα_τ(s_p)(h_p^τ−P_p)**, G_y^τ := Σ_{z∈S∖{y}}m_z⟨P_z,P_y⟩², d_y := ⟨P_y,(I+Σ_{z∈S∖{y}}m_zP_z⊗P_z)^{−1}P_y⟩.
(F1) 0 ≤ 1−⟨P_p,h_p^τ⟩ ≤ G_p^τ and (1+G_y^τ)^{−1} ≤ d_y ≤ 1. (F2) If s_y = 0, y ≠ p, then |⟨P_y,h_p^τ⟩| ≤ 1/R. (F3) Σ_{p∈S*∖{y}, τ/2≤|s_p|≤2τ}⟨P_y,h_p^τ⟩² ≤ C min(d_y,G_y^τ)(1+m_yd_y)^{−2}.
(F4) For u ∈ 𝒰, with Q := Σ_{y≠z∈S}(1+d(y,z))^{−1}, 0 < t ≤ 3: E_v1{‖v‖_*<2M}Σ_{y∈S}(1+m_y)1{|s_y|≤t}G_y^τ ≤ C(tτ+τ²)Q; and E_u1_𝒰Q ≤ Cc²M²R, E_u1_𝒰|S|² ≤ C(cMR)², E|S*|² ≤ C(cR)².

**A6. The integration by parts.** Let W(s) := −∫_{−∞}^s sign(r)w(r)dr; so W(0) = w₀, supp W ⊂ [−1,1], W′(s_p/c) = σ_pw(s_p/c). δ(V) := ⟨v,V⟩−tr DV is the Gaussian divergence in ℋ. For p ∈ S*, J ⊂ S*∖{p} let Π_J := Π_{p′∈J}π_{p′}·Π_{p′∈S*∖(J∪{p})}(1−π_{p′}), and let F_p^J(v) be F_p (or b_p) for Λ = J∪{p}. On {‖v‖_* < 2M, |s_{p′}| < 2c for p′ ∈ Λ}, a set that contains the support of θW(s_p/c)Π_J, it is defined and locally constant off the hypersurfaces Z_y = {s_y = 0}, y ∈ S (normal P_y), and T = {f|_{∂D_R} has a zero z with tangential derivative 0} (normal P_z). For fixed u ∈ 𝒰 (E_v on the left contains the mean over Λ)
 E_vΣ_{p∈Λ}σ_pF_p⟨P_p,V_p⟩ = 𝖳₁−𝖳₂−𝖳₃,
 𝖳₁ = cE_vΣ_{p,J}θW(s_p/c)Π_JF_p^Jδ(V_p), 𝖳₂ = cE_vΣ_{p,J}W(s_p/c)F_p^J⟨D(θΠ_J),V_p⟩,
 𝖳₃ = cΣ_{p,J}∫_{∪Z_y∪T}θW(s_p/c)Π_J⟨ν,V_p⟩[F_p^J] (Gaussian surface measure, ν the normal, [·] the jump in the direction ν).
*Own jump (y = p):* there V_p = P_p; F_p does not jump; b_p jumps from 2 to 1 on A*_R(y_p) and does not jump otherwise. This is the main term w₀c𝒟 in (2). *Everything else is an error; in the mean over u ∈ 𝒰:* 1−⟨P_p,V_p⟩ costs CNc²M²; the other jumps cost CN(c²M+c); 𝖳₂ costs CNcM; 𝖳₁ costs CNcM.

**A7. The divergence.** On {|s_p| ≤ c, ‖v‖_* ≤ M} |δ(P_p)| ≤ 4 for p ∈ S*. Let Z_{p,τ} := θ̃α_τ(s_p)(h_p^τ−P_p), θ̃ a smooth cut-off, 1 for ‖v‖_* ≤ M, 0 for ‖v‖_* ≥ 2M. **For every scale τ: E_u1_𝒰E_vΣ_{p∈S*}δ(Z_{p,τ})² ≤ C(τcR+c²M²R).** Tools: E δ(Z)² = E[‖Z‖²+tr((DZ)²)], and |tr(T²)| ≤ ‖B^{−1/2}TB^{1/2}‖²_{HS} for every positive invertible B, used with B = (I+Σ_{z≠p}m_zP_z⊗P_z)^{−1}.

**A8. Palm step.** **𝒟 ≥ c₅δR²(π₄^{(n)}(2R)−CR^{−κ₃}), κ₃ = min{0.07,c₀/3}.** By Kac–Rice 𝒟 = δp₀∫𝔼_y[1_𝒰θ1{y = y_p for a p ∈ S*}1{A*_R(y)}]dy, where under 𝔼_y f is conditioned, g is independent of it, u = αf−δg, v = δf+αg, and p₀ is the density of (f,∇f)(y) at 0. (i) A_{2R}(y) ⊂ A*_R(y) almost surely for y ∈ D_{R/4}. (ii) With A_f(y) = |det∇²f(y)|^{1/2}, for the same y: 𝔼_y[𝒰 fails, or θ(v) ≠ 1, or A_f(y) < 2λ₁] ≤ CR^{−κ₃}. For (U3) close to y no estimate for three close critical points is needed: the 𝔼_y-mean of the number of critical points of u in B(y,3) with |u| ≤ 8Mδ, other than the one next to y, is ≤ C(Mδ)²/δ on the event that A_f(y) ≥ 2λ₁ and the derivatives of f, g of order ≤ 4 on B(y,5) are ≤ M/4 (Kac–Rice backwards, then (J4) for u).

**A9. Conclusion.** w₀c𝒟 ≤ C(N(R^{1−c₀}+err·N))^{1/2}+err·N, cδR² = c²R ≍ N, hence π₄^{(n)}(2R) ≤ C(log R)R^{−c₀/8} for R₀ ≤ R ≤ κ₀n. Plane: n → ∞ for fixed R.

## B. Theorem 3 (no estimate (E) is needed; the variance is bounded below by a covariance)

**B1. Types.** On the sphere x and −x are zero saddles at the same time. Let g₀ ∈ ℋ have exactly one pair ±x of critical zeros, non-degenerate, k ∈ ℋ, k(x) > 0; ε_x := ½[N(g₀+tk)−N(g₀−tk)], t > 0 small. *|ε_x| ≤ 1, ε_{−x} = (−1)ⁿε_x; for Y < πn/2: ε_x = 1 (−1) if the two positive (negative) sectors at x are joined in B(x,Y).* ε_x^{≤Y} := ε_x if two sectors at x are joined in B(x,Y), := 0 otherwise; so |ε_x−ε_x^{≤Y}| ≤ 1_{A_Y(x)}.

**B2. Test functional.** f = αu+δv, g = −δu+αv as in A1, with a new δ ∈ (0,1]. Let m ≥ 5 be odd, H_m the Hermite polynomials; h ≥ 0 smooth, even, h(0) = 1, supported in an interval about 0 without zeros of H_{m−1}. Y₀ ≥ 1 with π₄^{(n)}(Y₀) ≤ ½ for n ≥ Y₀/κ₀. For a critical point q of u let ε̂_q = 1 (−1) if q is a non-degenerate saddle and the two positive (negative) sectors at q of u−u(q) are joined in B(q,Y₀), and ε̂_q = 0 otherwise. q is *regular* if both eigenvalues of ∇²u(q) have modulus ≥ a₀ and all derivatives of u of order ≤ 4 on B(q,3) are ≤ 1/a₀; a₀ is fixed after Y₀ such that under 𝔼_x/𝔼_x[1] for all n ≥ n₀ x is not regular for f with probability ≤ ¼, and equality in the conditions has probability 0. Regular points have distance ≥ 4a₁(a₀) from all other critical points.
 **Z := Σ_q w_qH_m(v(q)), w_q := ε̂_qh(u(q)/δ)1{q regular}**, over the critical points q of u. *E Z = 0, E Z² ≤ C_mδn².*

**B3. Exact identity**, n ≥ n₀ (one integration by parts in the variable v(q), and Kac–Rice):
 **E[N(f)Z] = δp₀∫_X𝔼_x[ε_x𝒴(x)]dx, 𝒴(x) := Σ_qw_qP(x,q)H_{m−1}(v(q))**,
where under 𝔼_x f is conditioned, g is independent of f, u = αf−δg, v = δf+αg.

**B4. Local term.** Up to an event of 𝔼_x-mass ≤ Ce^{−c₅δ^{−1/4}}, the only regular points q with d*(q,x) < a₁ are ±q(x) (or there is none), q(x) the critical point of u next to x. *Their contribution to 𝔼_x[ε_x𝒴(x)] is 2c₁^{(n)}+o(1), δ → 0, uniformly in n ≥ n₀, with* c₁^{(n)} = E[(hH_{m−1})(g₁)]·𝔼_x[1{two sectors at x are joined in B(x,Y₀)}1{x regular for f}], g₁ standard normal, *and |c₁^{(n)}| ≥ c₅.*

**B5. Angular modes.** Polar coordinates (r,ω) about x, c_k(r) := (1/2π)∫₀^{2π}P((r,ω),(r,0))e^{−ikω}dω ≥ 0, Σ_kc_k(r) = 1, s(r) = n sin(r/n). The parts of a field of different orders |k| are independent; f(x), ∇f(x), ∇²f(x) depend on the orders ≤ 2 only. (a) *If n ≥ 8, |k| ≤ n/8, s(r) ≥ 2max{|k|,1}, then c_k(r) ≤ C/s(r).* (b) *If 0 < r ≤ n/6 and K ≥ 0 is an integer, then Σ_{|k|>K}c_k(r) ≤ e^{4r−2K}.*

**B6. Far points, second moment.** 𝒴_I(x) := part of the sum 𝒴(x) with d*(q,x) ∈ I. *For 1 ≤ ρ ≤ πn/2, 0 < δ ≤ 1, δlog n ≤ 1: 𝔼_x[𝒴_{[a₁,ρ]}(x)²] ≤ Cδρ* (C depends on m, Y₀, a₀, h).

**B7. Types that are decided in B(x,L).** *Let 1 ≤ L ≤ c₇n, D₁ ≥ C₇L (c₇ small, C₇ large), δlog n ≤ 1, and ε = ε_x^{≤L} or ε = ε_x^{≤2L}−ε_x^{≤L}. Then*
 |𝔼_x[ε𝒴_{[D₁,πn/2]}(x)]| ≤ C_mδL^{(m−1)/2}D₁^{(4−m)/2}+C_me^{−c₅L}(δn)^{1/2}.
(By B5: given u and the modes of v of order ≤ C₀L, the conditional mean of H_{m−1}(v(q)) is only of the order (L/D)^{(m−1)/2}, D = d*(q,x).) *This, not a displacement argument, replaces the independence that is missing in your 4.3.*

**B8. Assembly.** 0 < ε < 1, η = ε/4, m the smallest odd number ≥ max{5,4+3/η}, Π := max{Lπ₄^{(n)}(L): 1 ≤ L ≤ κ₀n} ∈ [c₅,n], **δ = n^{−ε}/Π**, Y = n^{ε/10}, L_i = 2^iY, i = 0,…,I, c₈n/2 < 2L_I ≤ c₈n, c₈ = min{c₇,κ₀},
 ε_x = ε_x^{≤Y}+Σ_{i≤I}(ε_x^{≤2L_i}−ε_x^{≤L_i})+ε_x^{>2L_I}, ε_x^{>L} := ε_x−ε_x^{≤L}.
For ε_x^{≤Y} cut at d* = Y³ (below: mean of the modulus ≤ CδY^{9/2}; above: B7). For the scale L cut at d* = L^{1+η}, if this is < πn/2 (below: Cauchy–Schwarz, modulus ≤ 1_{A_L(x)}, B6: ≤ C(π₄(L)δL^{1+η})^{1/2} ≤ Cn^{(η−ε)/2}; above: B7). Last term: Cauchy–Schwarz and B6 with ρ = πn/2. All errors tend to 0, so |E[N(f)Z]| ≥ c_εδn², and Var N(f_n) ≥ (E[N(f)Z])²/E Z² ≥ c_εδn².
*Theorem 2 on the sphere directly:* m = 5, Y = n^{1/5}, δ = n^{−1+κ}, 0 < κ < min{a/5,1/20}; the only non-local error is C(π₄(Y)δn)^{1/2}.

## C. Theorem 2 in the plane

Theorem 1 for F is the limit n → ∞. B2, B4–B7 hold for F with |x−y| for d*, without antipodal points, with R for n in the bounds; there c_k(r) = J_k(r)², (a) for r ≥ 2max{|k|,1}, (b) for all r > 0. Let F = αu+δv, m = 5, Y = R^{1/5}, δ = R^{−1+κ}, 0 < κ < min{a/5,1/20}, and restrict both sums to |q| < R/2: Z = Σ_{|q|<R/2}w_qH_5(v(q)), 𝒴(x) = Σ_{|q|<R/2}w_qP(x,q)H_4(v(q)). **In place of B3:**
 **E[N(R;F)Z] = δp₀∫_{D_R}𝔼_x[ε_x^R𝒴(x)]dx+𝒯, |𝒯| ≤ δp₁∫_{∂D_R}E[|∂_τ²F(z)||𝒴(z)| | F(z) = ∂_τF(z) = 0]dz**,
D_R = {|x| < R}, 𝔼_x and p₀ now for F, p₁ the density of (F(z),∂_τF(z)) at 0; ε_x^R ∈ {−1,0,1} is the change of N(R;·) when the value at the zero saddle x increases through 0; ε_x^R = ε_x^{≤Y} if two sectors at x are joined in B(x,Y) ⊂ D_R. *E Z² ≤ CδR².* Local term: c₁^F+o(1), c₁^F ≠ 0 (not 2c₁) for |x| < R/2−1, bounded for ||x|−R/2| ≤ 1, absent for |x| > R/2+1. All other points q together: o(1) for |x| < R−Y, ≤ C(δR)^{1/2} for R−Y ≤ |x| < R; |𝒯| ≤ CδR(δR)^{1/2}. So Var N(R;F) ≥ c₅δR².

## D. Corrections from the audit and the errata (to be observed)

1. *Marks (errata).* 1_{A_r(x)}, the indicator of A*_R(y) and ε_x are defined only for fields with a critical zero at the point. In the Kac–Rice formula extend such a mark to all fields: apply it to the projection of the field onto the orthogonal complement of P_x, ∂₁P_x, ∂₂P_x in ℋ (for F: to the field minus its regression on the value and the gradient at x).
2. *B3, close pairs.* Write v = yP_q+v^⊥. One needs that almost surely for no y two different pairs ±x, ±x′ are critical zeros of αu+δyP_q+δv^⊥ (six conditions, five parameters). The distances can be arbitrarily small, so (J2) is not enough; use (J5), n ≥ 5.
3. *C, simultaneous events.* With F_y := αu+δyP_q+δv^⊥, exclude in the same way, with (J5) for the plane: two zero saddles; a zero saddle and a tangency of {F_y = 0} with ∂D_R; two tangencies; a zero saddle on ∂D_R; a tangency with ∂_τ²F_y(z) = 0 or P(z,q) = 0 (for q ≠ 0 the function J₀(|z−q|) has only finitely many zeros z ∈ ∂D_R).
4. *A4, A6.* For fixed u the pair (Γ,(σ_{p′})_{p′≠p}) has finitely many values; put F_p = 0 for those of probability 0. The support of θW(s_p/c)Π_J is compact, because ‖·‖_* is a norm on ℋ (a spherical harmonic that vanishes on a disc is 0). On compact subsets of {‖v‖_* < 2M, |s_{p′}| < 2c for p′ ∈ Λ} the set ∪Z_y∪T has finite 2n-dimensional measure (T is the projection of a 2n-dimensional manifold in ∂D_R×ℋ). Both are needed for the divergence theorem with jumps.
5. *Mixed conditions (A8, B2–B7).* The critical points belong to u, the condition at x to f = αu+δv. If 𝐆 is the covariance matrix of the jets of u at all points in question, the matrix needed is α𝐆+(1−α)·(block diagonal part of 𝐆); so it is ≥ c₅·Id for all δ ∈ (0,1].
6. *A5.* τ₀ lies in [c/R,2c/R); it is not equal to c/R.
7. *B5(a)* is for n ≥ 8; for n < 8 only k = 0 occurs and c₀(r) ≤ 1 ≤ 8/s(r).
8. *B8, Π ≥ c₅.* J₂(r)cos 2ω has four arms to the distance 5 at 0 and lies in the Cameron–Martin space of F given F(0) = 0, ∇F(0) = 0; so π₄^F(1) > 0, and π₄^{(n)}(1) → π₄^F(1).
9. *Sizes.* The constructor has a = c₀/10 ≤ 1/4000 and κ < a/5 ≤ 1/20000; larger values are not claimed.
10. *Credit.* The splitting f = αu+δv and the low saddles: F. Nazarov, M. Sodin (arXiv:2006.07730). Four-arm saddles for component counts: D. Beliaev, M. McAuley, S. Muirhead (Electron. J. Probab. 25 (2020), no. 93; Probab. Math. Phys. 3 (2022), 105–144). The method of A2–A7 is taken from the unrefereed text that is excluded in level 1 (it has no rate); please do not open it.
