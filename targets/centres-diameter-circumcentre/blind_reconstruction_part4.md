Curated by Paata Ivanisvili

# Blind reconstruction: N121, Part 4 (centroid and circumcentre against the diameter, R^4)

Start time: Wed Dec 30 11:42:27 AM PST 2026
Read: briefs/CHECK_BRIEF.md, blind_inputs/n121_part4_blind_statements.md (md5 cb520325). Not opened: targets/centres-*, n121_part4_audit_*, integration/n121*.

| statement | verdict | level |
|---|---|---|
| 1. at most three contact points: |g−o| < (c_4/2)diam K | PROVED (computer-assisted: complete covering in interval arithmetic; almost degenerate triangles by a separate lemma) | 1 |
| 2. reduction to the half ball of R^3 with the density x_3 | PROVED | 1 |
| 3. chord below the centre | PROVED (even for angles ≤ 72°; and ≤ 82° with tilt ≤ 0.43) | 1 |
| 4. grouping | PROVED | 1 |
| 5. affine map, from five to four contact points | PROVED (the images Ap_j lie in B, in general not on the sphere, see Section 4) | 1 |

**Notation.** o = 0, R = 1, B the closed unit ball of R^4. K ⊂ B convex with interior points, g its centroid, v a unit vector. c_4 = 0.689641…: |g| < c_4 for all such K with 0 ∈ conv(K∩∂B) (known). D = max|p_i−p_j| for the contact points used; diam K ≥ D.

## 1. Statement 2 (reduction)

Let p_1, p_2, p_3 ∈ K∩∂B span the plane E ∋ 0. Write x = (x_E,y), y ∈ E^⊥ = R². For a unit vector ω ∈ E^⊥ let S_ω = {(x_E,r) : r ≥ 0, x_E+rω ∈ K}. S_ω is a convex subset of the half ball H = {x ∈ R³ : |x| ≤ 1, x_3 ≥ 0} and contains p_1, p_2, p_3 (r = 0). In polar coordinates of E^⊥
 ∫_K f(x_E,|y|)dx = ∫_{S^1}∫_{S_ω}f(x_E,r) r dr dx_E dω.
Let v = v_E+v_⊥, ν = (v_E,|v_⊥|), |ν| = 1. Then ⟨v,x⟩ ≤ ⟨v_E,x_E⟩+|v_⊥||y| = ⟨ν,(x_E,|y|)⟩, so
 ⟨g,v⟩ ≤ ∫_{S^1}m(ω)M(ω)dω/∫_{S^1}m(ω)dω ≤ sup_ωM(ω), M(ω) = mean of ⟨ν,·⟩ over S_ω for the density x_3, m(ω) = ∫_{S_ω}x_3dx,
where only the ω with m(ω) > 0 count (they have positive measure, because K has interior points). ∎

## 2. Statement 4 (grouping)

Let 0 = Σλ_jp_j, λ_j > 0, |p_j| = 1; I_1, …, I_k the groups, Λ_i = Σ_{I_i}λ_j, r_i = Λ_i^{−1}Σ_{I_i}λ_jp_j. For i ≠ l the weights λ_jλ_m/(Λ_iΛ_l) on I_i×I_l have the sum 1, and
 Σ_{j∈I_i,m∈I_l}(λ_jλ_m/(Λ_iΛ_l))|p_j−p_m|² = 2−2⟨r_i,r_l⟩.
So max|p_j−p_m|² ≥ 2−2⟨r_i,r_l⟩, and (diam K)² ≥ 2−2⟨r_i,r_l⟩. (The condition Σλ_jp_j = 0 is not needed for this inequality; with it Σ_iΛ_ir_i = 0.) ∎

## 3. Statement 1: the relaxations

**3.0 What has to be shown.** If o is in the hull of two contact points, they are antipodal, diam K = 2 and |g| < c_4 is the claim. So let 0 ∈ T = conv{p_1,p_2,p_3}, a non-degenerate triangle in E, and D = max|p_i−p_j| < 2 or T a right triangle (D = 2, again |g| < c_4 suffices). By Section 1 it is enough to show, with λ = (c_4/2)D,
 (1) M(T,ν) := sup{mean of ⟨ν,·⟩ over S for the density x_3 : S convex, T ⊂ S ⊂ H, |S| > 0} < λ for all unit vectors ν with ν_3 ≥ 0.
*Normal form.* p_1p_2 is a longest side: p_1 = e(−ξ), p_2 = e(π+ξ), p_3 = e(β), e(t) = (cos t,sin t), 0 ≤ ξ ≤ π/6, 3ξ ≤ β ≤ π/2 (reflection), D = 2cos ξ.

**3.1 Monotonicity and convexity.** (a) If T_0 ⊂ T, then M(T,ν) ≤ M(T_0,ν) (T_0 any triangle in E∩B; the definition is the same). (b) ν ↦ M(T_0,ν) is a supremum of linear functions. So if M(T_0,ν_i) ≤ M_i for finitely many ν_i, then all centroids of admissible S lie in the polytope {x : ⟨x,ν_i⟩ ≤ M_i}, and for ν = Σα_iν_i, α_i ≥ 0, M(T_0,ν) ≤ Σα_iM_i.

**3.2 Down-sets.** Let T_0 = conv{q_1,q_2,q_3}, d_i(x) the distance of the projection x_E from the line of the side opposite to q_i (positive on the side of T_0), h_i = d_i(q_i), and for x_3 > 0 let θ_i(x) ∈ (0,π), cot θ_i(x) = d_i(x)/x_3. *For y_3, z_3 > 0: z ∈ conv(T_0∪{y}) if and only if θ_i(z) ≤ θ_i(y) for i = 1, 2, 3.* Proof: with the barycentric coordinates β_i = d_i/h_i, Σβ_i = 1; z = Σa_iq_i+a_0y with a ≥ 0, Σa = 1 means a_0 = z_3/y_3 and a_i = β_i(z)−a_0β_i(y) ≥ 0, i.e. β_i(z)/z_3 ≥ β_i(y)/y_3; summation over i gives z_3 ≤ y_3. ∎
So every admissible S (more generally every set that is star-shaped with respect to q_1, q_2, q_3) is a down-set in the coordinates (θ_1,θ_2,θ_3).

**3.3 Flow bound.** Let f = ⟨ν,x⟩−λ'. With D_i = the oriented area form of the side opposite to q_i (Σ_iD_i = Δ := 2|T_0|), C_i = D_i/x_3 (a decreasing function of θ_i), σ = ΣC_i: x = (ΣC_iq_i,Δ)/σ, dx = Δ²σ^{−4}dC, so f x_3dx = Δ³fσ^{−5}dC. Divide (0,π)³ by finitely many lines in θ_i into boxes Q = (j_1,j_2,j_3). In every line interval use a parameter t_i ∈ [0,1], increasing in θ_i, with |dC_i/dt_i| = const·e^{β_iC_i} (β_i ≥ 0 at our disposal). For a down-set S let a_Q ∈ [0,1] be the measure of S∩Q in the parameters t. Then a_{Q−e_i} ≥ a_Q. Let u(Q) ≥ ∫_{Q∩H}f⁺x_3dx, 0 ≤ l(Q) ≤ ∫_{Q∩H}f⁻x_3dx. The density of f x_3dx with respect to dt has the sign of f, and its derivative in t_i has the sign of
 G_i = μ_i+f(6−σβ_i), μ_i = λ'−⟨ν,q_i⟩
(because f = (ν_3Δ−ΣC_jμ_j)/σ and C_i decreases in t_i: ∂_{t_i}(fσ^{−5}e^{β_iC_i}) = |dC_i/dt_i|σ^{−6}e^{β_iC_i}(μ_i+6f−fσβ_i)).
(a) If G_i ≥ 0 on Q∩{f > 0} for i = 1, 2, 3 and Q ⊂ H, then the density of f⁺ is nondecreasing, 1_S is nonincreasing in every t_i, and the correlation inequality for monotone functions on [0,1]³ (Chebyshev, Harris) gives ∫_{S∩Q}f⁺x_3 ≤ a_Qu(Q). (b) If G_i ≥ 0 on Q∩{f < 0} for i = 1, 2, 3, then the density of f⁻1_H is nonincreasing (Q∩H is a down-set), and ∫_{S∩Q}f⁻x_3 ≥ a_Ql(Q). (c) If this is known only for i ∉ I, use it on the slices t_I = const: ∫_{S∩Q}f⁺x_3 ≤ a_{Q−e_I}u(Q), ∫_{S∩Q}f⁻x_3 ≥ a_{Q+e_I}l(Q), e_I = Σ_{i∈I}e_i. For f⁺ on boxes that meet the sphere: I = {1,2,3}.
So ∫_Sfx_3dx ≤ Σ_Qa_Qw_Q, where w collects u(Q) at Q−e_I and −l(Q) at Q+e_I. A nonincreasing array a is a mean of indicators of down-sets of indices. *Hence: if the supplies w⁺ can be sent along edges that lower one index by 1 and absorbed by the capacities w⁻, then ∫_Sfx_3dx ≤ 0 for every down-set S, i.e. M(T_0,ν) ≤ λ'.* With integer data (rounded to the safe side) a maximal flow algorithm decides this exactly. (With I = {1,2,3} for all boxes the loss is of first order in the mesh; with (a), (b) the bound for S is as good as the maximum over unions of boxes, except for the boxes at the sphere. Without this the neighbourhood of the equilateral triangle was not reachable.)
*The integrals* (`clos.h`). A box is the image of a cube under a projective map: a hexahedron with plane faces, divided into 6 tetrahedra; ∫x_3, ∫x_ix_3 are computed exactly (intervals). Boxes that meet the sphere are divided further and replaced from outside by the tangent half space at the middle direction w, from inside by {⟨w,x⟩ ≤ (1−ϱ²)^{1/2}}, ϱ = largest distance of the vertices from the line Rw. Boxes that meet the plane {f = 0} are cut exactly along this plane; if they also meet the sphere, u is a sum of (upper bound of f)·(outer mass) over the parts of a subdivision.
*The part near E.* All points outside of the finite grid and all boxes with an index 0 lie in {x_3 ≤ z}, z known; they get the capacity 0. If f can be positive for x_3 ≤ 3z, choose z_P ≥ 1.5z: S∩{x_3 ≤ z_P} is star-shaped with respect to the vertex q of T_0 with the smallest ⟨ν,q⟩; on a complete ray from q the density is t³dt, f = A+Bt with A = ⟨ν,q⟩−λ' < 0, A+B ≤ |ν_E|+ν_3z_P−λ', so the positive part of the ray is at most ϱ* times the negative part, ϱ* computed from the extreme B. If ϱ* < 1, delete the supplies in {x_3 ≤ z_P} and multiply the capacities of the boxes that meet this layer by 1−ϱ*.

**3.4 Chord bound.** Let q, q' be two of the q_i, ℓ their line, e = dist(0,ℓ), n the unit vector in E orthogonal to ℓ pointing from ℓ to 0, u the direction of ℓ. In the half plane through ℓ with the direction cos ψ n+sin ψ e_3 use the coordinates (s,r) (r = distance from ℓ, s = 0 at the foot of 0). There x_3dx = r²sin ψ drdsdψ, the section of B is s²+r² ≤ 1−e²+2re cos ψ, and ⟨ν,x⟩ = −eν_n+ν_us+η(ψ)r, η(ψ) = ν_ncos ψ+ν_3sin ψ. Hence M(T_0,ν) ≤ max_ψ of the maximal mean over planar convex sets L ∋ q, q' for the density r². The section increases with cos ψ, ⟨ν,x⟩ increases with η. On a small interval of ψ the largest section and the largest η (≥ 0) are used, and Lemma P (Section 5.2) reduces the supremum to one set L*, whose integral is bounded from above by the circumscribed polygon (`chord.h`; intervals).

**3.5 Pencil flow bound (for thin T).** Let T_0 = conv{a,b,b'}, a = (S_2,W_2), b = (S_B,W_2−b_1), b' = (S_B,W_2+b_3), S_2 < S_B, b_1, b_3 ≥ 0, h = S_B−S_2. Slices w = W_2+cr, r = x_3, c ∈ R: here x_3dx = r²dsdrdc. Put c_A = (s−S_2)/r, c_B = (S_B−s)/r. If z = a_0y+Σa_iq_i (a_i ≥ 0, sum 1), then z has the parameters c_A(y)+h(κ_1+κ_3), c_B(y)+κ_2, c(y)+b_3κ_3−b_1κ_1 with arbitrary κ_i ≥ 0. So every slice S_c is a down-set (c_A, c_B may be increased), and S_{c+t} ⊃ {(c_A+th/b_3,c_B) : (c_A,c_B) ∈ S_c}, S_{c−t} ⊃ {(c_A+th/b_1,c_B) : …} for t > 0. Take lattice slices c_k = c_0+kΔ, 0 ≤ k < K, and boxes in (c_A,c_B). If a down-set meets the box (k;j,l), it contains the box (k;j−1,l−1). Network: supplies from (k;j,l) enter at (k;j−1,l−1); edges lower j or l, or go to the slices k±1 (1 ≤ k, k±1 ≤ K−2) with the shift hΔ/b_3, hΔ/b_1 of c_A. Let F_k be the part in slice k of a flow for the lattice slices with the supplies S_k and the capacities l_k. For t ∈ [0,1] the flow (1−t)F_k+tF_{k+1}, k = 0, …, K−2, is a flow for the slices c_k+tΔ, if (1−t)S_k+tS_{k+1} ≥ u(c_k+tΔ) and (1−t)l_k+tl_{k+1} ≤ l(c_k+tΔ) for every box. *Boxes inside of B:* f is linear in c, so ∫f⁺ is convex in c (S_k = u(c_k) suffices), and ∫f⁻ is linear if f < 0 on the box for c ∈ [c_{k−1},c_{k+1}]; otherwise l_k = the smallest value over this interval. *Boxes that meet the sphere:* l_k = lower bound for all c ∈ [c_{k−1},c_{k+1}]; S_k is chosen such that on each interval [c_k,c_{k+1}] either both S_k and S_{k+1} are ≥ sup u, or S_k ≥ u_k+e, S_{k+1} ≥ u_{k+1}+e, where u_k ≥ u(c_k) and e ≥ sup(u−linear interpolation of the u_k), computed over quarters of the interval. So for every t all slices c_k+tΔ together have ∫f ≤ 0. The slices c < c_0 and c > c_{K−1} have ∫f ≤ 0 by the chord bound for the segment from a to (S_B,W_2) ∈ T_0. The parts r ≤ z of the slices (outside of the grid, index 0) have ∫f ≤ 0 by Lemma P (i): there ⟨ν,x⟩ ≤ (5/4)λ'−⟨ν,q⟩/4, q the end point with the smaller value. (`pen.h`)

*First values (rigorous upper bounds for M(T,e_3); target (c_4/2)D):* (ξ,β) = (0,0.2): 0.675 < 0.689; (0.02,0.1): 0.679 < 0.689; (0.1,0.35): 0.663 < 0.686; (0.25,0.8): 0.620 < 0.668; (0.48,1.5): 0.601 < 0.611; equilateral: 0.5957 < 0.5972 (86³ boxes; the supremum over all star-shaped down-sets is ≥ 0.5952, over convex sets ≥ 0.5945: here the statement is almost sharp).

**3.6 The covering.** Parameters a_1 = 2ξ, a_3 = β−ξ; the domain of 3.0 is 0 ≤ a_1 ≤ a_3 ≤ π/2−a_1/2 (3ξ ≤ β ≤ π/2), λ(T) = c_4cos(a_1/2). *A cell* [x_1,y_1]×[x_3,y_3] of (a_1,a_3):
– *Inner triangle.* In the frame p_2 = e(π+ω), p_1 = e(ω−a_1), p_3 = e(ω+a_3) the sides p_2p_1, p_2p_3 have the directions ω−a_1/2, ω+a_3/2. T_0 has the vertex p_2, the directions ω−x_1/2, ω+x_3/2 and a vertical third side with the abscissa min(cos(ω−a_1),cos(ω+a_3)) over the cell; so T_0 ⊂ T for all T of the cell, and M(T,ν) ≤ M(T_0,ν) (checked with intervals).
– *Directions.* The nodes ν_i are the normalised integer points of the faces of an octahedron (upper half), given in the frame of 3.0; the rotation to the frame of T_0 varies by at most (y_1−x_1)/4, which costs at most |ν_E|(y_1−x_1)/4. For each node numbers r_i ≥ sup_{T∈cell}M(T,ν_i)/λ(T) are computed: by the chord bound for p_1p_2 itself (ξ in small intervals), by the chord bounds for the sides of T_0 (denominator c_4cos(y_1/2)), and by the flow bounds for T_0 (3.5 if x_1+y_1+x_3+y_3 ≤ 1.5, otherwise 3.3). For x_1 > .93 the chord bounds of all three sides of T are used exactly (in small subcells of (a_1,a_3)).
– *Test.* For a spherical triangle ν_1,ν_2,ν_3 let ⟨z,ν_i⟩ = r_i. By 3.1(b) all centroids x satisfy ⟨x,ν⟩ ≤ λ(T)⟨z,ν⟩ for ν in the cone of ν_1,ν_2,ν_3; the triangle is accepted if max⟨z,ν⟩ over the unit vectors of this cone is < 1−10^{−6}; otherwise finer grids are used and the triangle is divided into 4; a new node also gets the bound that follows by interpolation from the ends of its edge. Near the equilateral triangle the flow bound is good for tilts ≤ 55°, the chord bound for tilts ≥ 60°; nodes between them get the bound by interpolation (convexity in ν) between one direction with a smaller and two directions with a larger tilt. A cell that fails is divided.
– For cells with y_1 ≤ .04 the triangles in the convex cone {φ ≤ 82°} are left to 5.5 (ξ ≤ .02).
The program is `cover.cpp`; a_3 ≤ .1 is Lemma D (Section 6), so the computation starts at a_3 ≥ .1.

**3.7 Near the equilateral triangle.** Let a_1 = π/3−2s, a_3 = π/3−δ; the domain is s ≥ 0, −s ≤ δ ≤ 2s. The arcs are 2π/3+2s (p_1p_2), 2π/3+δ (p_2p_3), 2π/3−2s−δ (p_1p_3). Let T_* be the equilateral triangle in the unit circle. *T contains a rotated copy of ϱT_*, if* (δ⁺ = max(δ,0))
 ϱ ≤ min{cos(60°+s)/cos(60°−δ⁺/2), cos(60°+δ⁺/2)/cos(60°−s)}.
Proof: rotate T_* such that its side normals differ from those of T by δ⁺/2, s+δ/2−δ⁺/2, |δ/2−δ⁺/2|; a side of T with the arc A has the distance cos(A/2) from 0, and the largest value of ⟨N,·⟩ on ϱT_* is ϱcos(60°−ω), if N and the nearest normal of T_* have the angle ω ≤ 60°. For δ ≥ 0 this gives the two quotients and, for the side p_1p_3, cos(60°−s−δ/2)/cos 60° ≥ 1; for δ < 0 the three quotients are not smaller (|δ| ≤ s). ∎
M(ϱT_*,ν) is invariant under the symmetries of T_*, so ν in a sector of 60° suffices, and one computation for ϱ = ϱ(s_1) with the target c_4cos(π/6−s_0) proves (1) for all T with s ∈ [s_0,s_1] (all δ: mode `sym`; δ ≤ s: mode `sym1`). Triangles with a_1 ≤ a_3 ≤ π/6+a_1/2 (s ≤ δ ≤ 2s) are covered by cells x ≤ a_1 ≤ y_1, x ≤ a_3 ≤ y_3 with the same lower end x (mode `dia`): here T_0 is symmetric with respect to the axis through p_2 and 0, the reflection exchanges a_1 and a_3, and so it is enough to treat all T with a_1, a_3 ∈ [x,y_3], min(a_1,a_3) ≤ y_1, for the ν on one side of this axis (λ(T) = c_4cos(min(a_1,a_3)/2) ≥ c_4cos(y_1/2)).

**3.8 Results of the computation.**
(R1) a_1 ≤ .89, a_3 ≥ .1 (`cover 0.1 0 0.89`): 324 cells, 32002 directions, 10853 flow tests: all cells accepted (`cover_main.out`).
(R2) .89 ≤ a_1 ≤ .945 (`cover 0.1 0.89 0.945`): 15 cells, 2901 directions, 3355 flow tests: all cells accepted (`cover_col2.out`). (`covercheck.py`: the accepted cells of (R1), (R2) cover the domain.)
(R3) a_1 ≥ 1.0352 (s ≤ .006), all a_3: 4 steps of mode `sym`. (R4) 1.0021 ≤ a_1 ≤ 1.0352 (.006 ≤ s ≤ .0226), a_3 ≥ π/6+a_1/2 (δ ≤ s): 4 steps of mode `sym1`. (R5) .945 ≤ a_1 ≤ 1.0352, a_1 ≤ a_3 ≤ π/6+a_1/2: 3 cells of mode `dia`, [x,y_1] = [.945,.985], [.985,1.015], [1.015,1.0352], y_3 = 1.0165, 1.0312, 1.0413 (≥ π/6+y_1/2). (R6) the rest: 5 cells, [.945,.985]×[1.0165,1.0984] (3 cells), [.985,1.0021]×[1.0312,1.0784] (2 cells); 1.0984 ≥ π/2−.945/2, 1.0784 ≥ π/2−.985/2. All accepted (3434 directions, 7881 flow tests, `cover_eq.out`).
(R1)–(R6) cover the domain a_3 ≥ .1 of 3.6. With Lemma D (a_3 ≤ .1) this proves (1), in the form "the mean of ⟨ν,·⟩ over every admissible S is < λ(T)", for all T of 3.0 and all ν. So |g−o| < c_4cos(a_1/2) = (c_4/2)max|p_i−p_j| ≤ (c_4/2)diam K, if o is in the hull of at most three contact points: **Statement 1 is proved**, the almost degenerate triangles included. ∎ (Running time on one core: about 85 min for (R1)–(R6).)
*Checks of the programs.* The sums of u(Q), l(Q) enclose the exact integrals of f^± x_3 over H (difference ≤ .7 %, right sign). Sums over unions of boxes (lower bounds for the supremum) stay below the flow bounds. The planar routine refuses .68964 and accepts .68965 for c_4. With the wrong constants .6855 instead of .68964 the program refuses the equilateral step (as it must: explicit convex sets give .5945 > .6855cos 30°) and the cell [.04,.0475]×[.1,.115]. The final program reproduces the numbers of the main log on test cells.

## 4. Statement 5 (from five to four contact points)

Let 0 ∈ conv{p_1,…,p_5}, p_j ∈ K∩∂B, g = γv, γ > 0, |v| = 1, and let −av (a ≥ 0) be the lowest point of P = conv{p_j} on the line Rv, a = max{t ≥ 0 : −tv ∈ P} < 1. (If a = 0, take the identity.) Put
 A(tv+y) = ((t+a)/(1+a))v+y/√(1+a), y ⊥ v.
(i) *A(B) ⊂ B:* for t²+|y|² ≤ 1, with |y|² = |x|²−t²,
 1−|Ax|² = 1−(t+a)²/(1+a)²−(|x|²−t²)/(1+a) = (1−|x|²)/(1+a)+a(1−t)²/(1+a)² ≥ 0
(the numerator over (1+a)²: (1+a)²−(t+a)²−(1+a)(1−t²) = a(1−t)²). (ii) A(−av) = 0, Av = v. (iii) A is affine, so the centroid of A(K) is Ag = ((γ+a)/(1+a))v, and (γ+a)/(1+a)−γ = a(1−γ)/(1+a) ≥ 0, > 0 for a > 0. (iv) The linear part of A has the eigenvalues 1/(1+a), 1/√(1+a) ≤ 1, so A does not increase distances and diam A(K) ≤ (1+a)^{−1/2}diam K. (v) −av is not an interior point of P (extremality of a), so it lies on the boundary of P, i.e. in the hull of at most four of the p_j (Carathéodory in a supporting hyperplane; if P has empty interior, this holds for all points of P). So 0 = A(−av) ∈ conv of at most four points Ap_j ∈ A(K) ⊂ B. ∎

*What follows, and a remark on the wording.* |Ap_j|² = 1−a(1−⟨p_j,v⟩)²/(1+a)², so for a > 0 the points Ap_j are in general **not** on the sphere: A(K) has 0 in the hull of at most four of its points, but they are not contact points. So the case of five contact points follows from every bound for sup|g|/diam K (or for |g| alone) that is proved for all convex K ⊂ B with 0 in the hull of at most four points **of K** (this is what the arguments with flags or half planes through the points use); it does not follow from a statement in whose proof |p_j| = 1 is needed. With the bound |g| < θ·diam K for these K: |g(K)| ≤ |g(AK)| < θ·diam A(K) ≤ θ(1+a)^{−1/2}diam K.

## 5. Statement 3 (chord below the centre)

**5.1 The planar problem.** Let p, q be contact points, |p−q| = 2cos ξ, 0 < ξ < π/2, u = (p−q)/|p−q|, n = −(p+q)/|p+q|, m = (p+q)/2 = −sin ξ n. Write v = au+v_⊥, V = |v_⊥| = √(1−a²), φ = angle(v_⊥,n) (if V = 0, then ⟨g,v⟩ is treated by 5.3 with η = 0). The points of K are x = m+su+rω, ω ∈ S² ⊂ u^⊥, r ≥ 0, dx = r²drdsdω; for fixed ω the section L_ω = {(s,r)} is convex and contains [−cos ξ,cos ξ]×{0}. With ψ = angle(ω,n): |x|² = sin²ξ−2r sin ξ cos ψ+s²+r², so s²+r² ≤ cos²ξ+2r sin ξ cos ψ on L_ω, and ⟨v,x⟩ = −V sin ξ cos φ+as+r⟨ω,v_⊥⟩, ⟨ω,v_⊥⟩ ≤ V cos(ψ−φ) (triangle inequality on S²). After division by cos ξ, with x := tan ξ:
 (2) ⟨g,v⟩/cos ξ ≤ sup_{0≤ψ≤π}Λ(x cos ψ,a,V cos(ψ−φ))−xV cos φ,
where Λ(ε,a,η) is the supremum of the means of ℓ = as+ηr for the density r² over all convex L with interior points, [−1,1]×{0} ⊂ L ⊂ D_ε := {r ≥ 0, s²+r² ≤ 1+2εr}. Λ is nondecreasing in ε and in η, and sublinear in (a,η).
 (3) Λ(0,a,η) ≤ c_4√(a²+η²) for η ≥ 0. *Proof.* For L ⊂ D_0 and small δ > 0 let K_δ = {su+y : y ∈ u^⊥, angle(y,ω_0) ≤ δ, (s,⟨y,ω_0⟩/cos δ) ∈ L}. K_δ is convex, contains ±u, and |y| ≤ ⟨y,ω_0⟩/cos δ, so K_δ ⊂ B. By the known bound the mean of ⟨au+ηω_0,·⟩ over K_δ is < c_4√(a²+η²); for δ → 0 it tends to the mean of ℓ over L. ∎

**5.2 Lemma P (the planar maximisers).** Let 𝔻 = {r ≥ 0, s²+(r−k)² ≤ ϱ²} contain the points q = (s_q,0), p = (s_p,0), s_q < s_p, let ℓ = as+ηr, η ≥ 0, c_0 ∈ R, f = ℓ−c_0, Φ(L) = ∫_Lf r²drds. Put g_q = (5/4)c_0−ℓ(q)/4, g_p = (5/4)c_0−ℓ(p)/4. Assume min(ℓ(p),ℓ(q)) ≤ c_0 and
 (4) .2ℓ(p)+.05ℓ(q) ≤ .25c_0, .2ℓ(q)+.05ℓ(p) ≤ .25c_0.
If max_𝔻ℓ ≤ g_q or ≤ g_p, then Φ(L) ≤ 0 for every convex L with q, p ∈ L ⊂ 𝔻. Otherwise max(0,sup_LΦ(L)) = max(0,Φ(L*)), L* = conv({q,p}∪arc[Y_1,Y_2]), where arc[Y_1,Y_2] is the arc of the circle s²+(r−k)² = ϱ², r ≥ 0, around the maximum point Y_0 of ℓ, from Y_1 (on the side of q) to Y_2 (on the side of p), and ℓ ≥ g_q between Y_1 and Y_0, ℓ ≥ g_p between Y_0 and Y_2, with equality at the ends or the end lies on r = 0.
*Proof.* (i) On the ray from q to a point Y the density is const·t³dt, and ∫_0^1(ℓ(q)−c_0+t(ℓ(Y)−ℓ(q)))t³dt = (ℓ(Y)−g_q)/5. L is star-shaped with respect to q and p; this gives the first claim and shows that Φ(conv({q,p}∪arc[Y_1,Y_2])) = G_1(Y_1)+G_2(Y_2), where the derivative of G_1 (when Y_1 moves away from Y_2) has the sign of ℓ(Y_1)−g_q, and that of G_2 the sign of ℓ(Y_2)−g_p.
(ii) Let Φ(L) > 0, C = L∩{f > 0}, let A, A' be the suprema over C of the angles at q and at p (between the chord and the ray to the point), Q the set of the points of 𝔻 with angles ≤ A, ≤ A'. Then C ⊂ Q, so f ≤ 0 on L∖Q. If z ∈ Q, f(z) ≤ 0, then z ∈ L (up to a null set): say ℓ(q) ≤ c_0. The extreme rays (from q with the angle A, from p with the angle A') contain points y, y' of the closure of C; the segments [q,y] and (if ℓ(p) ≤ c_0) [p,y'] cross {f = 0} in points of L. If ℓ(p) ≤ c_0 also, the crossing point of the two extreme rays has f > 0 (it lies behind y on the ray from q, and f increases on this ray), and Q∩{f ≤ 0} is the quadrangle with the vertices q, p and the two crossing points with {f = 0}; if ℓ(p) > c_0, then f increases along every ray from q with an angle in [0,A], and Q∩{f ≤ 0} is contained in the triangle spanned by q and the points of {f = 0} on the chord and on the ray with the angle A. In both cases Q∩{f ≤ 0} ⊂ L. So Φ(L) ≤ Φ(Q).
(iii) Q is a triangle (q,p,W) or conv({q,p}∪arc[Y_1,Y_2]). The mean of ℓ over a triangle (q,p,W) is .2(ℓ(p)+ℓ(q))+.6ℓ(W) (density ∝ squared barycentric coordinate of W); since η ≥ 0, W can be replaced by a point Y of the arc with ℓ(Y) ≥ ℓ(W): this is the case Y_1 = Y_2. By (i), either Φ(Q) ≤ Φ(L*), or Q can be replaced, without decreasing Φ, by a triangle with ℓ(Y) ≤ g_q or ℓ(Y) ≤ g_p, and then its mean is ≤ c_0 by (4). ∎

**5.3 (F1).** *Λ(0,a,√(1−a²)) ≤ 0.689641−0.1a² for .07 ≤ |a| ≤ .5, and ≤ 0.689641−0.085a² for .5 ≤ |a| ≤ 1.* Computed with interval arithmetic (`f1.cpp`, 160 intervals): by sublinearity it suffices to bound Λ at the nodes a_i = sin α_i by cos(δ/2) times the smallest claimed value on the neighbouring intervals (δ = distance of the nodes); at a node Lemma P is used: exit points on the circle, integral over the polygon circumscribed to L*, all roundings outward, reserve for the rounding of the exit angles.

**5.4 Lemma C.** *Let 0 < ξ ≤ .02 and either (C1) φ ≤ 82°, |a| ≤ .43, or (C2) φ ≤ 72°, |a| ≤ .1. Then ⟨g,v⟩ < c_4cos ξ.* (C2) contains Statement 3 (if "tilt" is an angle, |a| = sin(tilt) ≤ .1).
*Proof.* Let a ≥ 0 (reflection s → −s), z = cos φ, c* = c_4+xVz. By (2) it suffices that Λ(ε,a,η) < c* for all ψ, ε = x cos ψ, η = V cos(ψ−φ) (then ⟨g,v⟩/cos ξ is a mean over ω of numbers < c_4). Assume Λ(ε,a,η) ≥ c* for some ψ.
(i) η ≥ 0, since otherwise ℓ ≤ a < c_4 on L. For every c_0 ∈ [c_4,c*) there is an L with Φ(L) > 0. (4) holds (ℓ(q), ℓ(p) = ∓a, .25a ≤ .25c_0), so Φ(L*) > 0, and all points Y of the arc have ℓ(Y) ≥ (5/4)c_4−a/4 (> a, so no end lies on r = 0).
(ii) *Heights.* For Y = (s,r) ∈ D_ε: ℓ(Y) ≤ m_a(r) := a√(1+2xr−r²)+r√(1−a²), which is increasing for r ≤ √(1−a²). So r ≥ h_1 on the arc for each h_1 ≤ √(1−a²) with m_a(h_1) < (5/4)c_4−a/4; such an h_1 also serves for all smaller a. For a ≤ .1: h_1 = .77 (.1·.6618+.77 = .8362 < .8370).
(iii) *Compression.* Put t = 2ε⁺/h_1, (1+μ)^{−2} = 1−t. On the arc s²+r²(1−t) ≤ 1+2εr−tr² ≤ 1. So (s,r) ↦ (s,r/(1+μ)) maps L* onto a convex set in the unit half disc D_0 that contains [−1,1], the density is only multiplied by a constant, and c_0 < mean_{L*}ℓ ≤ Λ(0,a,η(1+μ)).
(iv) Let N² = a²+η²(1+μ)². N > 1, since otherwise (3) gives c_0 < c_4. With y = |sin(ψ−φ)|: cos ψ ≤ z+y, η² = V²(1−y²), so with A = 2x/h_1: t ≤ A(z+y) and N² = 1+V²(t−y²)/(1−t). N > 1 gives y² < A(z+y), y < y_0 := (A+√(A²+4Az))/2, t < A(z+y_0) =: 1−1/κ, and
 N ≤ 1+(V²κ/2)(Az+Ay−y²) ≤ N_0 := 1+(V²κ/2)(Az+A²/4).
(v) (3) and (F1) (for the direction (a,η(1+μ))/N) give Λ(0,a,η(1+μ)) ≤ c_4N_0−G with G = .1a²/N_0 if .07 ≤ a/N_0 and a ≤ .5, G = 0 otherwise. Letting c_0 → c*: xVz+G ≤ c_4(N_0−1), i.e.
 (6) z+G/(xV) ≤ (c_4Vκ/h_1)(z+x/(2h_1)).
(C2): x ≤ .02001, h_1 = .77, z ≤ 1: A ≤ .05198, y_0 ≤ .2555, κ ≤ 1.0699, so the right side is ≤ .9583(z+.0130) < z for z ≥ .30 = cos 72.5…°: contradiction to (6). (C1): `lemc.py` checks on cells in (a,z) (monotone bounds) that (6) is false for a ≤ .43, z ≥ cos 82°; smallest difference of the two sides .0066 (at a = .07, z = cos 82°, h_1 = .798). ∎

**5.5 Supplement for all tilts.** *For 0 < ξ ≤ .02, φ ≤ 82° and every a: ⟨g,v⟩ < c_4cos ξ.* For |a| ≤ .43 this is (C1). For |a| ≥ .43, φ ≤ 90°, (2) and the monotonicity give ⟨g,v⟩/cos ξ ≤ Λ(.0200027,a,V) ≤ .6896 (**(F3)**, interval computation at nodes as for (F1), `thin.cpp`).

## 6. Almost degenerate triangles: a_1 ≤ a_3 ≤ 0.1

Normal form of 3.0, a_1 = 2ξ, a_3 = β−ξ (so the central angles are π−a_1 for p_1p_2, π−a_3 for p_2p_3, a_1+a_3 for p_1p_3). **Lemma D.** *Let 0 < a_1 ≤ a_3 ≤ .1, ν a unit vector, ν_3 ≥ 0. Then every convex S, T ⊂ S ⊂ H with interior points has mean ⟨ν,·⟩ < λ = c_4cos(a_1/2).* (a_1 = 0: p_1 = −p_2, λ = c_4, known.) Here λ ≥ .68877.

**6.1 The chord through the centre.** Use the axis u' = −p_2 and the normal n' ∈ E, ⟨n',p_3⟩ = σ := sin a_3 > 0; p_3 = (cos a_3,σ), p_1 = (cos a_1,−sin a_1) in the basis (u',n'). The side p_1p_3 meets the axis at κ = cos((a_1+a_3)/2)/cos((a_3−a_1)/2) ≥ .99499, δ := 1−κ ≤ .5007a_1a_3. Half planes through the axis at the angle ψ ∈ (0,π) from n' to e_3: x_3dx = r²sin ψ drdsdψ, S_ψ convex, [−1,κ]×{0} ⊂ S_ψ ⊂ D_0, ⟨ν,x⟩ = as+η(ψ)r, η = V cos(ψ−φ), a = ⟨ν,u'⟩, V = √(1−a²), φ = angle(ν_⊥,n'). Φ(L) := ∫_L(as+ηr−λ)r²drds.

**6.2 |a| ≥ .15.** The mean over every S_ψ is ≤ .68877 < c_4cos(.05) (**(F2)**, both signs of a, `thin.cpp`; if η < 0, replace η by 0).

**6.3 |a| < .15, φ < 62°.** In the frame of the chord p_1p_2 (rotation by ξ ≤ .05) the tilt is ≤ .15+.05 = .2, and the angle φ_12 satisfies cot φ_12 ≥ (.99875V cos φ−.0075)/(V sin φ) ≥ .522, φ_12 ≤ 62.5°. ξ ≤ .02: 5.5. .02 < ξ ≤ .05: **(C3)** Λ(x cos ψ,a,V cos(ψ−φ))−xV cos φ < .68964 for |a| ≤ .2, φ ≤ 63°, all ψ (interval computation in cells of (x,a/V,φ), `thin.cpp`), then (2).

**6.4 |a| < .15, φ ≥ 62°: the positive part.** Slices with η ≤ 0 have Φ < 0. Let Φ(S_ψ) > 0. Lemma P with q = (−1,0), p = (κ,0), c_0 = λ ((4) holds) gives L* with Φ(L*) ≥ Φ(S_ψ); its arc has heights ≥ h_1 = .72 (.15·.694+.72·.9887 = .8160 < (5/4)·.68877−.0375 = .8234). L⁺ = conv(L*∪{(1,0)}) = L*∪Δ, Δ the triangle (κ,0),(1,0),Y_2. ∫_Δr² ≤ δ/12, and the mean of ℓ over Δ is .2a(1+κ)+.6ℓ(Y_2), ℓ(Y_2) ≥ (5/4)λ−aκ/4, so ∫_Δ(λ−ℓ)r² ≤ (λ+|a|)δ/48. By (3), Φ(L⁺) ≤ (c_4√(1−V²sin²(ψ−φ))−λ)m(L⁺), h_1³/6 ≤ m(L⁺) = ∫_{L⁺}r² ≤ π/8. With c_4−λ ≤ c_4a_1²/8 and a_1 ≤ a_3:
 Φ(S_ψ) ≤ (c_4−λ)π/8+(λ+|a|)δ/48 ≤ .0427a_3²,
 c_4V²sin²(ψ−φ)/2 < (c_4−λ)+(λ+|a|)δ/(8h_1³) ≤ .2271a_3², so |ψ−φ| < .823a_3 (V² ≥ .9775).

**6.5 The negative part.** Let Ψ be the infimum of the angles ψ for which S_ψ has a point with ⟨ν,x⟩ > λ (if there is none, the mean is < λ). Slices with Φ > 0 lie in [Ψ,π). Let Y ∈ S, ⟨ν,Y⟩ > λ, in the half plane ψ_Y near Ψ (ψ_Y → Ψ), at the height r_Y, ϑ = φ−ψ_Y. Then a²+V²cos²ϑ > λ² gives |ϑ| < 47.2°, and V r_Ycos ϑ+|a|√(1−r_Y²) > λ gives r_Ycos ϑ > .57 (.9887·.57+.15·.8217 = .6868 < λ). For ψ < Ψ all points of S_ψ have ⟨ν,x⟩ ≤ λ, and S_ψ contains the triangle with the base [−1,κ] and the apex Z(ψ) = [p_3,Y]∩(half plane ψ) of height r(ψ), so
 −Φ(S_ψ) ≥ (1+κ)(r(ψ)³/12)(λ−.6λ−.2|a|δ) ≥ .04577r(ψ)³.
The projections of [−1,1]u', p_3, Y to the plane (n',e_3) form a triangle with the vertices 0, (σ,0), r_Y(cos ψ_Y,sin ψ_Y); the integral of the ordinate over it is ∫_0^{ψ_Y}(r(ψ)³/3)sin ψdψ = σr_Y²sin²ψ_Y/6. So the total negative part is at least
 .04577·σr_Y²sin²Ψ/2 ≥ .00742a_3(sin Ψ/cos ϑ)² (ψ_Y → Ψ; σ ≥ .9983a_3; .57² = .3249).

**6.6 Balance.** The positive part is ≤ .0427a_3²∫_Wsin ψdψ, W ⊂ [Ψ,π), |W| ≤ 1.646a_3. It is smaller than the negative part if a_3∫_Wsin ψdψ < .1737(sin Ψ/cos ϑ)², and for a_3 ≤ .1 if ∫_Wsin ψdψ < 1.737(sin Ψ/cos ϑ)². *Ψ ≥ 90°:* ∫_W ≤ 1+cos Ψ ≤ sin²Ψ. *Ψ < 90°, φ > 90°:* Ψ > 42.8°, 1.737·.461 > .165 ≥ |W|. *62° ≤ φ ≤ 90°:* sin Ψ/cos ϑ = sin φ−cos φ tan ϑ ≥ .8829−.4695·1.0799 = .3758, 1.737·.1412 = .245 > .165. ∎

## 7. Files, summary

Folder `n121_part4_blind_code` (md5, first 8 digits): iv.h 3888de1b, chord.h 21762f15, clos.h b2fd87c7, pen.h a540dad5, cover.cpp 936d20b2, f1.cpp 412de54d, thin.cpp 460c38b3, lemc.py 0227fbf2, covercheck.py 53decaef, cover_main.out 693e4a93, cover_col2.out b135b88a, cover_eq.out 2a235dcd, planar.out 74020c27.
Commands: `g++ -O2 cover.cpp -o cover`; the arguments are given in 3.8; `f1`, `thin`, `lemc.py` have no arguments.

| statement | result | how |
|---|---|---|
| 1 | proved | reduction (Section 1), Lemma D for a_3 ≤ .1 (Section 6), covering of all other triangles in interval arithmetic (3.3–3.8) |
| 2 | proved | Section 1 |
| 3 | proved, with the larger range φ ≤ 72° (tilt ≤ .1) or φ ≤ 82° (every tilt) | Section 5 |
| 4 | proved | Section 2 |
| 5 | proved; the image points Ap_j are points of A(K) ⊂ B, in general not contact points, so the statement for ≤ 4 points has to be used for points of K, not only for points on the sphere | Section 4 |

*What was used from outside:* only the known bound |g| < c_4 (Notation); Harris' inequality for monotone functions on a cube. No hint file was opened (level 1).
End time: Wed Dec 30 04:22:14 PM PST 2026
