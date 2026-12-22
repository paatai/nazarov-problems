Curated by Paata Ivanisvili

# Blind reconstruction of `blind_statements_A4.md` (N114, global theorem): every origin-symmetric convex body in ℝ³ with constant perimeters of central sections is a ball

Statements file: md5 94a0a05d0d1672342c83fc1cb11e44db. Tuesday 22 December 2026, started 11:42 PT. Level 1 until 12:02 PT; then level 2: `blind_hints_A4.md` (md5 9fc4c6ab0b2eabd2b1d00bc1477f7183). First version 13:10 PT, final version 14:11 PT.
Opened: these two files, the rules, my own earlier files (reports A2 and A3 and my note). No other file of the target folder. The certificate and all programs are my own.

## 1. Verdicts

| Part | Verdict |
|---|---|
| Reduction (Sections 3, 4 and 8) | **VALID**, complete proof, also for bodies without smoothness |
| Planar upper bound (Proposition 2) | **VALID**, own certificates, interval arithmetic |
| Planar lower bound (Proposition 3) | **VALID**, own structure lemma and own branch and bound, interval arithmetic |
| Final inequalities (Proposition 4) | **VALID**, own multipliers (46 numbers), interval and ball arithmetic |
| **Theorem** (statement A4) | **VALID**. Complete computer-assisted proof |

No correction of the statement. The local theorem and the zonoid case are not used.

**Route.** Let w = ρ−1. The two equations per_K = 2π and Δ_u per_K = 0 are integrated against R^{−1}w (R: great-circle transform). For every θ ∈ S² this gives an expression that is affine in the curvature matrix Q ≥ 0 and in det Q. Its coefficients depend on ρ, on X = |∇log ρ|² and on one nonlocal function A_θ(φ), a singular integral of ρ along the great circle through θ in the direction φ. This integral depends only on one planar section, a symmetric convex curve of length 2π, so it can be bounded by planar extremal problems. With free integral identities as multipliers, the coefficients of Q and det Q become ≥ 0 and the rest becomes ≥ tX with t = 0.002. As the total integral is 0, X = 0 and K is a ball.

**From the hints:** the pairing with R^{−1}w, the idea to bound A_θ by planar problems, and the search for multipliers by linear programming. **Own:** the derivations; the additional exact derivatives ∂_τG(y,y_τ,y_u) that depend on the normal derivative y_u (in my first basis the linear program was infeasible without them); the slope-dependent upper bound; the closed formula (6.1) for polygons and the structure lemma for the lower bound; the limit argument for non-smooth K; all numbers and programs.

## 2. Level 1 (11:42–12:02 PT)

Without hints I found the pairing of η = R^{−1}ρ ≥ 0 with (1−Δ_u)per_K. It has local main terms and at second order a contradiction with the margin ¼D, D = ∫|∇log ρ|². Numerically ∫(η−η̄)(per_K−Δ_u per_K)du ≥ 0.80·D for all 45 convex bodies tried. With η ≥ 0 as the only information the local lower bound is negative for bodies near polytopes, so this gave no proof. The second equation and the pairing are the same as in the hints.

## 3. Notation and a priori bounds

K ⊂ ℝ³ is an origin-symmetric convex body, ρ its radial function on S², N = 1/ρ = ‖·‖_K. For u ∈ S²: C_u = S²∩u^⊥, per_K(u) is the perimeter of K∩u^⊥. By scaling we assume **per_K ≡ 2π** in Sections 3, 5, 6 and 8 (then c = 2π).
R₀ = (π²/4−1)^{1/2} = 1.21136…, r₀ = 0.5778.

**Lemma 1.** Let per_K ≡ 2π.
(a) ρ(x)²+ρ(x′)² ≤ π²/4 for x ⊥ x′, and ρ ≤ R₀.
(b) r₀B ⊂ K.
(c) Let ρ(θ) ≥ 1 and s = (π²/4−ρ(θ)²)^{1/2} ∈ [1,R₀]. Then ρ(e) ≥ r_*(s) for all e ⊥ θ, where r_*(s) ∈ (0,s] is the root r of (s²−r²)^{1/2}+s·arcsin(r/s) = π/2. We put r₂(ρ₀) = r₀ for ρ₀ < 1 and r₂(ρ₀) = max(r₀,r_*((π²/4−ρ₀²)^{1/2})) for 1 ≤ ρ₀ ≤ R₀.
(d) Let ρ be differentiable at θ and X = |∇log ρ(θ)|². Then X ≤ X_max(ρ(θ)) := min((ρ/r₀)²−1,(ρ/r₂(ρ))²).

*Proof.* (a) The section by span(x,x′) contains the rhombus with the vertices ±ρ(x)x, ±ρ(x′)x′ of perimeter 4(ρ(x)²+ρ(x′)²)^{1/2} ≤ 2π. The section K∩x^⊥ is not contained in the open unit disc, because its perimeter is 2π. So there is x′ ⊥ x with ρ(x′) ≥ 1, and ρ(x)² ≤ π²/4−1.
(b) Let r = min h_K = h_K(n) = ρ(n) and suppose r < 1. K lies in the slab |⟨x,n⟩| ≤ r. For a unit vector e ⊥ n let R_e be the maximum of |x| on M_e = K∩span(e,n). M_e lies in a disc of radius R_e cut by two lines at distance r, so 2π ≤ 4(R_e²−r²)^{1/2}+4R_e arcsin(r/R_e). The right side increases with R_e; so R_e ≥ R, where R > r gives equality. Write r = R sin α; then R = π/(2(α+cos α)) and r = (π/2) sin α/(α+cos α). Let e₁ ⊥ e₂ be orthogonal to n and p_i ∈ M_{e_i}, |p_i| = R (it exists by convexity). As |⟨p_i,n⟩| ≤ r we have β := ⟨p₁,p₂⟩ with |β| ≤ r², and the parallelogram ±p₁, ±p₂ gives π ≥ |p₁−p₂|+|p₁+p₂| ≥ √2·R(cos α+(1+sin²α)^{1/2}); here we used that the sum is concave and even in β. Hence g(α) := √2·α+(√2−1)cos α−(1+sin²α)^{1/2} ≥ 0. Since g′ ≥ √2−(√2−1)−½ > 0 and g(0.54) = 1.1190−1.1244 < 0, α > 0.54. r is increasing in α, because (sin α/(α+cos α))′ has the sign of α cos α+1−sin α > 0. So r > r(0.54) = 0.57780… > r₀.
(c) By (a) K∩θ^⊥ lies in the disc of radius s. Let r′ be the minimum of ρ on θ^⊥; there K∩θ^⊥ has a supporting line at distance r′. So 2π ≤ 4(s²−r′²)^{1/2}+4s·arcsin(r′/s), and the right side increases with r′.
(d) The outer normal of K at V = ρθ is n = (θ−v)(1+X)^{−1/2}, v = ∇log ρ, and h_K(n) = ρ(1+X)^{−1/2} ≥ r₀. Let e = v/|v|. The point −ρ(e)e ∈ K satisfies ⟨−ρ(e)e,n⟩ = ρ(e)√X(1+X)^{−1/2} ≤ h_K(n), so √X ≤ ρ/ρ(e) ≤ ρ/r₂(ρ). ∎

## 4. The reduction for smooth bodies

In this section K is a smooth origin-symmetric convex body (N ∈ C^∞); per_K need not be constant.

**Notation.** y = log ρ, v = ∇y, X = |v|², Q = g+v⊗v−∇²y. As N = e^{−y}, ∇²N+Ng = NQ, so **Q ≥ 0** by convexity. For θ ∈ S² let e = v/|v| and e′ ⊥ e a unit vector in θ^⊥ (e is arbitrary if v = 0). For φ ∈ ℝ let τ = cos φ e+sin φ e′ and u = −sin φ e+cos φ e′. The great circle C_u passes through θ in the direction τ. Put q = ⟨v,τ⟩ = √X cos φ, p = ⟨v,u⟩ = −√X sin φ, z = 1+q². Then
(4.1) y_ττ = 1+q²−Q_ττ, y_uu = 1+p²−Q_uu, y_τu = qp−Q_τu (entries of ∇²y),
and along C_u: ∂_τy = q, ∂_τq = y_ττ, ∂_τp = y_τu. An even function on S_θ = S²∩θ^⊥ is written as a π-periodic function h(φ) of the direction φ of C_u at θ; h̄ is its mean. w is an even function in C^∞(S²). R is the great-circle transform, Rw(u) = ∮_{C_u}w dℓ; it is bijective on the even functions in C^∞(S²).

**Lemma 2 (pairing).** For θ ∈ S² let (r,φ) be geodesic polar coordinates at θ, (−r,φ) = (r,φ+π), and
A_θ(φ) = ∫_{−π/2}^{π/2}(w(r,φ)−w(θ))dr/|sin r|. Let 𝒥 be the operator e^{2ijφ} ↦ (|j|/2π)e^{2ijφ}. Then for smooth π-periodic h
(4.2) ∫_{S_θ}(R^{−1}w)(u)h du = ⟨h⟩_θ := h̄·w(θ)+∫_0^{2π}(𝒥h)(φ)A_θ(φ)dφ.
As ∫𝒥h = 0, a constant can be added to A_θ. In particular A_θ is the same for w = ρ−1 and for ρ.

*Proof.* Let g = R^{−1}w. For h = 1: ∫_{S_θ}g = Rg(θ) = w(θ). Let j ≠ 0 and 0 < s < π/2. As R is symmetric,
∫∫_{s<r<π−s}w e^{2ijφ}dr dφ/sin r = ∫_{S²}w·1_{s<r<π−s}e^{2ijφ}sin^{−2}r dσ = ∫_{S²}g K_s du, K_s(u) = ∮_{C_u}1_{s<r<π−s}e^{2ijφ}sin^{−2}r dℓ.
Let u have the polar angle α ∈ (0,π/2) and the azimuth β. On C_u, cot r = −tan α cos(φ−β) and dℓ = sin²r dφ/cos α. So K_s(u) = e^{2ijβ}κ(T)/cos α with T = cot s·cot α and κ(T) = ∫_{|cos φ|<T}cos 2jφ dφ; κ(T) = 0 for T ≥ 1 and κ(T) = O(T). For s → 0 the measure K_s du concentrates on S_θ. With dα ≈ tan s dT and cos α ≈ T tan s we get
lim∫gK_s du = c_j∫_{S_θ}g e^{2ijβ}dβ, c_j = 2∫_0^1κ(T)dT/T = −2∫_0^{2π}cos 2jφ·log|cos φ|dφ = 2π(−1)^j/|j|.
The left side tends to ∫_0^{2π}e^{2ijφ}A_θ(φ)dφ (subtract w(θ), and use w(π−r,φ) = w(−r,φ)). Finally the direction of C_u at θ is φ_u = β±π/2, so e^{2ijφ_u} = (−1)^je^{2ijβ}. This is (4.2) for h = e^{2ijφ}. ∎

**Lemma 3.** Let j(y,q) be smooth and J(u) = ∮_{C_u}j(y,y_τ)dℓ. Then
Δ_uJ = ∮_{C_u}{j_qq(p²+y_τu²−y_ττy_uu)+j_yyp²+2j_yqp·y_τu+(j_y−q j_yq)y_uu}dℓ.

*Proof.* On the group of frames (x,τ,u) consider f = j(y(x),⟨∇y(x),τ⟩). Let E₁, E₂, E₃ generate the rotations in the planes (τ,u), (x,u), (x,τ). J is the integral of f over the orbits of E₃. The operator E₁²+E₂²+E₃² is bi-invariant, so it commutes with this averaging, and E₃² integrates to 0. Hence Δ_uJ = ∮(E₁²+E₂²)f. We have E₁y = 0, E₁q = p, E₁p = −q, E₂y = p, E₂q = y_τu, E₂p = y_uu and, by the Ricci identity on the unit sphere, E₂y_τu = ∂_τ(y_uu)+q. So
(E₁²+E₂²)f = j_qqp²−qj_q+j_yyp²+2j_yqp·y_τu+j_qqy_τu²+j_yy_uu+j_q(∂_τy_uu+q).
Integrate j_q∂_τ(y_uu) by parts along C_u: ∂_τ(j_q) = q j_yq+j_qqy_ττ. ∎

For the perimeter j = e^yz^{1/2}. We insert (4.1) and add the exact derivative ∂_τ of ρ[q z^{−1/2}−p²q(z^{−3/2}+z^{−1/2})]; a direct computation gives
(4.3) Δ_u per_K = ∮_{C_u}ρ{z^{1/2}−z^{−3/2}det Q+3p²z^{−5/2}Q_ττ}dℓ.

**Free identities.** For every w as above:

(I1) ∫_{S²}(⟨ρz^{1/2}⟩_θ−w(θ))dσ = ∫(per_K−2π)R^{−1}w du.
(I2) −∫_{S²}⟨ρ{z^{1/2}−z^{−3/2}det Q+3p²z^{−5/2}Q_ττ}⟩_θdσ = −∫Δ_u per_K·R^{−1}w du.
(I3) ∫_{S²}⟨qG_y+(z−Q_ττ)G_q+(qp−Q_τu)G_p⟩_θdσ = 0 for smooth G(y,q,p) that is odd in q and even in p.
(I4) ∫_{S²}{fX[∇²w(e′,e′)+w]−⟨k_f⟩_θ}dσ = 0 for smooth f = f(y), where (derivatives with respect to y)
 k_f = 2f{−z+zQ_uu+(1+p²)Q_ττ−2qpQ_τu−det Q+q²}+f″q²p²+4f′qp(qp−Q_τu)−f′q²(1+p²−Q_uu).
(I5) ∫_{S²}{Φ_yX+2Φ_XX(1+X−Q_ee)+Φ(2+X−tr Q)}dσ = 0 for smooth Φ(y,X).
(I6) ∫_{S²}{(2Ψ+2XΨ_X)D₂−ΨX+Ψ_yX(1−Q_e′e′)}dσ = 0 for smooth Ψ(y,X), with D₂ = det∇²y = 1+X−Q_ee−(1+X)Q_e′e′+det Q.

*Proof.* If J(u) = ∮_{C_u}h dℓ with a function h of (x,τ), then Fubini on {(θ,u): θ ⊥ u} and Lemma 2 give ∫J·R^{−1}w du = ∫_{S²}⟨h⟩_θdσ. This, ∫R^{−1}w du = (1/2π)∫w dσ and (4.3) prove (I1) and (I2). In (I3) h = ∂_τG, and ∮∂_τG dℓ = 0. For (I4) let J = ∮f(y)y_τ²dℓ, and let 𝒞 be the cosine transform, 𝒞g(x) = ½∫|⟨x,u⟩|g(u)du; (Δ+2)𝒞 = R, so 𝒞^{−1} = (Δ+2)R^{−1} and ∫J·𝒞^{−1}w du = ∫(Δ_uJ+2J)R^{−1}w du = ∫⟨k_f⟩_θdσ by Lemma 3 (det∇²y = 1+X−zQ_uu−(1+p²)Q_ττ+2qpQ_τu+det Q in the frame τ,u). On the other hand ∫_{S_θ}(𝒞^{−1}w)(u)u⊗u du = ∇²w+wg on θ^⊥, because D²|⟨·,u⟩| = 2δ(⟨·,u⟩)u⊗u; and y_τ² = X⟨e,τ⟩² = X⟨e′,u⟩². So the same integral is ∫fX[∇²w(e′,e′)+w]dσ.
(I5) is ∫div(Φv) = 0, with ∇X = 2∇²y v and Δy = 2+X−tr Q. (I6) is ∫div(ΨT v) = 0 with T = Δy·g−∇²y: div T = −v on the unit sphere, T:∇²y = 2det∇²y, T(v,∇X) = 2X det∇²y, T(v,v) = X∇²y(e′,e′). ∎

**The function F.** Now let w = ρ−1. Then ∇²w(e′,e′) = ρ(1−Q_e′e′). We choose the multipliers in the form (u₁ = X/(1+X), sums over the entries of the certificate)
f = Σf_iw^i, κ_d = Σd_iw^i, κ_c = Σc_iw^i,
Φ = wρ−w²κ_d−w²κ_c+Σ_{k≥1}φ_{ik}w^iu₁^k, Ψ = −½wρ−wf+½w²κ_d+Σ_{k≥1}ψ_{ik}w^iu₁^k,
G = Σ_{k≥1}γ_{ik}w^iq(q²/z)^k+Σ_{k≥0}χ_{ik}w^iqp²z^{−k−1},
and a constant λ₁. The numbers are in `code_blind_A4/certificate.txt` (names: `lam1` = λ₁, `fs i` = f_i, `kd i` = d_i, `kc i` = c_i, `Phi`, `Psi`, `G`, `H` = φ, ψ, γ, χ). They are rational numbers with 5 decimals, |·| ≤ 13. Let F(θ) be the sum of the integrand of (I2), λ₁ times that of (I1) and the integrands of (I3)–(I6). All kernels are affine in (Q,det Q), so
(4.4) F = c₀+C(Q)+c₄det Q, C(Q) = c_eeQ_ee+c_ee′Q_ee′+c_e′e′Q_e′e′,
where the coefficients depend on ρ, X and, through ∫𝒥h·A_θ, linearly on A_θ. By (I1)–(I6):

**Proposition 1.** ∫_{S²}F dσ = ∫[−Δ_u per_K+λ₁(per_K−2π)]R^{−1}w du for every smooth K. ∎

For X = 0 all kernels are constant in φ or trace terms, and the choice of the X-free parts of Φ, Ψ gives
(4.5) c₀ = w²(λ₁−κ_d−2κ_c), C = w²κ_c·tr, c₄ = w²κ_d (X = 0).
In general every coefficient is w²α(w)+X·(a smooth function of (w,X), affine in A_θ), α as in (4.5).

## 5. The planar functional; upper bound

Let M ⊂ ℝ² be a symmetric convex body of perimeter 2π, P₀ = (ρ₀,0) ∈ ∂M, ρ(r) its radial function and
A(M) = ∫_{−π/2}^{π/2}(ρ(r)−ρ₀)dr/|sin r| = ∫_0^π(ρ(r)−ρ₀)dr/sin r.
The half curve from P₀ to −P₀ has the length π. We call M **admissible** if r₀B ⊂ M ⊂ R₀B and ρ(π/2) ≥ r₂(ρ₀). For K as in Section 3 all sections by planes through θ are admissible with ρ₀ = ρ(θ) by Lemma 1, and A_θ(φ) = A(M), M the section in the direction φ. A supporting line of M at P₀ has the form x−qy = ρ₀; q is its slope. As in Lemma 1(d), q² ≤ X_max(ρ₀). If ρ_K is differentiable at θ, then q = √X cos φ.

**Lemma 4.** Let κ > 0, |α| < π/2, T₁ < 0 < T₂, and let ψ be piecewise linear on [T₁,T₂] with ψ(T₁) = α, ψ(T₂) = α−π, except for a jump downwards at t = 0 (possibly 0). Put r = 2arctan e^t, ζ = ψ+r and suppose |ζ| < π/2 and −dψ/dt ≥ κ/cos ζ. Let J = sin ζ(0−)−sin ζ(0+) ≥ 0. If M is admissible with a supporting line of slope q at P₀ and sinh(−T₁)−q > 0, sinh T₂+q > 0, then
(5.1) A(M) ≤ U := (π−J r₂(ρ₀))/κ−ρ₀log[4(sinh(−T₁)−q)(sinh T₂+q)].

*Proof.* Let a₁ = r(T₁), a₂ = π−r(T₂). For every ζ, (ρ²+ρ′²)^{1/2} ≥ ρcos ζ+ρ′sin ζ. We use ζ = r+α on (0,a₁), the given ζ on (a₁,π−a₂) and ζ = r+α−π on (π−a₂,π); ζ is continuous except for the jump at π/2. Integration by parts gives, as the boundary terms at 0 and π (ρ₀sin α) and at a₁, π−a₂ cancel,
π ≥ J·ρ(π/2)+∫ρcos ζ(1−ζ_r)dr ≥ J r₂(ρ₀)+κ∫_{a₁}^{π−a₂}ρ dr/sin r,
because 1−ζ_r = −ψ_r = −(dψ/dt)/sin r. On the two end intervals ρ(r) ≤ ρ₀/(cos r−q sin r) and ρ(π−r) ≤ ρ₀/(cos r+q sin r). Now ∫dr/sin r = log tan(r/2), ∫dr/(sin r(cos r−q sin r)) = log(sin r/(cos r−q sin r)), cot a₁ = −sinh T₁ and cot a₂ = sinh T₂ give (5.1). ∎

(For given κ and α equality in the differential inequality is the Euler equation; the bound is then attained by the curve with ρ′/ρ = tan ζ. So nothing essential is lost.)

U is affine in ρ₀ and convex in q. Hence on a rectangle of (ρ₀,q) it is at most the bilinear interpolation of its values at the corners.

**Proposition 2.** Let HI(ρ₀,q), 0 ≤ q, be the continuous function that is bilinear on the cells of the grid in `planar_upper.txt` (76 values of ρ₀ from r₀ to R₀, step 0.16 in q) with the node values given there. Then A(M) ≤ HI(ρ₀,|q|) for every admissible M and every supporting line of slope q at P₀.

*Proof.* By the reflection (x,y) → (−x,y) of M we may assume q ≥ 0. `planar_upper.cpp` constructs for each cell a function ψ as in Lemma 4 (steps of length 0.0025 in t), checks −dψ/dt ≥ κ/cos ζ on every step by interval arithmetic, encloses J and T₂, and computes upper bounds of U at the four corners; r₂ is replaced by a lower bound on the cell. The node value is the maximum over the adjacent cells, rounded up. ∎

Examples: HI(1,0) = 0.056, HI(1,0.96) = −0.21, HI(0.8,0) = 0.73, HI(1.1,0) = −0.42.

## 6. Lower bound

**Proposition 3.** Let LO(ρ₀) be the piecewise linear function with the node values of `planar_lower.txt` (75 intervals, r₀ ≤ ρ₀ ≤ R₀). Then A(M) ≥ LO(ρ₀) for every admissible M.

Examples: LO(0.8) = −0.08, LO(1) = −1.14, LO(1.1) = −1.75, LO(1.2) = −2.15. (Numerical minima: 0.00, −1.003, −1.69, −2.08.)

**6.1 Polygons.** Let Λ(a,b) = log(b/a)/(b−a) = ∫_0^1ds/((1−s)a+sb) for a,b > 0. For points V = (x,y), W = (x′,y′) with y,y′ > 0 the integral of ρ dr/sin r over the segment VW is E(V,W) = (xy′−x′y)Λ(y,y′). (On a line αx+βy = 1 we have ρ = 1/(α cos r+β sin r), and (1/α)log(ρ sin r) is a primitive.) So for a polygonal arc Γ in the quadrant x,y ≥ 0 from P₀ through V₁,…,V_m to Z = (0,z), V_i = (x_i,y_i),
(6.1) A(Γ) := ∫_0^{π/2}(ρ−ρ₀)dr/sin r = ρ₀log(y₁/(2ρ₀))+Σ_{i=1}^{m}E(V_i,V_{i+1}), V_{m+1} = Z, and A(Γ) = ρ₀log(z/(2ρ₀)) for the segment P₀Z.
For fixed angles of the V_i, A(Γ) is a concave and increasing function of each radius |V_i|, because on an edge ρ = sin Δ/(sin(r₂−r)/a+sin(r−r₁)/b) is concave in (a,b). The length L(Γ) is convex in each radius.

**6.2 Splitting.** Let M be admissible, z = ρ(π/2), Z = (0,z), and let y = z+kx be a supporting line of M at Z. By the reflection x → −x we may assume k ≥ 0; put k = cz. The constraints are
r₂(ρ₀) ≤ z ≤ min(R₀,(π²/4−ρ₀²)^{1/2}) (Lemma 1(a) in the plane of M), c ≤ 1/ρ₀ (−P₀ lies below the line), z(1+k²)^{−1/2} ≥ r₀, that is c² ≤ r₀^{−2}−z^{−2}.
Let Γ₁ be the part of ∂M in the first quadrant and Γ₂ the reflection of the part in the second quadrant. Both are convex arcs from P₀ to Z, and
A(M) = A(Γ₁)+A(Γ₂), L(Γ₁)+L(Γ₂) = π.
They lie below the lines y = z+czx and y = z−czx respectively, in {x−q_my ≤ ρ₀}, q_m² = X_max(ρ₀), and in Ω = R₀B∩𝓔, 𝓔 = {V: |V−P₀|+|V+P₀| ≤ π}: every V ∈ M satisfies 2|V−P₀|+2|V+P₀| ≤ 2π. 𝓔 is an ellipse with the semi-axes π/2 and (π²/4−ρ₀²)^{1/2}; it matters only for ρ₀ > 1. For every λ ≥ 0
(6.2) A(M) ≥ λπ+inf_{Γ₁}(A−λL)+inf_{Γ₂}(A−λL),
the infima over all convex arcs from P₀ to Z in the quadrant with these constraints.

**Lemma 5 (structure).** Let k ∈ ℝ, let ℓ_Z be the line y = z+kx and ℓ_P the line x−q_my = ρ₀. Consider all convex arcs from P₀ to Z in the quadrant, below ℓ_Z, on the side x−q_my ≤ ρ₀ and in Ω. Let λ ≥ 0 satisfy λ sin r ≤ 2 for all points of the circular part of ∂Ω with these constraints (r the angle), and λ ≤ λ_𝓔 (see (e)) if points of the elliptic part satisfy them. Then the infimum of g = A−λL is the infimum over the following arcs: (i) the segment P₀Z; (ii) polygonal arcs with vertices on ∂Ω, at most two on the circular and at most two on the elliptic part; (iii) the arc with the vertex ℓ_P∩ℓ_Z; (iv) if k < 0, arcs as in (i) or (ii) with one additional last vertex V_b ∈ ℓ_Z before Z.

*Proof.* Inscribed polygons approximate A and L (ρ is Lipschitz with a common constant, so dominated convergence applies at r = 0). So consider arcs with at most m vertices. This set is compact and g is continuous on it; take a minimizer with the smallest number of vertices.
(a) *Radial moves.* If V_i is moved radially with its neighbours fixed, g is concave in |V_i|. At the lower end of the admissible interval V_i is on the segment V_{i−1}V_{i+1}; at the upper end V_i reaches ∂Ω, ℓ_P or ℓ_Z, or a neighbour becomes flat. A concave function has its minimum at an end point, and a flat vertex can be omitted. So every V_i lies on ∂Ω∪ℓ_P∪ℓ_Z. If V_i ∈ ℓ_P, then i = 1, and if V_i ∈ ℓ_Z, then i = m, by convexity.
(b) *Moves along ℓ_P.* Let V₁ = (ρ₀+q_mt,t) and let W = (x,y) be the next vertex (or Z), D = ρ₀−x+q_my ≥ 0. Then A = const+D·Φ₀(t/y), Φ₀(s) = s log s/(s−1). Φ₀ is concave: Φ₀″ = n(s)/(s−1)³ with n(s) = 2log s−s+1/s, n(1) = 0, n′ = −(1−1/s)² ≤ 0. L is convex in t. So V₁ moves to P₀, to ∂Ω, to ℓ_Z, or W becomes flat.
(c) *Moves along ℓ_Z for k ≥ 0.* Let V_m = (s,Y), Y = z+ks, and let U = (x,y) be the previous vertex, D = z+kx−y ≥ 0. For k > 0, A = const+(D/k)Φ₀(Y/y), and for U = P₀, A = const+(ρ₀+z/k)log Y; for k = 0, A is affine in s. So g is concave in s, and V_m moves to Z, to ∂Ω, to ℓ_P, or U becomes flat.
(d) *Circular part.* Let V₁,V₂,V₃ be consecutive vertices on |V| = R₀ with angles r₁ < r₂ < r₃. Omit V₂. For a chord of the angle δ, ∫ρ dr−2L = 2R₀[cos(δ/2)artanh(sin(δ/2))−2sin(δ/2)] =: 2R₀F₀(δ/2). F₀(0) = 0 and F₀″(x) = −cos x·artanh(sin x)−tan x+2sin x ≤ −sin x(cos x+1/cos x−2) ≤ 0 on [0,π/2). So F₀ is subadditive, and omitting V₂ changes ∫ρ dr by −δ_A and L by −δ_L with δ_A ≥ 2δ_L. As ρ decreases pointwise, A decreases by at least δ_A/sin r₃ ≥ λδ_L, so g does not increase.
(e) *Elliptic part.* Let 𝓔 have the semi-axes a = π/2, b, V(t) = (a cos t,b sin t), and let t₁ < t₂ < t₃ be in [t_𝓔,π/2]. The triangle V₁V₂V₃ has the area T; omitting V₂ decreases A by ∫(ρ²−ρ̃²)/((ρ+ρ̃)sin r)dr ≥ T/b, since ½∫(ρ²−ρ̃²)dr = T and ½(ρ+ρ̃)sin r ≤ b. L decreases by b₁+b₂−b₃ (b_i the sides, b₃ = |V₁V₃|), and T/(b₁+b₂−b₃) = (b₁+b₂+b₃)/(4tan(η/2)) ≥ b₃/(2tan(η/2)), η the exterior angle at V₂. A chord of an ellipse is parallel to the tangent at the middle parameter; so with S² = a²sin²t_𝓔+b²cos²t_𝓔 (the minimum of |V′|² on the arc) and δ = (t₃−t₁)/2 we have η ≤ abδ/S² and b₃ ≥ 2S sin δ. The quotient sin δ/tan(abδ/(2S²)) decreases in δ. So omitting V₂ does not increase g if λ ≤ λ_𝓔 := S sin δ₀/(b tan(abδ₀/(2S²))), δ₀ = (π/2−t_𝓔)/2.
By (a)–(e) a minimizer with the smallest number of vertices is of one of the types (i)–(iv). ∎

**6.3 The program** `planar_lower.cpp` verifies for every cell [ρ_a,ρ_b] of the grid that the right side of (6.2) is at least LO(ρ₀). It subdivides the rectangle of (z,c) adaptively; for each box one multiplier λ from {0.95,1,…,2.5} is used that satisfies the conditions of Lemma 5. The constraints are relaxed to the largest ones on the box. Estimates on a box (all in interval arithmetic):
- *ρ₀ and z.* For fixed V_i, A−λL is concave in ρ₀ and in z: ρ₀log(y₁/(2ρ₀)) is concave in ρ₀, E(V_m,Z) = x_mΦ₀(z/y_m) is concave in z, distances are convex. So the corners (ρ_a,ρ_b)×(z_a,z_b) suffice, and node values of LO can be interpolated linearly.
- *Vertices on ∂Ω.* They have parameters t in cells of length about 0.02 or less; on a cell of length w a function is at least the minimum of its end values minus (w²/8)·sup(second derivative)₊. The distances satisfy −|V−Q|″ ≤ |V″| ≤ a. For E, since V″ = −V:
 (6.3) with N_E = xy′−x′y: E″ = −N_EΛ+2N_E′Λ₁y_t+N_E(Λ₁₁y_t²−Λ₁y). The derivatives Λ₁ ≤ 0 and Λ₁₁ ≥ 0 of Λ with respect to y satisfy |Λ₁| ≤ 1/(2m²), Λ₁₁ ≤ 2/(3m³), m = min(y,y′); |Λ₁| ≤ 1/(y(y′−y)), Λ₁₁ ≤ 1/(y²(y′−y)) for y < y′; |Λ₁| ≤ Λ/(y−y′), Λ₁₁ ≤ 2Λ/(y−y′)² for y > y′;
 (6.4) for the first vertex V of an edge VQ with x_Q ≤ x: E = x log(y_Q/y)+(x−x_Q)ψ₀(log(y_Q/y)), ψ₀(τ) = τ/(e^τ−1). As ψ₀′ ≤ 0 and ψ₀″+ψ₀′ = −e^τ(2sinh τ−2τ)/(e^τ−1)³ ≤ 0, E″ ≤ x(2+1/sin²t−log(y_Q/y)). It is combined with (ρ₀log y)″ = −ρ₀/sin²t.
- *Family (iii)* is evaluated by intervals on subdivided boxes.
- *Family (iv) without vertices on ∂Ω:* for V_b = (s,z(1−cs)), A = ρ₀log(z/(2ρ₀))+(1/c−ρ₀)(−log(1−cs)). This is convex in s, and −λL is concave; so on [s_a,s_b] g is at least the minimum of the two end values, with A(s_b) replaced by the tangent at s_a.
- *Family (iv) with vertices on ∂Ω:* let U be the last vertex on ∂Ω and V_b = (s,z(1−cs)). As U ∈ ∂Ω, 0 ≤ s ≤ x_U and y_{V_b} ≥ y_U. For fixed s, A and L increase if V_b moves upwards (ρ dr/sin r is the form (x dy−y dx)/y with the exterior derivative dx∧dy/y). So c is replaced by the upper end c_b of its interval in A, and in L by the ends that give an upper bound. For fixed U, A is convex in s if U lies below the line with the slope c_b (formula in (c) with k < 0); then A lies above the continuation of the previous chord. Otherwise A is concave in s. Two simpler bounds: A ≥ A(…U,Z); and the arc from U to Z is monotone in x and y, so its length is at most x_U+z−y_U. For fixed s each of these lower bounds is a smooth function of the parameter of U. It is estimated by its values at the ends of the cell and a bound of the second derivative (for the box that contains all positions of V_b that are used) before the best one is taken.
- *Near ρ₀ = R₀* vertices on the circle with angle less than 2·10⁻⁴ are possible (at most two). They are omitted; this decreases A and changes L by at most 2max|P₀V|+2·10⁻⁴R₀, which is subtracted with the factor λ.
Result: all 75 cells are verified. ∎(Proposition 3)

## 7. The final inequalities

Let t = 0.002. For r₀ ≤ ρ ≤ R₀, w = ρ−1 and 0 ≤ X ≤ X_max(ρ) let 𝒜(ρ,X) be the set of bounded measurable π-periodic functions A for which there is a constant a with LO(ρ) ≤ A(φ)+a ≤ HI(ρ,√X|cos φ|).

**Proposition 4.** Let c₀, C, c₄ be the coefficients in (4.4) for the multipliers of `certificate.txt`. For all (ρ,X) as above and all A ∈ 𝒜(ρ,X):
c₀ ≥ tX, C(d) ≥ 0 for every d = (cos ψ,sin ψ) (that is, the quadratic form C is nonnegative), c₄ ≥ 0.

Here C(d) = c_ee cos²ψ+c_ee′ cos ψ sin ψ+c_e′e′ sin²ψ. For Q ≥ 0 it follows that C(Q) ≥ 0 and det Q ≥ 0, hence **F ≥ tX**.

*Proof (by `certificate_check.cpp`).* (1) *Form of the coefficients.* Let c be one of c₀−tX, C(d), c₄. Then c = w²α(w)+X·G(w,X;A), where α is λ₁−κ_d−2κ_c, κ_c or κ_d and
G = B(w,X)+∫_0^{2π}K(φ;w,X)A(φ)dφ, K = 𝒥k,
with an explicit kernel Xk(φ;w,X) (the part of the kernel of (I1)–(I4) that vanishes for X = 0); B contains the local terms and w·k̄. All factors X are cancelled algebraically, for instance (z^{1/2}−1)/X = cos²φ/(1+z^{1/2}). So the case X → 0 needs no special treatment. As ∫K = 0,
(7.1) inf_{A∈𝒜}∫KA dφ ≥ −∫_0^{2π}K_−(φ)·osc(φ)dφ, osc(φ) = HI(ρ,√X|cos φ|)−LO(ρ) ≥ 0, K_− = max(−K,0).
The right side is a concave function of K.
(2) *Grid.* The program uses nodes in w (all grid values of LO and HI and their midpoints), nodes in X with the step 0.002/(1+X), 256 nodes in φ and 49 values of ψ in [0,π/2]; ψ ∈ [π/2,π] is covered by the symmetry φ → −φ. At the nodes the kernels k are computed in interval arithmetic and 𝒥 is applied as a matrix with explicit error bounds.
(3) *Between the nodes.* On a cell, K is the bilinear interpolation of the four corner functions up to an error η, and by concavity G is at least the interpolation of the corner values minus: 
- the X-error (h²/8)sup|∂_X²|. For f = Σf̂_je^{2ijφ} let ‖f‖_W = Σ(1+|j|)|f̂_j|. This norm is submultiplicative and sup|𝒥f| ≤ ‖f‖_W/(2π). For ν ≥ 0, ‖z^{−ν}‖_W ≤ 1+(νX/2)^{1/2}: the coefficients of z^{−ν} = (1+X/2+(X/2)cos 2φ)^{−ν} have the signs (−1)^j, so Σ|f̂_j| = z^{−ν}|_{φ=π/2} = 1 and Σj²|f̂_j| = νX/2 (second derivative in 2φ at φ = π/2); use the Cauchy–Schwarz inequality. This gives explicit bounds for the second X-derivatives of all kernels. The local terms are polynomials in 1/(1+X), their second derivatives are enclosed directly;
- the w-error: all terms are polynomials in w;
- the φ-error: K_− is at most its linear interpolation plus (π/256)²/8·sup|K″|, and |K″| ≤ Σ_l4l²(l/2π)|k̂_l| (computed for l < 64; the rest is below 10⁻¹², because k is analytic and bounded by 10⁷ for |Im φ| ≤ ½, so |k̂_l| ≤ 10⁷e^{−l});
- the ψ-error (Δψ)²/2 times the amplitude;
- the interpolation of the product K_−·osc in w (at most ¼ of the product of the differences).
osc is replaced by its maximum over each cell in X and φ.
(4) *Conclusion on a cell.* So c/X ≥ αw²/X+l(w) with a linear function l, and α ≥ 0. The minimum of the right side on the cell is computed exactly, or with the interpolated w²α and its second-order error. It is positive on all 244 090 cells. The smallest values of c/X are 0.0053 for c₀−tX, 0.0027 for C and 0.0029 for c₄; for X = 0 the inequalities say α ≥ 0. ∎

## 8. End of the proof

Let K be as in the Theorem, scaled so that per_K ≡ 2π. K need not be smooth.

**Lemma 6.** There are smooth origin-symmetric convex bodies K_k → K with ∫_{S²}F_k dσ → 0, where F_k is the function (4.4) for K_k.

*Proof.* Let K_k → K be smooth origin-symmetric convex bodies (for instance N_k = averages of N over small rotations). We write ρ_k, y_k, X_k, Q_k, w_k = ρ_k−1. Then ρ_k → ρ uniformly, the functions ρ_k have a common Lipschitz constant, ∇ρ_k → ∇ρ almost everywhere, and
(8.1) ∫(tr Q_k+det Q_k)dσ ≤ C₀,
by (I5) with Φ = 1 and (I6) with Ψ = ½. For the test function we use smooth even functions w_δ (averages of w = ρ−1 over small rotations) with w_δ → w uniformly, a common Lipschitz constant, and ∇w_δ → ∇w in L¹ for δ → 0. Fix δ and let g_δ = R^{−1}w_δ ∈ C^∞. Then for k → ∞
I_{k,δ} := ∫[−Δ_u per_{K_k}+λ₁(per_{K_k}−2π)]g_δdu = ∫(per_{K_k}−2π)(λ₁g_δ−Δg_δ)du → 0,
as per_{K_k} → 2π uniformly. The identities (I1)–(I6) hold for the body K_k and the test function w_δ. So I_{k,δ} = ∫F_{k,δ}dσ, where F_{k,δ} is obtained from F_k by replacing w_k by w_δ in all brackets ⟨·⟩, in the term −w of (I1) and in the factor w of (I4), ∇²w_k(e′,e′) by ∇²w_δ(e′,e′) in (I4).
*The brackets.* The kernels are affine in (Q_k,det Q_k) with bounded smooth coefficients. A_θ[w_δ]−A_θ[w_k] is bounded by ∫min(C r,2‖w_δ−w_k‖_∞)dr/sin r. So these replacements change ∫F_k by at most ω(‖w_δ−w_k‖_∞)·∫(1+tr Q_k+det Q_k), ω(0+) = 0.
*The term with ∇²w.* We have to show that D = ∫f(ρ_k)X_k∇²a(e′,e′)dσ → 0 for a = w_δ−w_k (first k → ∞, then δ → 0). Let b = w_k and T(a) = Δa·g−∇²a. As ∇y_k = ∇b/ρ_k, D = ∫ϑ(b)T(a)(∇b,∇b)dσ with the smooth function ϑ = f/ρ² of b, because X e′⊗e′ = v^⊥⊗v^⊥ and ∇²a(v^⊥,v^⊥) = T(a)(v,v). Let Ψ₁′ = ϑ. With div T(a) = −∇a and T(a):∇²b = T(b):∇²a we get
D = −∫Ψ₁(b)[T(b):∇²a−∇a·∇b]dσ,
∫Ψ₁(b)T(b):∇²a dσ = ∫a[2ϑ(b)det∇²b+ϑ′(b)T(b)(∇b,∇b)−2ϑ(b)|∇b|²−Ψ₁(b)Δb]dσ.
∇²b is a bounded combination of g, ∇y_k⊗∇y_k and Q_k. So by (8.1) |D| ≤ C₁(‖a‖_∞+‖∇a‖_{L¹}) with C₁ independent of k and δ, and D → 0.
Hence limsup_k|∫F_k dσ| ≤ o(1) for δ → 0, that is, ∫F_k dσ → 0. ∎

**Lemma 7.** There are ε_k → 0 with F_k ≥ tX_k−ε_k(1+tr Q_k+det Q_k) on S².

*Proof.* Let A_k(θ,φ) be the function A_θ for K_k. We claim that uniformly in θ and φ, up to errors ≤ ε_k: r₀ ≤ ρ_k ≤ R₀, X_k ≤ X_max(ρ_k) and LO(ρ_k) ≤ A_k ≤ HI(ρ_k,√X_k|cos φ|). Otherwise there is a sequence of points (θ_k,φ_k) at which one of these inequalities fails by a fixed ε > 0. For a subsequence θ_k → θ, the directions τ_k converge to a direction τ at θ, the sections M_k of K_k by span(θ_k,τ_k) converge to the section M of K by span(θ,τ), and the supporting lines of M_k at ρ_k(θ_k)θ_k, whose slopes are √X_k cos φ_k, converge to a supporting line of M at ρ(θ)θ; similarly the supporting planes of K_k converge to a supporting plane of K, for which the proof of Lemma 1(d) holds as well. A(M_k) → A(M) by the common Lipschitz constant. M is admissible, so Lemma 1 and Propositions 2 and 3 for M contradict the failure in the limit (LO, HI and X_max are continuous).
The coefficients in (4.4) are continuous in (ρ,X) and in A (uniform norm). With Proposition 4 they satisfy c₀ ≥ tX_k−ε_k, C ≥ −ε_k and c₄ ≥ −ε_k with new ε_k → 0. As Q_k ≥ 0, the claim follows. ∎

*Proof of the Theorem.* By Lemmas 6 and 7 and (8.1), t∫X_k dσ ≤ ∫F_k dσ+ε_k(4π+C₀) → 0. As ∇y_k → ∇ log ρ almost everywhere and boundedly, ∫|∇log ρ|²dσ = 0. ρ is Lipschitz, so it is constant, and K is a ball centred at the origin. ∎

## 9. Programs (`code_blind_A4/`)

`run_all.sh` compiles and runs everything in about 6 minutes on one core; with the argument `tests` it also runs the floating-point tests of Section 10.

| File | Purpose |
|---|---|
| `iv.hpp` | interval arithmetic with doubles: outward rounding by `nextafter`; exp, log, atan, sin, cos by own series with remainder bounds. `iv_test.cpp`, `iv_test.py`: test against ball arithmetic with 120 bits |
| `planar_upper.cpp` → `planar_upper.txt` | Proposition 2 |
| `planar_lower.cpp`, `lower_targets.txt` → `planar_lower.txt` | Proposition 3 |
| `certificate.txt` | the 46 multipliers |
| `certificate_check.cpp` → `certificate_check.txt` | Proposition 4 |
| `identity_check.py`, `cross_check.py`, `planar_test.py`, `final_scan.py` (with outputs) | floating-point tests, not used in the proof |

*Rounding.* All kernels, local terms, planar functionals and constants are computed in interval arithmetic. In `certificate_check.cpp` the matrix 𝒥 is applied in floating point with an explicit error bound; the remaining sums there have at most 10³ terms with absolute sums below 10⁴, so their rounding errors are below 10⁻⁸, and 10⁻⁷ is subtracted from every bound. In `planar_lower.cpp` a margin of 10⁻⁹ covers a few products outside the interval arithmetic.

The linear program that produced the multipliers is not needed for the proof. (Coefficients on about 1000 sample points (ρ,X), 8 directions ψ, worst functions A added step by step; then the ℓ¹ norm of the multipliers was minimized for 85 % of the best margin.)

## 10. Tests (floating point)

1. *Reduction.* `identity_check.py`: for a smooth body with ρ from 0.83 to 1.03 whose perimeters vary by 12 %, with A_θ computed directly from the body, ∫F dσ = 0.56369450, and the right side of Proposition 1, computed independently with spherical harmonics, is 0.56369450. Each free identity holds with a relative error ≤ 3·10⁻⁹.
2. *Coefficients.* `cross_check.py`: the coefficients computed by `certificate_check.cpp` agree with a separate implementation of the formulas of Section 4 at 42 random points and for a test function A up to 3·10⁻¹².
3. *Planar bounds.* `planar_test.py`: 2555 random admissible polygons and local searches towards both bounds. The smallest values are A−LO = 0.074 and HI−A = 0.017.
4. *Single arcs.* For 750 boxes of the subdivision in Section 6.3 the lower bounds of A−λL for one arc were compared with 225 000 random arcs of all types in Lemma 5 (also after local searches): no violation; equality occurs for the segment P₀Z at the corners of the boxes. (This test used a version of the program that prints the bounds; it is not in the folder.)
5. *Final inequalities.* `final_scan.py`, independent of `certificate_check.cpp`: at 24 000 random points (ρ,X) with 49 directions ψ and the worst function A, the smallest values of (c₀−tX)/X, C/X and c₄/X are 0.0065, 0.0073 and 0.0041 (rigorous lower bounds: 0.0053, 0.0027, 0.0029).

## 11. Remarks

1. *Where the hypotheses enter.* Convexity: Q ≥ 0, Lemma 1, and convexity of the sections in Section 6. The value per_K = 2π: in the a priori bounds and in the planar problems. Origin symmetry: R is injective only on even functions, and the sections are symmetric.
2. *The equality case* is visible in the certificate: for K = B we have w = 0, X = 0 and all coefficients vanish.
3. *Slack.* The margins are small but not critical. The linear program still has a positive margin if LO is lowered by 0.05 more, and finer grids increase the verified margins.
4. *What is not used:* the local theorem (A3), Theorem 4 on zonoids (A2) and the inequality (B).
5. *Dimension.* The proof is for n = 3. I did not study n ≥ 4.

## 12. Literature (searched after the proof was written down, 13:45 PT)

- The question is the ball case of Problem 7.6 in R. J. Gardner, *Geometric Tomography*. His update of 14 September 2026 (version 3.0) says: "The problem as stated, in all its versions, is still open."
- V. Yaskin (*On perimeters of sections of convex polytopes*) states the ball case separately: "it is not known whether the uniqueness holds if one of the bodies is the Euclidean ball".
- Known special cases: C¹ star bodies of revolution (R. Howard, F. Nazarov, D. Ryabogin, A. Zvavitch); two origin-symmetric polytopes (V. Yaskin, 2010); one-parameter analytic deformations of the ball (A. Rusu). Without symmetry uniqueness fails (D. Ryabogin, V. Yaskin, arXiv:1201.0544).
- L. Montejano, arXiv:2108.08917v2, remarks that a symmetric convex body with equal "perimeter areas" is a ball. This is in the section on orthogonal projections and uses support functions; it does not concern sections.

I found no proof for central sections. No result from a copy of this repository appeared or was opened.
