Curated by Paata Ivanisvili

# N121: the centroid and the circumcentre relative to the diameter, dimension three

Problem id: N121, item "the sharp bounds for the centroid and the circumcentre relative to the diameter, if d ≥ 3". Constructor A. 22 December 2026, started 10:40 PT.

**Status: PROVED for d = 3** (complete proof below; the last step is a covering of a five-dimensional box in interval arithmetic; not yet audited). In R³ the best constant is c_3/2 = 0.29854…, the value that the bodies with diam K = 2R suggest. **Not proved:** d = 4 (Section 10). For d ≥ 5 the constant c_d/2 is wrong; this is known (`targets/centroid-circumcentre-3/constructor_A.md`, Proposition 4).

## 1. Claims

> **Notation.** K ⊂ R³ a convex body (compact, convex, with interior points); g its centroid; B(o,R) the smallest ball that contains K; diam K the diameter. Let θ_0 ∈ (0,π/2) be the solution of 3(θ−sin θ cos θ) = cos³θ, and
>  c_3 = (3/4)cos θ_0 = 0.597082517….
> This is the constant of the sheet N121 for d = 3 (best constant in |g−o| ≤ c_3R).
>
> **Theorem 1.** For every convex body K ⊂ R³,  |g−o| < (c_3/2)·diam K. The constant c_3/2 = 0.2985412… cannot be replaced by a smaller one.
>
> **Lemma A (nearly antipodal contact points).** Let o = 0, R = 1, let v be a unit vector, and let K contain two points p, q of the unit sphere with |p+q| ≤ 0.15·|p−q| and ⟨q,v⟩ ≤ ⟨p,q⟩⟨p,v⟩. Then ⟨g,v⟩ < (c_3/2)|p−q|.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| Section 3 | reduction to three contact points, five parameters | [proved] |
| Section 4 | criterion P < N for a chord between two contact points | [proved] |
| Section 5 | the planar maximum M; table; slope inequality (S) | [proved; the numbers in ball arithmetic, `code_A/make_table.py`]; uses the planar inequality of the sheet, Theorem `t:anti` |
| Lemma A | nearly antipodal pairs | [proved]: 0 ≤ b ≤ 0.01 by hand, 0.01 ≤ b ≤ 0.15 by a covering, `code_A/cover.cpp` (part A) |
| Lemma B | all other triples of contact points | [proved, computer-assisted]: covering, `code_A/cover.cpp` (part B) |
| Theorem 1 | | [proved] from the above; the optimality is known |
| N | numerical suprema for given contact points (`code_A/sup_given_contacts.py`), d = 4 | [numerical], not used |

**Idea of the proof.** Let o = 0, R = 1 and D = diam K. For D = 2 the inequality is known. For D < 2 no two contact points are antipodal. Take a chord [p,q] between two contact points and integrate over the half-planes bounded by the line pq. In each of them the section of K is a planar convex set between a chord and an arc of a circle, and the largest height of its centroid is explicit. This height can be larger than (c_3/2)D, but only for half-planes in a small sector W. The half-planes are not independent: by a theorem of Ball the numbers (mass of the section)^{1/2} are the radial function of a *convex* set G in the plane orthogonal to pq, and G contains 1/√3 times the projection of every point of K, in particular of o and of the third contact point. So a fixed part of the mass lies outside W, and there the planar bound has a loss of first order. The comparison of the gain P in W with this loss N is an explicit inequality in five parameters.

## 3. Reduction to three contact points

Let o = 0 and R = 1; B is the closed unit ball, S the unit sphere, D = diam K, γ = c_3D/2. By Jung's theorem D ≥ √(8/3). There is a finite set P ⊂ K∩S with 0 ∈ conv P. **Assume that |g| ≥ γ**; put v = g/|g|, so ⟨g,v⟩ ≥ γ. We derive a contradiction.

*Three points.* Let a = max{a' ≥ 0: −a'v ∈ conv P}. Then −av is not an interior point of conv P, so it lies in a face of dimension ≤ 2, and by Carathéodory's theorem there are p_1, p_2, p_3 ∈ P (not necessarily different) and λ_i ≥ 0 with

(3.1)  Σλ_i = 1, Σλ_ip_i = −av, a ≥ 0.

Let y_i = ⟨p_i,v⟩ and r_i = √(1−y_i²), the length of the component of p_i orthogonal to v. Number the points such that y_1 ≥ y_2 ≥ y_3, and let s = −y_3. Then

(3.2)  y_3 ≤ 0 and y_2+y_3 ≤ 0.

*Proof.* Σλ_iy_i = −a ≤ 0 gives y_3 ≤ 0. Suppose y_2 > −y_3 = s; then y_1 > s too, and r_1, r_2 < r_3. Let λ = λ_1+λ_2. If λ > 0, then λ_3s ≥ λ_1y_1+λ_2y_2 > λs, so λ_3 > λ; the components orthogonal to v give λ_3r_3 ≤ λ_1r_1+λ_2r_2 < λr_3, so λ_3 < λ, a contradiction. (If s = 0, the first inequality 0 ≥ λ_1y_1+λ_2y_2 > 0 is already impossible.) If λ = 0, then p_3 = −av = −v, s = 1 and y_2 > 1, which is impossible. ∎

*An elementary bound.* For x ∈ K we have 4⟨g,v⟩ ≤ 3h_K(v)+⟨x,v⟩ (Minkowski, Radon), with equality only if K is a cone with the apex x and the base in {⟨·,v⟩ = h_K(v)}. Take x = p_3. We have h_K(v) ≤ 1; if h_K(v) = 1, then K has only one point at this height and K is not such a cone. So 4|g| < 3−s. Moreover K has a point at the height h_K(v), so h_K(v)+s ≤ D and 4|g| ≤ 3(D−s)−s. With |g| ≥ γ = c_3D/2 we get 2c_3D < 3−s and (3−2c_3)D ≥ 4s, and together s < (3−2c_3)/(1+2c_3) = 0.8230…. So

(3.3)  s < 0.824, D ≥ max{√(8/3), |p_i−p_j|, 4s/(3−2c_3)}, 2c_3D < 3−s.

*Parameters.* Let Δ_12, Δ_23, Δ_31 be the angles between the components of p_1, p_2, p_3 orthogonal to v, taken in the cyclic order. By (3.1) these components surround 0; so, after a reflection, Δ_12, Δ_23, Δ_31 ∈ [0,π] and Δ_12+Δ_23+Δ_31 = 2π. (If some λ_i or r_i is 0, the position of this component can be chosen or is irrelevant, and the same is true.) Put

 S_ij = r_ir_j sin Δ_ij ≥ 0, S = S_12+S_23+S_31, C_ij = ⟨p_i,p_j⟩ = y_iy_j+r_ir_j cos Δ_ij.

If the S_ij are not all 0, then λ_1:λ_2:λ_3 = S_23:S_31:S_12, so

(3.4)  S_23y_1+S_31y_2+S_12y_3 ≤ 0.

If the S_ij are all small, (3.4) says little. Then we use

(3.5)  for every i there is j ≠ i with r_iy_j ≤ r_jy_i cos Δ_ij.

*Proof.* The component of (3.1) in the direction of the part of p_i orthogonal to v gives Σ_jλ_jr_j cos Δ_ij = 0 (Δ_ii = 0), and Σλ_jy_j = −a. So Σ_jλ_j(r_iy_j−r_jy_i cos Δ_ij) = −ar_i ≤ 0, where the term j = i is 0. As λ_i < 1 (λ_i = 1 would give p_i = −v, s = 1), one of the other terms with λ_j > 0 is ≤ 0. ∎

The five numbers (y_1,y_2,y_3,Δ_12,Δ_23) determine (p_1,p_2,p_3,v) up to an isometry.

## 4. The criterion for one chord

Let p ≠ q be two of the points p_i (or any two points of K∩S), x' a further point of K, and

 m = (p+q)/2, ρ = |p−q|/2, e = (p−q)/(2ρ), z_0 = −m/ρ, b = |z_0| = |p+q|/|p−q|.

Since |m|²+ρ² = 1, K̂ = (K−m)/ρ is contained in the ball with the centre z_0 and the radius 1/ρ = √(1+b²). K̂ contains ±e and z_0 (the image of 0), and z_0 ⊥ e. Write v = v_ee+w with w ⊥ e. As ⟨x,v⟩ = ρ(⟨X,v⟩−⟨z_0,v⟩) for x = m+ρX, the assumption ⟨g,v⟩ ≥ γ is

(4.1)  ∫_{K̂}(⟨X,v⟩−⟨z_0,w⟩−γ/ρ)dX ≥ 0.

*Half-planes.* For a unit vector ω ⊥ e let K_ω = {(σ,r): r ≥ 0, σe+rω ∈ K̂}, and for κ ∈ R let

 D(κ) = {(σ,r): r ≥ 0, σ²+r² ≤ 1+2κr}, m(κ) = ∫_{D(κ)}r dσdr.

K_ω is convex and I := [−1,1]×{0} ⊂ K_ω ⊂ D(⟨z_0,ω⟩). Let M(κ;v_e,τ) be the supremum of v_eσ̄+τr̄ over all convex Q with interior points, I ⊂ Q ⊂ D(κ), where (σ̄,r̄) is the centroid of Q with respect to the measure r dσdr. With f(ω) = ∫_{K_ω}r dσdr and dX = r dσ dr dω, (4.1) gives

(4.2)  ∫f(ω)E(ω)dω ≥ 0, E(ω) = M(⟨z_0,ω⟩;v_e,⟨w,ω⟩)−⟨z_0,w⟩−γ/ρ, 0 ≤ f(ω) ≤ m(⟨z_0,ω⟩).

**Lemma 1 (Ball).** G = {rω: ω ⊥ e, |ω| = 1, 0 ≤ r² ≤ f(ω)} is convex.

*Proof.* (K. Ball, Studia Math. 88 (1988), 69–84, for log-concave functions; here is a short proof for the case that we need.) Let ℓ(z) be the length of the chord of K̂ over z ∈ e^⊥ in the direction e. ℓ is concave on its support, and f(ω) = ∫_0^∞ℓ(rω)r dr. For x ∈ e^⊥∖{0} let A(x) = ∫_0^∞ℓ(rx)r dr. A(λx) = λ^{−2}A(x), so A(x)^{−1/2} is the gauge function of G, and we have to show A(x_1+x_2)^{−1/2} ≤ A(x_1)^{−1/2}+A(x_2)^{−1/2} when A_i := A(x_i) > 0. Define r_i(u), 0 < u < 1, by ∫_0^{r_i(u)}ℓ(rx_i)r dr = uA_i; so ℓ_ir_ir_i' = A_i with ℓ_i = ℓ(r_ix_i). Let a_i = 1/r_i and t = 1/(a_1+a_2). Then t(x_1+x_2) = (a_1/(a_1+a_2))·r_1x_1+(a_2/(a_1+a_2))·r_2x_2, hence ℓ(t(x_1+x_2)) ≥ (a_1ℓ_1+a_2ℓ_2)/(a_1+a_2), and t' = t²(a_1²r_1'+a_2²r_2') = t²(A_1a_1³/ℓ_1+A_2a_2³/ℓ_2). By the Cauchy–Schwarz inequality, used twice,
 ℓ(t(x_1+x_2))·t·t' ≥ (a_1+a_2)^{−4}(a_1ℓ_1+a_2ℓ_2)(A_1a_1³/ℓ_1+A_2a_2³/ℓ_2) ≥ (a_1+a_2)^{−4}(A_1^{1/2}a_1²+A_2^{1/2}a_2²)² ≥ (A_1^{−1/2}+A_2^{−1/2})^{−2}.
Integrate over u ∈ (0,1). ∎

**Points of G.** *If X ∈ K̂ and X^⊥ is its component orthogonal to e, then X^⊥/√3 ∈ G.* Indeed, let X^⊥ = rω, r > 0. K_ω contains the triangle with the base I and an apex at the distance r from I, and ∫r' dσdr' over this triangle is r²/3. So

(4.3)  A_0 := z_0/√3 ∈ G and A_1 := (x'−m)^⊥/(ρ√3) ∈ G.

**Lemma 2 (criterion).** Let E^+ and R > 0 be bounded measurable functions of ω with E ≤ E^+ and m(⟨z_0,ω⟩) ≤ R(ω)², let W = {E^+ ≥ 0}, and let E^+ < 0 outside W. For A ∈ G and ω* ∈ W let ϱ(ω) be the radial function of the triangle conv{0,A,R(ω*)ω*}, and
 P = ∫_WR²E^+dω, N(ω*) = −∫_{W^c}ϱ(ω)²E^+(ω)dω.
If W = ∅, or if P < inf_{ω*∈W}N(ω*) for some A ∈ G, then (4.2) is false.

*Proof.* K̂ has interior points, so f > 0 on a set of positive measure. If f = 0 almost everywhere on W, then ∫fE < 0. Otherwise let θ = sup_Wf^{1/2}/R ∈ (0,1]. For η ∈ (0,1) choose ω* ∈ W with f(ω*)^{1/2} ≥ (1−η)θR(ω*). By Lemma 1, G contains conv{0,A,(1−η)θR(ω*)ω*} ⊃ (1−η)θ·conv{0,A,R(ω*)ω*}. So f ≥ (1−η)²θ²ϱ² outside W, and f ≤ θ²R² on W. Hence ∫fE ≤ θ²(P−(1−η)²N(ω*)), which is negative for small η. ∎

**Coordinates.** Let w ≠ 0, ŵ = w/|w|, and let ŵ^⊥ be the unit vector orthogonal to e and w with ⟨z_0,ŵ^⊥⟩ ≥ 0; ω = cos φ·ŵ+sin φ·ŵ^⊥, |φ| ≤ π. Then ⟨w,ω⟩ = |w|cos φ, |w|² = 1−v_e², and with z_0 = ζ_aŵ+ζ_pŵ^⊥

(4.4)  E = M(ζ_a cos φ+ζ_p sin φ; v_e,|w|cos φ)−ζ_a|w|−γ/ρ.

For p = p_i, q = p_j, x' = p_k ({i,j,k} = {1,2,3}) elementary computation gives

 ρ² = (1−C_ij)/2, b² = (1+C_ij)/(1−C_ij), v_e = (y_i−y_j)/(2ρ), ζ_a|w| = −(y_i+y_j)/(2ρ), ζ_p = S_ij/(2ρ²|w|),
 √3⟨A_1,ŵ⟩ = [y_k−(y_i+y_j)/2−(C_ik−C_jk)(y_i−y_j)/(4ρ²)]/(ρ|w|), √3⟨A_1,ŵ^⊥⟩ = S/(2ρ²|w|).

In particular the ŵ^⊥-components of A_0 and A_1 are both ≥ 0. (If z_0 is a multiple of ŵ, the sign of ŵ^⊥ is chosen such that ⟨A_1,ŵ^⊥⟩ ≥ 0.)

## 5. The planar maximum

By definition M(κ;v_e,τ) is convex and positively homogeneous of degree 1 in (v_e,τ), even in v_e (reflection), nondecreasing in κ (D(κ) grows with κ), nondecreasing in |v_e| and in τ (r̄ > 0). For τ ≤ 0 therefore M(κ;v_e,τ) ≤ M(κ;v_e,0). Put M̂(κ,ϑ) = M(κ;sin ϑ,cos ϑ), 0 ≤ ϑ ≤ π/2; M = (v_e²+τ²)^{1/2}·M̂(κ,ϑ) with tan ϑ = |v_e|/τ, for τ ≥ 0. If ϑ_1 ≤ ϑ ≤ ϑ_2, then by convexity and homogeneity

(5.1)  M̂(κ,ϑ) ≤ max{M̂(κ,ϑ_1),M̂(κ,ϑ_2)}/cos((ϑ_2−ϑ_1)/2).

*Known:* M̂(0,ϑ) ≤ c_3 for all ϑ. This is the planar inequality in the proof of the theorem on two antipodal contact points (sheet N121, Theorem `t:anti`, for d = 3; `targets/centroid-circumcentre/constructor_A2.md`, Theorem 7, and the blind reconstruction of it): |c_μ(Q)| ≤ c_3 for every convex Q with I ⊂ Q ⊂ D(0).

**Lemma 3.** Let 0 ≤ ϑ ≤ π/2, n = (sin ϑ,cos ϑ), g_0 > ½ sin ϑ and u(x) = ⟨x,n⟩−g_0. Let X(φ) = (R sin φ, κ+R cos φ), R = √(1+κ²), |φ| ≤ φ_m = arccos(−κ/R), be the arc of ∂D(κ) from (−1,0) to (1,0). Let φ_1 be the smallest φ with 3⟨X(φ),n⟩ ≥ 4g_0+sin ϑ and φ_2 the largest φ with 3⟨X(φ),n⟩ ≥ 4g_0−sin ϑ. Let V be the integral of u·r over the convex hull of I and the arc from X(φ_1) to X(φ_2). If φ_1 does not exist or if V ≤ 0, then M̂(κ,ϑ) ≤ g_0.

*Proof.* Let Q be admissible and suppose that ∫_Qur > 0. Let U = Q∩{u ≥ 0}. We have u(−1,0) < 0. Let Q* be the set of all points of D(κ) that are not above the highest ray from (−1,0) that meets U and, if u(1,0) < 0, not above the highest ray from (1,0) that meets U (angles are measured from I). Then Q∩{u ≥ 0} ⊂ Q*, and Q*∩{u < 0} ⊂ Q: along a ray from an end point of I with a negative value of u the function u is ≥ 0 beyond a point of U, so a point of Q* with u < 0 lies in the convex hull of I and U. Hence ∫_Qur ≤ ∫_{Q*}ur. Q* is a triangle with the base I, or the convex hull Q(φ',φ'') of I and an arc of ∂D(κ). For a triangle with the apex t the integral is r_t²(u(t)−g_0)/6. If it is positive, it increases when t is moved to ∂D(κ) along the ray from 0. So ∫_Qur ≤ V(φ',φ'') := ∫_{Q(φ',φ'')}ur for some −φ_m ≤ φ' ≤ φ'' ≤ φ_m. When φ'' increases, thin triangles with the vertices (1,0), X(φ''), X(φ''+dφ) are added, and the mean of ur over such a triangle is r(u(1,0)+3u(X))/6; so ∂V/∂φ'' has the sign of 3⟨X(φ''),n⟩−4g_0+sin ϑ. In the same way −∂V/∂φ' has the sign of 3⟨X(φ'),n⟩−4g_0−sin ϑ. The sets of φ where these expressions are positive are intervals J'' ⊃ J', since ⟨X(φ),n⟩ = κ cos ϑ+R cos(φ−ϑ). If V(φ,φ) > 0, then ⟨X(φ),n⟩ > 2g_0, and 6g_0 > 4g_0+sin ϑ, so φ ∈ J'. Therefore the maximum of V, if it is positive, is not attained at φ' = φ'', and it is attained at φ' = inf J' = φ_1, φ'' = sup J'' = φ_2. ∎

V is an elementary function: by Green's formula it is the integral of (½σ² sin ϑ+(r cos ϑ−g_0)σ)r dr along the boundary.

**The table.** `code_A/make_table.py` computes in ball arithmetic (Arb, 80 bits) numbers U_ij with

(5.2)  M̂(κ_j,ϑ_i) ≤ U_ij, κ_j = (j−600)/1000, 0 ≤ j ≤ 3600, ϑ_i = i°, 0 ≤ i ≤ 90;

for each node it checks 2U_ij > sin ϑ_i and V < 0 (or that φ_1 does not exist) for g_0 = U_ij. The only exception is (κ,ϑ) = (0,0), where U = 0.597082518 ≥ c_3 by the known inequality. U_ij exceeds the true value by about 10^{−7}. The program also tabulates upper bounds for m(κ_j). Between the nodes we use the monotonicity in κ and (5.1).

**The slope inequality.**

(S)  M̂(κ,ϑ) ≤ c_3+0.7κ for 0 ≤ κ ≤ 0.15 and 0 ≤ ϑ ≤ π/2.

*Proof.* For κ ≥ 0.033, and for κ ≤ 0.033, ϑ ≥ 25°, it follows from the table (for κ_j ≤ κ ≤ κ_{j+1} the bound at κ_{j+1} is ≤ c_3+0.7κ_j; and M̂(0.033,ϑ) < c_3 for ϑ ≥ 25°). Let ϑ ≤ 25° and let V*(κ) be the number V of Lemma 3 for g_0 = c_3+0.7κ. V*(0) ≤ 0 by the known inequality. The derivatives of V with respect to φ_1, φ_2 vanish (here φ_2 < φ_m), and the boundary arc moves with the normal velocity r/R. So

 dV*/dκ = ∫_{φ_1}^{φ_2}(⟨X(φ),n⟩−g_0)r(φ)²dφ−0.7∫_Qr dσdr, Q = Q(φ_1,φ_2).

The program encloses this expression on 66×500 boxes that cover [0,0.033]×[0°,25°]; it is < −0.02 on all of them. So V* ≤ 0, and Lemma 3 gives (S). ∎

(For comparison: M̂(κ,0) ≈ c_3+0.6293κ+0.345κ².)

## 6. Proof of Lemma A

Let p, q be as in Lemma A, b = |p+q|/|p−q| ≤ 0.15, c = ⟨p,q⟩ = −(1−b²)/(1+b²), y = ⟨p,v⟩, y' = ⟨q,v⟩ ≤ cy. Put γ' = c_3ρ, ρ = |p−q|/2, and suppose ⟨g,v⟩ ≥ γ'. We use Section 4 with γ' in place of γ; so γ'/ρ = c_3.

(6.1)  ⟨z_0,w⟩ ≥ −b²|v_e|.

*Proof.* ⟨z_0,w⟩ = −(y+y')/(2ρ) and |v_e| = |y−y'|/(2ρ). If y ≥ y', then y+y' ≤ b²(y−y') is equivalent to (1−c)(y+y') ≤ (1+c)(y−y'), that is, to y' ≤ cy. If y < y', then y < 0 (otherwise y' ≤ cy ≤ 0 ≤ y), and y+y' ≤ (1+c)y ≤ 0. ∎

*b = 0.* E = M(0;v_e,|w|cos φ)−c_3 ≤ c_3((1−|w|²sin²φ)^{1/2}−1) ≤ 0, and < 0 for almost all φ if w ≠ 0; if w = 0, then E ≤ M̂(0,π/2)−c_3 < 0 (table). So (4.2) is false.

*0 < b ≤ 0.01.* By the table and (5.1), M̂(κ,ϑ) ≤ 0.5937 for κ ≤ 0.01 and 17° ≤ ϑ ≤ 90°. If |v_e| ≥ 0.3, then for |φ| < π/2 the angle ϑ in Section 5 satisfies tan ϑ ≥ 0.3/0.954, ϑ > 17°, and for |φ| ≥ π/2, M ≤ M(κ;v_e,0) = |v_e|M̂(κ,π/2) ≤ 0.5937. So E ≤ 0.5937+b²−c_3 < 0 for all φ, and W = ∅.
Let |v_e| < 0.3; so |w| > 0.9539 and |w|² ≥ 0.91. For |φ| ≥ π/2, E ≤ 0.3·0.51+b²−c_3 < 0. Let |φ| < π/2. By (S), v_e²+|w|²cos²φ = 1−|w|²sin²φ, κ ≤ ζ_a^+cos φ+ζ_p sin^+φ, ζ_p ≤ b and (6.1),

(6.2)  E ≤ −0.2716 sin²φ+0.7b sin^+φ−0.25ζ_a^++0.3b² =: E^+.

(If ζ_a ≥ 0, then 0.7ζ_a−|w|ζ_a ≤ −0.25ζ_a; if ζ_a < 0, then −ζ_a|w| ≤ b²|v_e|.) So W ⊂ {−1.052b ≤ sin φ ≤ 2.952b}, and W ≠ ∅ only if 0.25ζ_a^+ ≤ (0.4511+0.3)b², i.e. ζ_a ≤ 3.01b²; also ζ_a ≥ −0.32b². With R² = 0.69 ≥ m(0.01) and dφ ≤ 1.0005 d(sin φ) on W
 P ≤ 0.69·1.0005·(1.6067+0.2102)b³ ≤ 1.26b³.
Take A = A_0; |A_0| = b/√3. Its angle φ_A satisfies cos φ_A = ζ_a/b ∈ [−0.0032,0.0301]; so φ_A ∈ [88.2°,90.2°]. For ω* ∈ W with the angle φ* ∈ [−0.011,0.030] and 0.5 ≤ φ ≤ 1.4 the radial function of the triangle satisfies
 1/ϱ = [R sin(φ−φ*)+|A_0|sin(φ_A−φ)]/(R|A_0|sin(φ_A−φ*)) ≤ (1+|A_0|/R)/(0.998|A_0|) ≤ 1.0091/|A_0|,
so ϱ² ≥ 0.327b². There −E^+ ≥ 0.2716 sin²φ−0.7b−0.3b² ≥ 0.2716 sin²φ−0.0071, and ∫_{0.5}^{1.4}sin²φ dφ = 0.5766…, so N ≥ 0.327b²·0.150 ≥ 0.049b² > 0.0126b² ≥ P. (For φ in this range E^+ < 0, so it is outside W.) By Lemma 2, (4.2) is false.

*0.01 ≤ b ≤ 0.15.* The data are b, v_e ∈ [0,1] and α = ζ_a/b ∈ [−1,1] with α|w| ≥ −b|v_e|; ζ_p = b√(1−α²), A = A_0. `cover.cpp`, part A, covers this set by 19152 boxes and verifies in each box that W = ∅ or P < N. ∎

## 7. Lemma B

**Lemma B.** Let p_1, p_2, p_3, v and D be as in Section 3: (3.1)–(3.5) hold. Then the assumption ⟨g,v⟩ ≥ c_3D/2 is false for every convex body K ⊂ B with diameter D that contains 0, p_1, p_2, p_3.

*Proof.* The set of all (y_1,y_2,y_3,Δ_12,Δ_23) with y_1 ≥ y_2 ≥ y_3, −0.824 ≤ y_3 ≤ 0, y_2+y_3 ≤ 0, Δ_12, Δ_23 ∈ [0,π], Δ_12+Δ_23 ≥ π, (3.4) and (3.5) is covered by boxes. A box is settled in one of the following ways.

(i) It contains no point of the set.
(ii) 2c_3D ≥ 3−s for all data of the box and all D that satisfy (3.3); this contradicts (3.3).
(iii) Lemma A applies to a pair at every point of the box, since (c_3/2)|p_i−p_j| ≤ c_3D/2. The program uses three rules (b_ij = |p_i+p_j|/|p_i−p_j|):
 – b_ij ≤ 0.15 and y_j ≤ C_ijy_i on the whole box, for some ordered pair (i,j);
 – b_23 ≤ 0.15 on the whole box; then y_3 ≤ C_23y_2 holds automatically: C_23 < 0, and if y_2 < 0, then C_23y_2 > 0 ≥ y_3; if y_2 ≥ 0, then C_23y_2 ≥ −y_2 ≥ y_3 by (3.2);
 – b_ij, b_ik ≤ 0.15 on the whole box for some i. Then at each point Lemma A applies to one of the two pairs: (3.1) gives Σ_{j≠i}λ_j(p_j−C_ijp_i) = −a(v−y_ip_i), and the scalar product with v is Σ_{j≠i}λ_j(y_j−C_ijy_i) = −a(1−y_i²) ≤ 0; as λ_i < 1 (λ_i = 1 means p_i = −v, s = 1), y_j ≤ C_ijy_i for some j ≠ i.
(iv) For one of the three pairs, W = ∅ for all data of the box.
(v) For one of the three pairs and A = A_0 or A = A_1, P < N(ω*) for all ω* ∈ W and all data of the box.
In (iv) and (v), γ/ρ = c_3D/(2ρ) ≥ c_3 max{1,D_-/(2ρ)}, where D_- is the lower bound of (3.3), and Lemma 2 shows that (4.2) is false.

Boxes that are not settled are bisected. `cover.cpp`, part B, settles all boxes; see Section 9 for the numbers. ∎

## 8. End of the proof of Theorem 1

*The inequality.* The assumption |g| ≥ c_3D/2 in Section 3 leads to p_1, p_2, p_3, v, D with (3.1)–(3.5), and Lemma B gives a contradiction.

*The constant is optimal* (known; sheet N121, "Sharpness of c_d"). There are convex bodies K_ε ⊂ B(0,1) that contain (±1,0,0), so that o = 0, R = 1, diam K_ε = 2, and |g(K_ε)| → c_3 as ε → 0. ∎

## 9. The computation

*Programs* (folder `code_A/`): `planar.py` (closed form of V, ball arithmetic), `make_table.py` (table and (S); one minute), `cover.cpp` (Lemmas A and B). To repeat everything:

    python3 make_table.py                       # writes table.bin, table_log.txt
    g++ -O2 -march=native -ffp-contract=off -o cover cover.cpp
    ./cover A ; ./cover B                        # 3 seconds; about 14 minutes

*What is rigorous.* The table is certified in ball arithmetic. In `cover.cpp` the data of a box (y_i, r_i, S_ij, C_ij, ρ, b, v_e, |w|, ζ_a, ζ_p, A_0, A_1) are computed in interval arithmetic with outward rounding. The circle of directions φ is divided into cells (2° for Lemma B, cells proportional to b near φ = 0 for Lemma A). On each cell E^+ is an upper bound of (4.4): κ is replaced by its upper bound, (v_e,τ) by the larger values, and M by the table. Two bounds are used and the smaller one is taken: M ≤ (v_e²+τ²)^{1/2}M̂ at the largest v_e, τ, and M ≤ (1−|w|²sin²φ)^{1/2}·max M̂ over the range of ϑ. R² is the tabulated upper bound of m. N(ω*) is bounded from below cell by cell: for fixed φ the quantity 1/ϱ(φ) is a quotient of two affine functions of A and also of R(ω*)ω*, with a positive denominator, so its maximum over a rectangle for A and over a triangle that contains the arc cell of ω* is attained at vertices. W contains all cells with E^+ > −10^{−9}; the comparison is P(1+10^{−9})+10^{−10} < N(1−10^{−9}), and the rounding errors of these sums (fewer than 10³ terms of size ≤ 10³) are much smaller.

*Results.*

| part | boxes | settled by | result |
|---|---|---|---|
| table, (S) | 327691 nodes; 33000 boxes for (S) | | all certified; dV*/dκ < −0.0214 |
| A | 19152 | W = ∅: 6506, P < N: 4432 | Lemma A verified, 3 seconds |
| B | 19702837 (smallest side 0.0032) | outside the set: 1831421, rule (ii): 214521, Lemma A: 204047, W = ∅: 1056921, P < N: 6544509 | Lemma B verified, 14 minutes on one core |

(The remaining boxes were bisected; in part A some boxes are discarded because they violate the condition on α.) Outputs: `table_log.txt`, `cover_A_output.txt`, `cover_B_output.txt`. The file `table.bin` (md5 116fe53e7e87dbfb009892398f8639ae) is not stored; `make_table.py` writes it. As a test of the program the constant c_3/2 in the claim was replaced by a smaller one: with the factor 0.99 part A fails (it must, since the constant is sharp for b → 0), and with the factor 0.90 part B leaves boxes of side 0.01 open near the regular triangle.

*Independent checks (not used).* `sup_given_contacts.py`: the largest value of |g|/((c_3/2)D) found for D < 2 by direct optimisation of polytopes was 0.95 (thin triangles with β = 0.1; β = π minus the largest central angle), 0.84 for the regular triangle, and less for four contact points (50 random quadruples). A floating-point version of the criterion for 2.25·10⁶ random triples outside the range of Lemma A gave P/N ≤ 0.52. The coordinate formulas of Section 4 agree with vector geometry for 2000 random triples to 10^{−12}. The closed form of V agrees with Gauss quadrature to 10^{−12}, and the formula for dV*/dκ with a difference quotient. `check_ball.py` tests Lemma 1, (4.3) and f ≤ m on random polytopes; `check_planar.py` compares the table with 60000 random polygons Q (largest value of centroid functional minus bound: −4·10^{−5}).

## 10. What stays open, and why the proof stops at d = 3

* **d ≥ 5.** The constant is larger than c_d/2 (known, `targets/centroid-circumcentre-3/constructor_A.md`, Proposition 4 (iii)). There the extremal bodies have three or more contact points.
* **d = 4.** It is not known whether Δ_4 = c_4/2 = 0.34482…. The best bodies over a regular contact triangle give 0.3432 (`targets/centroid-circumcentre-3`, Section 6). Over other contact triangles the numerical values, divided by c_4/2, fall from 0.995 (regular triangle) to about 0.9 (β between 0.4 and 0.6) and rise again to 1 for β → 0 (`code_A/dimension_four.py`; only bodies that are thin around the space spanned by the triangle and one orthogonal direction; lower bounds). So c_4/2 is possible, but a proof has to separate two numbers that differ by 0.5 per cent at the regular triangle. The criterion of Section 4 has an analogue in every dimension (weight r^{d−2}, exponent 1/(d−1) in Ball's theorem), but it loses more than this: for d = 3 and the regular triangle it needs about half of the gap of 16 per cent.
* The method gives a little more for d = 3: K may be any convex body in B(0,1) that contains 0 and three points p_i as in Section 3; K need not contain other contact points.

## 11. Match with the sheet

Sheet N121, "What remains open", item (2): "The sharp bounds for the centroid and the circumcentre relative to the diameter, if d ≥ 3". Theorem 1 answers it for d = 3. The printed source (Nazarov–Ryabogin–Yaskin 2025, concluding remarks) quotes Eggleston's planar theorem and says that many natural questions of this kind are open; Theorem 1 is the analogue of Eggleston's theorem in space.

## 12. Literature and novelty

* d = 2: H. G. Eggleston, *The centroid and circumcentre of a plane convex set*, Compositio Math. 21 (1969), 125–136 (read on Numdam, 22 December 2026): the best constant is c_2/2 = 0.2139…. His proof removes the case diam K < 2R by a variation: the circumscribed disc is replaced by a smaller one, and |g−o| increases. I did not find a version of this argument in space (SKETCH.md, idea 1).
* Lemma 1 is due to K. Ball, *Logarithmically concave functions and sections of convex sets in Rⁿ*, Studia Math. 88 (1988), 69–84.
* Input from the project: the planar inequality for d = 3 (Theorem `t:anti` of the sheet), and the optimality.
* I know no result for d ≥ 3 on this pair relative to the diameter, except those of the project (search records in `targets/centroid-circumcentre-3/constructor_A.md`, Section 8).
*Verdict:* Theorem 1: NEW AS FAR AS I CAN TELL.

## 13. Where an auditor should attack

1. Section 3: that three contact points are enough (the point −av on the boundary of conv P), (3.2), and that the parameters cover degenerate triples (equal points, λ_i = 0, r_i = 0).
2. Lemma 2: the scaling argument with θ, and that R(ω) and E^+ are the same functions in P and in N.
3. (4.3): the factor 1/√3, and Lemma 1 (0 may be a boundary point of G).
4. Lemma 3: the reduction to Q*, for κ ≠ 0 (points of D(κ) with |σ| > 1) and for u(1,0) ≥ 0.
5. (S) near κ = 0: it rests on the known inequality at κ = 0 and on the sign of dV*/dκ.
6. The rules (iii), in particular the third one, and (6.1).
7. The coordinate formulas in Section 4 and their signs; the code. A second program, written independently from Sections 4–7, would be the best test.

## 14. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[centroid and circumcentre, diameter, dimension three]\label{t:diam3}
For every convex body $K\subset\R^3$ we have $|g-o|<\frac{c_3}2\,\diam K$, and the constant $\frac{c_3}2=0.29854\ldots$ is sharp.
\end{theorem}
\noindent This is the analogue in space of the theorem of Eggleston quoted in Section~\ref{sec:prev}. For $d\ge5$ the constant $c_d/2$ is too small; for $d=4$ the question is
open. The last step of the proof is a computation in interval arithmetic.

\smallskip\noindent\emph{Idea of the proof.} Let $o=0$, $R=1$, $D=\diam K$, and suppose that $|g|\ge\frac{c_3}2D$, $v=g/|g|$. There are three contact points $p_1,p_2,p_3$ such that
$-av\in\conv\{p_1,p_2,p_3\}$ for some $a\ge0$. Let $p,q$ be two of them. We integrate over the half-planes that are bounded by the line $pq$. In such a half-plane the section of $K$ lies
between the chord $[p,q]$ and an arc of a circle, and the largest possible height of its centroid can be computed; it is larger than $\frac{c_3}2D$ only in a small sector of directions $\omega$.
By a theorem of Ball \cite{Ball88} the function $f(\omega)^{1/2}$, where $f(\omega)$ is the integral of the distance from the line $pq$ over the section, is the radial function of a convex set $G$ in the
plane orthogonal to $pq$. If $|p-q|$ is scaled to $2$, then $G$ contains $\frac1{\sqrt3}$ times the projections of $o$ and of the third contact point. So $G$ cannot lie in the small sector, and the loss outside
the sector is larger than the gain inside. This is an inequality in five parameters. For pairs $p,q$ that are almost antipodal it is proved by hand; the rest is covered by finitely many boxes.
```
In "What remains open", item (2): "The sharp bounds for the centroid and the circumcentre relative to the diameter, if d ≥ 4 (for d ≥ 5 the constant is larger than c_d/2) …".
Bibliography: `\bibitem[Bal88]{Ball88} K.~Ball, \emph{Logarithmically concave functions and sections of convex sets in $\R^n$}, Studia Math. \textbf{88} (1988), no.~1, 69--84, DOI 10.4064/sm-88-1-69-84.`

## 15. Errata after the audit

(Added by the recorder on 22 December 2026, 14:45 PT. Nothing above this line was changed; the audited version has the md5 bdc951b2437c5c40af7e0ec666cbd58f. F1, F2: numbers of the fixes in `audit_hostile_A.md`.)

1. **Lemma 3, a missing hypothesis (F1).** Add to the hypotheses: *4g_0 − sin ϑ ≥ 3κ cos ϑ*. In the proof replace the sentence on the intervals J'' ⊃ J' by: "The sets of φ ∈ [−φ_m,φ_m] where these expressions are positive are {cos(φ−ϑ) > x} with x = ((4g_0 ± sin ϑ)/3 − κ cos ϑ)/R, since ⟨X(φ),n⟩ = κ cos ϑ + R cos(φ−ϑ). By hypothesis x ≥ 0, so arccos x ≤ π/2. As 0 ≤ ϑ ≤ π/2 and φ_m < π, the components of this set around ϑ ± 2π do not meet [−φ_m,φ_m]. So the sets are intervals J'' ⊃ J'."
   The hypothesis holds wherever Lemma 3 is used: at all 327691 nodes of the table x ≥ 0.285 for g_0 = U_ij (`code_audit_A/check_table.py`); in (S) and in Section S1 of the supplement 4g_0 − sin ϑ ≥ 4c_3 − 0.43 > 1.9 and 3κ ≤ 0.1.
2. **Section 9, the comparison P < N (F2).** Replace the end of the paragraph "What is rigorous" ("and the rounding errors of these sums … are much smaller") by: "The sums P and N are computed with rounding to nearest. The smallest denominator of 1/ϱ in a successful comparison is 0.0036 in part A and 0.00094 in part B. So the relative rounding errors of P and N are below 10^{−11}, and the margin 10^{−9} is sufficient." (The two numbers come from a complete rerun of both parts with an instrumented copy of `cover.cpp`.) Moreover a second program, `code_audit_A/indep.cpp` and `indep_A.cpp`, with directed rounding in every operation and without the inequality (S), settles all boxes of both parts.
3. **Section 9, number of boxes.** The 19702837 boxes of part B include the boxes that were bisected. The covering itself consists of the 9851419 settled boxes.
4. **Section 9, "Independent checks (not used)".** 0.52 is not the largest value of P/N outside the range of Lemma A: at the regular triangle with v orthogonal to its plane P/N = 0.59 (`code_audit_A/check_regular.py`).
5. **Section 5, table.** U_ij exceeds the true value by 10^{−7} at most nodes and by at most 9·10^{−6}. At the 10066 nodes with κ < 0 where J' lies to the right of the arc, φ_1 does not exist and the number V has no meaning; the bound follows from the first alternative of Lemma 3.
6. **`cover.cpp`, line 91.** The comment should cite (3.2), not (6.2). (The file was not changed.)
7. **References to the sheet.** The sheet was rewritten on the same day. Theorem `t:anti` is no longer on it; the planar inequality M̂(0,ϑ) ≤ c_3 is proved in `../centroid-circumcentre/constructor_A2.md` (proof of Theorem 7), and for d = 3 again in Section S1 of the supplement. The bodies of Section 8 are the bodies E5 of the sheet. Theorem 1 is Theorem B (e) of the sheet; the text proposed in Section 14 was not used word for word.
