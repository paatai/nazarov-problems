Curated by Paata Ivanisvili

# PLANE_1: two sharp inequalities between centres of planar convex bodies

29 December 2026. This text proves two theorems on planar convex bodies K with interior points.
- **Part A (Theorem A):** the centroid c(K) and the circumcentre o(K) satisfy |c(K)−o(K)| ≤ C_*·w̄(K) with the best constant C_* = 0.26349020013…; the extremal body K_* is found and it is unique up to similarity.
- **Part B (Theorem B):** the Steiner point s(K) and the centroid c(∂K) of the boundary satisfy |s(K)−c(∂K)| ≤ C_D·diam K and ≤ 2C_D·R(K) with the best constant C_D = 0.0405778812…; the extremal body, the same for both, is K_D, unique up to similarity.

It does not treat other centres, other sizes or higher dimensions. Both proofs use rigorous computations (ball and interval arithmetic); the programs are in the subfolder `code/`, and every use of a program is marked by [P: …] with the exact statement that is taken from it.

**Status:** own results, not audited. Every step of both parts was derived again from this text by a reader who had not worked on it, and by a second reader; the programs were read line by line and run again by the first of them (29 December 2026). They found no error that affects the theorems. The corrections of the first reader were entered after this reading: one rounding (Lemma A12), the lower end of the range of G in the program for Lemma A14, the number q_2 and the protection of the checks in the program of Part B, and smaller ones; the two Python programs of Part A now end with a verdict, and all programs were run again. (Before that, a shorter version of each part had been derived again by a hostile reader, who found no gap; his additions are worked in.)

## 0. Conventions, theorems, quoted results

**0.1. Conventions.** A *planar convex body* K is a compact convex set in ℝ² with interior points. |K| is its area, L(K) = |∂K| its perimeter, diam K its diameter, h_K(θ) = max_{x∈K}⟨x,θ⟩ its support function.
- c(K) = |K|^{−1}∫∫_K x dx is the centroid, c(∂K) = L(K)^{−1}∫_{∂K}x dσ the centroid of the boundary (σ = arc length).
- s(K) = (1/π)∫_{S¹}h_K(θ)θ dθ is the Steiner point.
- o(K) and R(K) are the centre and the radius of the smallest disc that contains K (it exists and is unique).
- w̄(K) is the mean width, the mean over θ ∈ S¹ of h_K(θ)+h_K(−θ).

All points are equivariant and all sizes homogeneous of degree one under similarities x ↦ rUx+v, r > 0, U orthogonal (reflections are allowed). Points are written x = (x_1,x_2); in Part A mostly (x,y), y is the *height*. 𝔻 is the closed unit disc, S¹ its boundary, e_1, e_2 the standard basis.

*Degenerate sets.* A segment is not a convex body in this sense. With the usual conventions (centroid = midpoint, perimeter = twice the length) all four points of a segment coincide, so both theorems hold for segments with strict inequality.

**0.2. Theorem A.** For G, τ > 0 and −τ < g_0 < 0 put y_1 = 3G/2, y_2 = G+τ+√((G+τ)²−¾G²+2g_0) (if the root is real) and
 g(y) = g_0 for 0 ≤ y ≤ y_1, g(y) = g_0−½[(y−G)²−¼G²] for y_1 ≤ y ≤ y_2,
 ξ(0) = 1, ξ′(y) = g(y)/√(τ²−g(y)²) for 0 ≤ y ≤ y_2, ξ(y) = √(1−y²) for y_2 ≤ y ≤ 1.
Consider the three equations for (G,τ,g_0), where K = {(x,y): 0 ≤ y ≤ 1, |x| ≤ ξ(y)}:
 (E1) ξ(y_2) = √(1−y_2²); (E2) the centroid of K has the height G; (E3) τL(K) = G|K|.
There is a solution (G_*,τ_*,g_*) with
 G_* = 0.42665687144…, τ_* = 0.12385920270…, g_* = −0.04999619110…
(Section A.3). Let K_* be its body, L_* = L(K_*) = 5.0870282…, m = G_*/L_*, C_* = πm = 0.26349020013….
> **Theorem A.** For every planar convex body K: |c(K)−o(K)| ≤ m·L(K) = C_*·w̄(K). Equality holds exactly for the bodies that are similar to K_*.

K_* is bounded by the diameter [−1,1]×{0} of 𝔻, two segments, two arcs along which the curvature is (y−G_*)/τ_*, and an arc of S¹.

**0.3. Theorem B.** The constants C_D = 0.0405778812… and χ_D = 1.02531… and the body K_D (a chord and one symmetric arc over it) are defined at the beginning of Part B.
> **Theorem B.** For every planar convex body K: |s(K)−c(∂K)| ≤ C_D·diam K and |s(K)−c(∂K)| ≤ 2C_D·R(K). Both constants are best possible. In both inequalities equality holds exactly for the bodies that are similar to K_D.

**0.4. Quoted results.** Besides (Q1)–(Q5) two classical theorems are used: Carathéodory's theorem in the plane (a point of conv M is a convex combination of at most three points of M) and, in the proof of (Q4), Brouwer's fixed point theorem. Everything else is proved here. (Q1) is used in both parts, (Q2)–(Q4) only in Part A, (Q5) only in Part B.
- **(Q1)** (Cauchy) w̄(K) = L(K)/π for every planar convex body K.
- **(Q2)** If K ⊂ K′ are planar convex bodies, then L(K) ≤ L(K′).
- **(Q3)** (Blaschke) Every sequence of non-empty convex compact subsets of 𝔻 has a subsequence that converges in the Hausdorff metric to a non-empty convex compact subset of 𝔻. The functions K ↦ |K|, ∫∫_K x dx, L(K) are continuous in this metric (L of a segment is twice its length).
- **(Q4)** (R. Krawczyk, Computing 4 (1969), 187–201; R. E. Moore, SIAM J. Numer. Anal. 14 (1977), 611–615) Let X ⊂ ℝⁿ be a closed box with centre x_0, F: X → ℝⁿ a C¹ map, M a real n×n matrix, and let the matrix set F′(X) contain all F′(x), x ∈ X (entrywise enclosures). If x_0−MF(x_0)+(I−MF′(X))(X−x_0) lies in the interior of X, then F has exactly one zero in X. *Proof, so that nothing depends on the two papers:* let r_i be the half-widths of X. For x, x′ ∈ X the mean value theorem in every coordinate gives F(x)−F(x′) = A(x−x′) with a matrix A ∈ F′(X) (its i-th row is the gradient of F_i at a point of [x,x′], and F′(X) is given entrywise). At the corners of X the hypothesis says |z_i|+Σ_j|(I−MA)_{ij}|r_j < r_i for all i and all A ∈ F′(X), where z = −MF(x_0). So I−MA has a norm < 1 for the norm max_i|v_i|/r_i. Hence MA is invertible, and so are M and A; therefore F(x) = F(x′) only for x = x′. With x′ = x_0 the map Φ(x) = x−MF(x) = x_0+z+(I−MA)(x−x_0) takes its values in X. By Brouwer's theorem it has a fixed point x; there MF(x) = 0, and so F(x) = 0. ∎
- **(Q5)** (elementary facts on convex curves) If the boundary of a planar convex body is parametrized counterclockwise by its arc length, the tangent angle φ exists outside a countable set, is nondecreasing and grows by 2π in one turn. Conversely, a closed curve with a nondecreasing tangent angle that grows by 2π in one turn, with jumps < π, is the boundary of a planar convex body.

**0.5. Arithmetic of the programs.** Two kinds of rigorous arithmetic are used. *Ball arithmetic* (package python-flint, 80 or more bits): every number is a ball that contains the exact value, and a comparison is accepted only if it holds for the whole balls. *Interval arithmetic in double precision* (one C++ program): after every operation the ends are moved outwards by one unit in the last place; only the arccosine, which the C library does not round correctly, is moved outwards by 10^{−14} (assumption: the error of the library is smaller). Ordinary floating point is used only to find starting values and free parameters; for these no proof is needed, because the programs test that the choice is admissible, and every admissible choice gives a true inequality. A statement that is taken from a program is marked [P: name, part].

**0.6. Order of the choices.**
*Part A.* (1) K is given; it is normalized to R(K) = 1, o(K) = 0, c(K)−o(K) = (0,G), G > 0. (2) Two contact points p, q of K with S¹ are chosen; they define the angles ψ, χ and the numbers S = sin ψ, c = sin χ, n = (ψ−χ)/2. Y is the largest height of K. (3) The dual parameters τ, g_r, g_l are chosen. They depend only on the triple (S,G,Y) (more exactly, on a box that contains it), not on χ and not on the rest of K. (4) In Lemma A8 the number N of vertices is fixed after K, and it disappears from the result. The numbers G_*, τ_*, g_*, m do not depend on K.
*Part B.* (1) K is given; it is normalized to perimeter 1, and u = e_2 is a unit vector. (2) The path in the (t,q)-plane and the function k are fixed once and for all; they do not depend on K. (3) For the given K one point (t,q) of the path is found, and with it k; then the arc D of ∂K. (If the arc of ∂K on which the tangent angle lies in [−π/2,π/2] has at most the length 0.372, this arc is taken as D, with q = π/2 and k = 0.) (4) The number β ∈ [0,1] depends only on the point of the path. The number μ (a translation in the variable x) is chosen last; it depends on D.

# Part A. Centroid and circumcentre, mean width

## A.1. Normalization, contact points, the numbers S, c, n, Y

**Lemma A1.** Let h > 0 and let φ be a nonincreasing function on (0,h] for which zφ(z) is bounded. Then ∫₀^h(z−2h/3)zφ(z)dz ≤ 0.
*Proof.* (z−2h/3)z is ≤ 0 for z ≤ 2h/3 and ≥ 0 afterwards, so (z−2h/3)zφ(z) ≤ (z−2h/3)zφ(2h/3) for all z. The integral of the right side is φ(2h/3)(h³/3−h³/3) = 0. ∎

**Corollary (Minkowski, Radon).** If the heights of a planar convex body K′ fill the interval [y_0,y_0+h], then the centroid of K′ has a height ≤ y_0+2h/3.
*Proof.* The width function w(z) = length of K′∩{y = y_0+z} is concave and ≥ 0 on [0,h], so φ(z) = w(z)/z = (w(z)−w(0))/z+w(0)/z does not increase. Lemma A1 gives ∫₀^h(z−2h/3)w(z)dz ≤ 0. ∎

**Normalization.** Let K be a planar convex body. We may assume R(K) = 1, o(K) = 0. If c(K) = 0, there is nothing to prove. Otherwise rotate K so that c(K) = (0,G), G > 0. Put L = L(K). *We have to show G ≤ mL, with equality only for K = K_\*.*

**(a)** *0 ∈ conv(K∩S¹).* Otherwise there are a unit vector e and δ > 0 with ⟨x,e⟩ ≥ δ for all x ∈ K∩S¹. The compact set {x ∈ K: ⟨x,e⟩ ≤ δ/2} does not meet S¹, so |x| ≤ 1−η on it with some η > 0. For 0 < t < min{η,δ} and x ∈ K we have |x−te|² = |x|²−2t⟨x,e⟩+t² ≤ 1−tδ+t² < 1 if ⟨x,e⟩ ≥ δ/2, and |x−te| ≤ 1−η+t < 1 otherwise. By compactness K lies in a disc with centre te and a radius < 1, a contradiction.

**(b)** *L ≥ 4.* By (a) and Carathéodory's theorem 0 is a convex combination of at most three points of K∩S¹. If two suffice, they are antipodal, K contains a segment of length 2, and L ≥ 4 by (Q2) and (Q3). Otherwise 0 is an interior point of a triangle with vertices in K∩S¹; its angles α_i are < π/2, and its perimeter is 2Σ sin α_i ≥ 2Σ 2α_i/π = 4, since sin α ≥ 2α/π on [0,π/2]. Use (Q2).

So G < 4m implies G < mL. **From now on G ≥ 4m = 0.33548….** In particular 3G > 1.

**(c) Contact points.** Let Q = conv(K∩S¹) ∋ 0. The point −e_2 is not in K: otherwise the heights of K fill an interval [−1,h_1] with h_1 ≤ 1, and the corollary gives G ≤ (2h_1−1)/3 ≤ 1/3 < 4m. As −e_2 is an extreme point of 𝔻, it is not in Q either. Let t_0 ∈ [0,1) be the largest number with z_0 := −t_0e_2 ∈ Q. z_0 is a boundary point of Q, and it is not an extreme point of Q, because the extreme points of Q lie in K∩S¹ and |z_0| < 1. So z_0 lies between two extreme points p ≠ q of Q (the ends of the edge of Q that contains z_0, or of Q itself if Q is a segment), and p, q ∈ K∩S¹. The line pq is not vertical, since otherwise −e_2 ∈ {p,q}. So one of the two points has a positive and the other one a negative first coordinate; let p be the first one. Then
 p = (cos ψ, −sin ψ), q = (−cos χ, sin χ), ψ, χ ∈ (−π/2,π/2).
The line pq meets the axis {x = 0} at the height −sin(ψ−χ)/(cos ψ+cos χ) = −t_0 ≤ 0. So sin(ψ−χ) ≥ 0, and χ ≤ ψ. The reflection (x,y) ↦ (−x,y) keeps G and L and changes (ψ,χ) into (−χ,−ψ); so we may assume ψ ≥ −χ. Altogether **|χ| ≤ ψ < π/2.** Put
 S = sin ψ ∈ [0,1), c = sin χ ∈ [−S,S], n = (ψ−χ)/2 ∈ [0,ψ].
The arc from p to q over the top has the length π+2n, so |p−q| = 2cos n.

**(d) The top height.** Let Y ≤ 1 be the largest and y_0 the smallest height of K. As p ∈ K, y_0 ≤ −S, and the corollary gives G ≤ (2Y+y_0)/3 ≤ (2Y−S)/3. So
 (1.1) Y ≥ (3G+S)/2, S ≤ 2Y−3G ≤ 2−3G.
Since 3G > 1 > S, this gives Y > S ≥ |c|.

**(e) Cutting along pq.** Let H be the set of the points on or above the line pq, and H^− the set of the points on or below it. For G′ > 1/3, τ ≥ 0 and a planar convex body K′ put
 J_{G′,τ}(K′) = ∫∫_{K′}(y−G′)dx dy−τL(K′).
*For G′ = G and our K we have J_{G,τ}(K) = −τL, because the centroid of K has the height G.*

**Lemma A2.** Let G′ > 1/3 and τ ≥ 0. Then K∩H is a planar convex body that contains p and q and has the largest height Y, and J_{G′,τ}(K) ≤ J_{G′,τ}(K∩H). The inequality is strict if K ⊄ H.
*Proof.* 𝔻∩H^− is bounded by [p,q] and by the arc from q over the bottom to p, on which the angle runs from π−χ ≥ π/2 to 2π−ψ ≤ 2π. The sine decreases on [π/2,3π/2] and increases on [3π/2,2π]; so the heights in 𝔻∩H^− are at most max{c,−S} = c. A point of K with height Y > c lies therefore in H, and not on the line pq, whose part in 𝔻 is [p,q]. So K∩H contains a triangle, and its largest height is Y. If K ⊄ H, then K∩H^− contains [p,q] and a point below the line; so it is a convex body. Its heights fill an interval [y_1,c] with y_1 ≤ −S, and by the corollary its centroid has a height ≤ (2c−S)/3 ≤ 1/3 < G′. So ∫∫_{K∩H^−}(y−G′) < 0. Moreover L(K∩H) ≤ L(K) by (Q2). ∎

**(f) The classes 𝒦(χ).** Fix ψ ∈ [0,π/2) and Y ∈ (S,1]. For −ψ ≤ χ ≤ ψ let q_χ = (−cos χ, sin χ), let H_χ be the set of the points on or above the line pq_χ, and let 𝒦(χ) be the set of all compact convex sets K′ ⊂ 𝔻∩H_χ with p, q_χ ∈ K′ and with the largest height Y. All of them contain a triangle, so they are convex bodies; and K∩H ∈ 𝒦(χ) for our K. *Note that a body in 𝒦(χ) need not have circumradius 1, and its centroid is arbitrary.* In J_{G′,τ} the numbers G′, τ are parameters.

**Lemma A3 (coordinates).** Let K′ ∈ 𝒦(χ), and put ξ(y) = max{x: (x,y) ∈ K′} for −S ≤ y ≤ Y, η(y) = −min{x: (x,y) ∈ K′} for c ≤ y ≤ Y. Then ξ and η are concave and continuous, ξ(−S) = cos ψ, η(c) = cos χ, ξ(y), η(y) ≤ √(1−y²), ξ+η ≥ 0, and
 J_{G′,τ}(K′) = ∫_{−S}^Y[(y−G′)ξ−τ√(1+ξ′²)]dy+∫_c^Y[(y−G′)η−τ√(1+η′²)]dy+P_χ−2τcos n−τ(ξ(Y)+η(Y)),
 P_χ = −∫_{−S}^c(y−G′)x_χ(y)dy, x_χ linear with x_χ(−S) = cos ψ, x_χ(c) = −cos χ (P_χ = 0 if c = −S).
For χ = ψ: P_ψ = (2/3)S²√(1−S²) and cos n = 1.
*Proof.* The heights in 𝔻∩H_χ are ≥ min{−S,c} = −S. A concave function on a compact interval is lower semicontinuous, and ξ is upper semicontinuous because K′ is closed; so ξ is continuous, and in the same way η. Being concave and continuous, they are absolutely continuous, and the lengths of their graphs are the integrals above. At the height −S the points of 𝔻 have x ≤ cos ψ, at the height c they have x ≥ −cos χ; and p, q_χ ∈ K′. If c > −S, the line pq_χ has negative slope, so H_χ is x ≥ x_χ(y) at the heights y ∈ [−S,c], and [p,q_χ] ⊂ K′; so x_χ is the left boundary there. The remaining parts of ∂K′ are the chord [p,q_χ] of length 2cos n and the segment of length ξ(Y)+η(Y) at the height Y. For χ = ψ the line goes through 0, x_ψ(y) = −y cos ψ/S (S > 0), and P_ψ = (cos ψ/S)∫_{−S}^S(y²−G′y)dy = (2/3)S²cos ψ. ∎

## A.2. The dual bound

**Lemma A4 (one side).** Let 1/3 < G < 1, τ > 0, −1 < s < Y ≤ 1, x_0 = √(1−s²), a = G−s, and let ξ be concave and continuous on [s,Y] with ξ(s) = x_0 and ξ(y) ≤ √(1−y²). Put
- if s < G: q = a/2, y_1 = G+q = (3G−s)/2, E = −(3/8)a²x_0, and assume y_1 ≤ Y;
- if s ≥ G: q = s−G, y_1 = s, E = 0.

Let −τ ≤ g_0 ≤ 0 and define g on [s,Y] by g = g_0 on [s,y_1], g(y) = g_0−½[(y−G)²−q²] on [y_1,e], g(y) = −τy on [e,Y], where one of the following three modes is chosen:
- *(F)* e = Y; allowed if g(Y) ≥ −τ;
- *(C)* e = y_2 := G+τ+√((G+τ)²−G²+q²+2g_0); allowed if the root is real and y_1 ≤ y_2 ≤ Y;
- *(A)* e = s, so g(y) = −τy on [s,Y] and g_0 := −τs, E = 0; allowed if s ≥ G+τ.

Then
 (2.1) ∫_s^Y[(y−G)ξ−τ√(1+ξ′²)]dy ≤ 𝔅−g(Y)ξ(Y), 𝔅 := E+g_0x_0−∫_s^Y√(τ²−g²)dy+∫_e^Y(y−G−τ)√(1−y²)dy.

*Proof.* (i) *g is continuous and −τ ≤ g ≤ 0.* At y_1 there is no jump, because (y_1−G)² = q². On [y_1,e] g decreases, since y ≥ y_1 ≥ G. In mode (F) g(Y) ≥ −τ is assumed. In mode (C) the equation g_0−½[(y−G)²−q²] = −τy is z²−2τz−(2Gτ+q²+2g_0) = 0 with z = y−G, and y_2 belongs to its larger root; so there is no jump at y_2, and g(y_2) = −τy_2 ≥ −τ.
(ii) For real t and |g| ≤ τ the Cauchy–Schwarz inequality for the vectors (√(τ²−g²),g) and (1,t) gives
 (2.2) τ√(1+t²) ≥ √(τ²−g²)+gt; if |g| < τ, equality holds only for t = g/√(τ²−g²).
(iii) Put t = ξ′(y) and integrate. g is Lipschitz and ξ absolutely continuous, so −∫_s^Ygξ′dy = −g(Y)ξ(Y)+g_0x_0+∫_s^Yg′ξ dy. The left side of (2.1) is therefore at most
 ∫_s^Y(y−G+g′)ξ dy−∫_s^Y√(τ²−g²)dy+g_0x_0−g(Y)ξ(Y).
(iv) *The first integral.* On [s,y_1] (only if s < G) g′ = 0. Put z = y−s and h = y_1−s = 3a/2, so that G−s = 2h/3. The function φ(z) = (ξ(s+z)−x_0)/z does not increase, because ξ is concave, and zφ(z) is bounded. By Lemma A1 ∫_s^{y_1}(y−G)(ξ(y)−x_0)dy ≤ 0. So the part of [s,y_1] is ≤ x_0∫_s^{y_1}(y−G)dy = x_0(q²−a²)/2 = E. On [y_1,e] y−G+g′ = 0. On [e,Y] g′ = −τ and y−G−τ ≥ 0, because y ≥ y_2 ≥ G+τ in mode (C) and y ≥ s ≥ G+τ in mode (A); so ξ may be replaced by √(1−y²). ∎

**Lemma A5 (both sides, χ = ψ).** Let 1/3 < G < 1, τ > 0, S = sin ψ < 1, (3G+S)/2 ≤ Y ≤ 1. Let g_r and g_l be functions as in Lemma A4 for s = −S and for s = S, and 𝔅_r, 𝔅_l the corresponding bounds. Then for every K′ ∈ 𝒦(ψ)
 (2.3) J_{G,τ}(K′)+τG/m ≤ W := 𝔅_r+𝔅_l+|g_r(Y)−g_l(Y)|√(1−Y²)+(2/3)S²√(1−S²)−2τ+τG/m.
*Proof.* The condition y_1 ≤ Y holds on both sides, because (3G−S)/2 ≤ (3G+S)/2 ≤ Y; and S < Y. Apply Lemma A4 to ξ and η of Lemma A3 and add. It remains to estimate the end terms
 T = −(g_r(Y)+τ)ξ(Y)−(g_l(Y)+τ)η(Y).
Put X = √(1−Y²). The coefficients g_r(Y)+τ, g_l(Y)+τ are ≥ 0, ξ(Y), η(Y) ≤ X, and ξ(Y)+η(Y) ≥ 0; so |ξ(Y)|, |η(Y)| ≤ X. If g_r(Y) ≥ g_l(Y), then T = −(g_l(Y)+τ)(ξ(Y)+η(Y))−(g_r(Y)−g_l(Y))ξ(Y) ≤ (g_r(Y)−g_l(Y))X. In the other case exchange the two sides. ∎

**Consequence.** Let K be the body of A.1 and χ = ψ. If W < 0 for one choice of τ, g_r, g_l, then −τL = J_{G,τ}(K) ≤ J_{G,τ}(K∩H) ≤ W−τG/m < −τG/m, that is, L > G/m.

**Lemma A6 (the case τ = 0).** For G′ > 1/3 and −1 < s < 1 put
 ϱ(s) = −(3/8)(G′−s)²√(1−s²)+∫_{(3G′−s)/2}^1(y−G′)√(1−y²)dy if s < G′, ϱ(s) = ∫_s^1(y−G′)√(1−y²)dy if s ≥ G′.
If K′ ∈ 𝒦(χ) and Y ≥ (3G′+S)/2, then ∫∫_{K′}(y−G′)dx dy ≤ ϱ(−S)+ϱ(c)+P_χ, where P_χ is taken with G′.
*Proof.* In Lemma A3 take τ = 0. For s = −S and s = c with s < G′ the point y_1 = (3G′−s)/2 is ≤ (3G′+S)/2 ≤ Y. Step (iv) of the last proof gives ∫_s^{y_1}(y−G′)ξ dy ≤ −(3/8)(G′−s)²√(1−s²). For y ≥ max{y_1,s} ≥ G′ use ξ ≤ √(1−y²), and extend the integral to 1, which only adds something ≥ 0. ∎

## A.3. The body K_*

**(a) How K_\* is found (explanation, not used in the proof).** Suppose that K maximizes G/L, contains the diameter [−1,1]×{0} and lies above it. If a boundary arc is moved by a normal displacement ν, then δ∫∫_K(y−G) = ∫(y−G)ν dσ and δL = ∫κν dσ with the curvature κ. As the centroid has the height G, δ(G/L) = 0 means ∫∫(y−G)-variation = τδL with τ = G|K|/L; this is (E3). On an arc that can move freely in both directions κ = (y−G)/τ. For y < G this would be negative, which is impossible; there the boundary is a segment from (±1,0). Rotating the segment about (±1,0) gives the condition ∫₀^{y_1}(y−G)y dy = 0, that is, y_1 = 3G/2. The arc with κ = (y−G)/τ joins the circle S¹ with a common tangent at a height y_2; this is (E1). With g = τξ′/√(1+ξ′²) the equation of the arc is g′ = −(y−G). So one gets the function g of 0.2, and Lemma A4 says that this g is an optimal dual function.

**(b) The function B.** In the open set U of all (G,τ,g_0) with G, τ > 0, −τ < g_0 < 0, a positive radicand of y_2 and y_1 < y_2 < 1 put, with r_0 = √(τ²−g_0²),
 B(G,τ,g_0) = 2[g_0−(3/8)G²−(3G/2)r_0−∫_{y_1}^{y_2}√(τ²−g²)dy+∫_{y_2}^1(y−G−2τ)√(1−y²)dy]−2τ.
This is 2𝔅−2τ for the 𝔅 of Lemma A4 with s = 0, Y = 1 in mode (C), because √(τ²−(τy)²) = τ√(1−y²). Let ξ be the function of 0.2, and put κ_0 = ξ(y_2)−√(1−y_2²), A = 2∫₀¹ξ dy, Λ = 2+2∫₀¹√(1+ξ′²)dy.

**Lemma A7.** On U: ∂B/∂g_0 = 2κ_0, ∂B/∂τ = −Λ, ∂B/∂G = −A+2(y_2−¾G)κ_0. If κ_0 = 0, then the set K = {|x| ≤ ξ(y), 0 ≤ y ≤ 1} is a planar convex body, A = |K|, Λ = L(K), and B = J_{G,τ}(K).
*Proof.* Let w = √(1−y_2²), N_0 = y_2−G−τ > 0. The number z = y_2−G is the larger root of z²−2τz−(2Gτ+¼G²+2g_0) = 0. Differentiation gives ∂y_2/∂g_0 = 1/N_0, ∂y_2/∂τ = y_2/N_0, ∂y_2/∂G = 1+(τ+¼G)/N_0 = (y_2−¾G)/N_0. As g(y_2) = −τy_2, the two terms of B/2 that come from the moving end y_2 add up to −[τw+(y_2−G−2τ)w]·∂y_2 = −N_0w·∂y_2. On [0,y_2] we have ξ′ = g/√(τ²−g²).
 *g_0:* ∂(B/2)/∂g_0 = 1+(3G/2)g_0/r_0+∫_{y_1}^{y_2}ξ′dy−w = ξ(y_2)−w.
 *τ:* ∂(B/2)/∂τ = −(3G/2)τ/r_0−∫_{y_1}^{y_2}τ/√(τ²−g²)dy−2∫_{y_2}^1√(1−y²)dy−y_2w−1. On [0,y_2] √(1+ξ′²) = τ/√(τ²−g²), and partial integration gives 2∫_{y_2}^1√(1−y²)dy+y_2w = ∫_{y_2}^1dy/√(1−y²), the length of the arc of S¹. So this is −Λ/2.
 *G:* On [y_1,y_2] ∂g/∂G = (y−G)+¼G = y−¾G; the lower end y_1 = 3G/2 gives +(3/2)r_0, which cancels the term −(3/2)r_0. So ∂(B/2)/∂G = −¾G+∫_{y_1}^{y_2}ξ′(y)(y−¾G)dy−∫_{y_2}^1√(1−y²)dy−(y_2−¾G)w. Partial integration: the first integral is ξ(y_2)(y_2−¾G)−¾Gξ(y_1)−∫_{y_1}^{y_2}ξ dy. Since ξ is linear on [0,y_1], ∫₀^{y_1}ξ dy = ¾G(1+ξ(y_1)). Altogether −∫₀¹ξ dy+(y_2−¾G)(ξ(y_2)−w).
 *Now let κ_0 = 0.* g does not increase on [0,y_2], and t ↦ t/√(τ²−t²) increases; so ξ′ does not increase on [0,y_2], and ξ′(y_2−) = −y_2/w is the slope of the circle at y_2. So ξ is concave on [0,1], ξ(1) = 0, and K is convex. All inequalities in the proof of Lemma A4 are equalities for ξ (s = 0, Y = 1): in (2.2) because of ξ′ = g/√(τ²−g²), also on [y_2,1], where −y/√(1−y²) = −τy/√(τ²−τ²y²); in (iv) because φ is constant on [0,y_1] and ξ = √(1−y²) on [y_2,1]. The end term is 0. The formula of Lemma A3 (ψ = χ = 0, Y = 1, P_0 = 0) holds for K too: it only uses that K lies between the graphs of −ξ and ξ over [0,1], with ξ concave and continuous, ξ(0) = 1, ξ(1) = 0 (K ⊂ 𝔻 is not known here and not needed). So B = 2𝔅−2τ = J_{G,τ}(K). ∎

**(c) The system.** *On U the equations (E1), (E2), (E3) are equivalent to F = 0, where F = (∂B/∂g_0, B−τ∂B/∂τ, B−G∂B/∂G).* Indeed (E1) is κ_0 = 0, that is, F_1 = 0. If κ_0 = 0, then by Lemma A7 B = ∫∫_Ky−G|K|−τL(K), so F_2 = ∫∫_Ky−G|K| and F_3 = ∫∫_Ky−τL(K). Hence F_2 = 0 is (E2), and then F_3 = 0 is G|K| = τL(K), which is (E3). At a solution B = −τL(K).

**(d) [P: `cert_N121_centroid.py`, Part 0].** *Let X be the box of all (G,τ,g_0) that differ in every coordinate by at most 10^{−12} from a point (G⁰,τ⁰,g⁰) near (0.42665687144, 0.12385920270, −0.04999619110). Then X ⊂ U, and F has exactly one zero (G_\*,τ_\*,g_\*) in X. At this point m := −G_\*τ_\*/B satisfies |πm−0.26349020013| ≤ 7·10^{−12}.* The program evaluates B with its first two derivatives in ball arithmetic, F(G⁰,τ⁰,g⁰) with a rigorous integrator, F′(X) by sums over 400 subintervals with balls that contain the integrand, and checks the condition of (Q4). By (c) the zero is a solution of (E1)–(E3); this is the triple of 0.2, and m = G_*/L_*, because B = −τ_*L_*. (On X the root in y_2 is 0.2579…, y_1 = 0.63998…, y_2 = 0.80848….) *We do not claim that (E1)–(E3) have no other solution; this is not needed.*

**(e) Properties of K_\*.** By Lemma A7 K_* is a planar convex body with the centroid (0,G_*) (it is symmetric in x) and the perimeter L_*. *K_\* ⊂ 𝔻:* let ξ_* be the function ξ of 0.2 for (G_\*,τ_\*,g_\*) and D(y) = √(1−y²)−ξ_*(y) for 0 ≤ y ≤ y_2; D(0) = D(y_2) = 0. As t ↦ t/√(1−t²) increases, D′ = −y/√(1−y²)−g/√(τ_*²−g²) has the sign of f(y) := −g(y)−τ_*y. f(0) = −g_* > 0. On [0,y_1] f is linear, and f(y_1) = 0.04999…−0.12385…·0.63998… < −0.029. On [y_1,y_2] f is convex, f(y_1) < 0 and f(y_2) = 0, so f < 0 on [y_1,y_2). So D first increases and then decreases, and D ≥ 0. Since (±1,0) ∈ K_*, no disc of radius < 1 contains K_*, and 𝔻 is the only one of radius 1. So R(K_*) = 1, o(K_*) = 0 and
 |c(K_*)−o(K_*)| = G_* = mL_*: *equality holds in Theorem A for K_\*, hence for all bodies similar to it.*

## A.4. Reduction to antipodal contact points

**Lemma A8.** Let G′ ≥ 4m, 0 ≤ τ ≤ ½, 0 ≤ S = sin ψ < 1, (3G′+S)/2 ≤ Y ≤ 1. Let −ψ ≤ χ_0 ≤ ψ and ψ−χ_0 ≤ 0.4. Then J_{G′,τ}(K′) ≤ sup{J_{G′,τ}(K″): K″ ∈ 𝒦(ψ)} for every K′ ∈ 𝒦(χ_0).

*Proof.* Write J for J_{G′,τ}. **Step 1 (polygons).** Every K′ ∈ 𝒦(χ_0) is a limit in the Hausdorff metric of polygons in 𝒦(χ_0): take the convex hulls of finite subsets of K′ that contain p, q_{χ_0} and a highest point of K′. By (Q3) J is continuous. So it suffices to consider polygons K′. Let N be the number of vertices of K′. For χ ∈ [χ_0,ψ] let 𝒫(χ) be the set of the polygons in 𝒦(χ) with at most N vertices, and V(χ) = max{J(P): P ∈ 𝒫(χ)}. The maximum exists: 𝒫(χ) is not empty (it contains the triangle with the vertices p, q_χ, (0,Y); the line pq_χ meets the axis at a height ≤ 0 < Y), and if P_j ∈ 𝒫(χ_j), χ_j → χ, then by (Q3) a subsequence converges to some P ∈ 𝒫(χ) (a limit of convex hulls of N points is the convex hull of N points). The same argument shows that V is upper semicontinuous on [χ_0,ψ].

**Step 2 (the derivative).** Let χ ∈ [χ_0,ψ) and let P ∈ 𝒫(χ) have J(P) = V(χ). Write q = q_χ, c = sin χ, n = (ψ−χ)/2 ≤ 0.2. p and q are extreme points of 𝔻, so they are vertices of P, and [p,q] is an edge, because P ⊂ H_χ. Let T be the other neighbour of q. For small δ > 0 let P_δ be the polygon that arises from P if the vertex q is replaced by q′ = q_{χ+δ}. For small δ all angles of P_δ are still < π, so P_δ is convex; its vertices lie in 𝔻 and on or above the line pq′ (the vertices of P other than p, q lie strictly above pq); and its largest height is Y, because P has a vertex of height Y, which is not q (c ≤ S < Y), and the height of q′ is < Y. So P_δ ∈ 𝒫(χ+δ) and V(χ+δ) ≥ J(P_δ).
Let t = (sin χ,cos χ) be the tangent vector of S¹ at q in the direction of increasing χ, so q′ = q+δt+O(δ²), and let ζ be the angle between t and T−q. As T ∈ 𝔻, T ≠ q, we have 0 < ζ < π. The set P together with the triangle qq′T is the set P_δ together with the triangle pqq′ (q′ lies above the line pq, and beyond the edge qT). The angle between t and p−q is half the arc from q to p over the top, that is (π+2n)/2; so the triangle pqq′ has the area ½·2cos n·δ·cos n+O(δ²) = δcos²n+O(δ²) and a centroid of height (2c−S)/3+O(δ). The triangle qq′T has the area ½|qT|δ sin ζ+O(δ²) and a centroid of height (2c+T_2)/3+O(δ), T_2 the height of T. The perimeter changes by |q′T|−|qT|+|pq′|−|pq| = −δcos ζ+δ sin n+O(δ²), since |p−q_χ| = 2cos((ψ−χ)/2). So the right derivative of J(P_δ) at δ = 0 is
 (4.1) D = cos²n·(3G′+S−2c)/3+τ(cos ζ−sin n)−½|qT| sin ζ·(G′−(2c+T_2)/3).

**Step 3: D > 0.** We use cos²n ≥ 0.9604, sin n ≤ 0.1987, G′ ≥ 4m > 0.3354. Let z be a vertex of P of height Y. *T_2 > c:* a vertex of a convex polygon that is not lower than its two neighbours is a highest point; p has the height −S ≤ c, and q is not a highest point.
 *(i) The angle ζ.* P lies in the angle between the directions T−q and p−q, so the angle between t and z−q is at least ζ. The points of 𝔻 of height Y form a horizontal chord above q; the angle between t and z−q is largest for its right end (√(1−Y²),Y), and there it is half of the arc from q over the top to this point. So ζ ≤ ½(π−χ−arcsin Y). As Y > S ≥ |c|, arcsin Y > ψ ≥ |χ|. Hence ζ < π/2 and cos ζ > 0; and if χ ≥ 0, then ζ < π/2−χ and cos ζ > c.
 *(ii) c ≥ G′.* The last term of (4.1) is ≥ 0, since T_2 > c ≥ G′. The second one is ≥ 0, since cos ζ > c ≥ G′ > 0.3354 > sin n. The first one is > 0, since 3G′+S−2c ≥ 3G′−c > 3G′−1 > 0.
 *(iii) c < G′.* Put a = G′−c, h = T_2−c > 0, and let ε be the angle between T−q and e_2, so |qT| = h/cos ε. The last term of (4.1) is at least −h(a−h/3)⁺/(2cos ε) ≥ −3a²/(8cos ε) (the maximum of h(a−h/3) is 3a²/4). *Claim: 1/cos ε ≤ 2/(Y−c).* If T is not to the left of q, then z−q makes with e_2 an angle that is at least ε and less than π/2, so 1/cos ε ≤ |z−q|/(Y−c) ≤ 2/(Y−c). If T is to the left of q, then t points to the left, too, that is, χ < 0, and ε ≤ |χ|. From |χ| ≤ ψ and ψ+|χ| = ψ−χ ≤ 0.4 we get |χ| ≤ 0.2; so 1/cos ε < 1.03, while 2/(Y−c) ≥ 2/1.2. This proves the claim. Put D_1 = 3G′+S−2c; then Y−c ≥ D_1/2, and the last term of (4.1) is ≥ −3a²/(2D_1). So
 D ≥ 0.3201·D_1−3a²/(2D_1)−0.1987τ.
The right side increases with D_1. *If c ≤ 0:* D_1 = 3a+(S+c) ≥ 3a, so D ≥ (0.9603−0.5)a−0.1987τ, and a ≥ G′. *If 0 < c < G′:* D_1 ≥ 3G′−c; with x = c/G′ the first two terms are ≥ G′k(x), k(x) = 0.3201(3−x)−1.5(1−x)²/(3−x). As (1−x)(5−x) = (3−x)²−4, k′(x) = −0.3201+1.5(1−4/(3−x)²) decreases on [0,1]; so k is ≥ min{k(0),k(1)} = 0.4603. In both cases D ≥ 0.4603·0.3354−0.1987·0.5 > 0.05.

**Step 4 (conclusion).** By Steps 2 and 3, for every χ ∈ [χ_0,ψ) we have V(χ+δ) > V(χ) for all small δ > 0. Let χ′ be the supremum of the χ ∈ [χ_0,ψ] with V(χ) ≥ V(χ_0). V is upper semicontinuous, so V(χ′) ≥ V(χ_0). If χ′ < ψ, then V(χ′+δ) > V(χ′) ≥ V(χ_0) for small δ > 0, against the definition of χ′. So χ′ = ψ and J(K′) ≤ V(χ_0) ≤ V(ψ) ≤ sup{J(K″): K″ ∈ 𝒦(ψ)}. ∎

## A.5. The ranges n ≥ 0.2 and G ≥ 0.42788

**Proposition A9.** Let K be as in A.1 with G ≥ 4m. Then n < 0.2.
*Proof.* Suppose n ≥ 0.2, and put G′ = 4m. By (1.1) S ≤ 2−3G ≤ 2−3G′ and Y ≥ (3G+S)/2 ≥ (3G′+S)/2. Lemma A2 with τ = 0 and Lemma A6 give
 ∫∫_K(y−G′)dx dy ≤ ∫∫_{K∩H}(y−G′)dx dy ≤ ϱ(−S)+ϱ(c)+P_χ =: Θ(ψ,n), χ = ψ−2n.
The left side is (G−G′)|K| ≥ 0. But this contradicts
 **[P: `cert_N121_centroid.py`, Part 5]** *Θ(ψ,n) < 0 for all ψ ∈ [0.2,π/2], n ∈ [0.2,ψ] with sin ψ ≤ 2−12m.* ∎
(0.2 ≤ n ≤ ψ by A.1(c).) The program uses closed forms: with r(y) = √(1−y²)
 (5.1) ∫_y^1√(1−t²)dt = ½(arccos y−y r(y)), ∫_y^1t√(1−t²)dt = ⅓r(y)³,
and for P_χ the integral of the product of the two linear functions y−G′ and x_χ, which is (c+S)[(A_1B_1+A_2B_2)/3+(A_1B_2+A_2B_1)/6] with the values A_1 = −S−G′, A_2 = c−G′ and B_1 = cos ψ, B_2 = −cos χ at the ends. The square 0.2 ≤ ψ, n ≤ 1.5708 is divided until Θ < 0 is certain on every box; boxes with n ≥ ψ or sin ψ > 2−12m are left out; if a box meets c = G′, both formulas for ϱ(c) are tested.

**Proposition A10.** Let K be as in A.1. Then G < G_0 := 0.42788.
*Proof.* Suppose G ≥ G_0. By Proposition A9 n < 0.2, so ψ−χ < 0.4. By (1.1) S ≤ 2−3G_0 and (3G_0+S)/2 ≤ Y ≤ 1. Lemma A2 and Lemma A8, both with τ = 0 and G′ = G_0, and Lemma A6 with χ = ψ, c = S give
 0 ≤ (G−G_0)|K| = ∫∫_K(y−G_0)dx dy ≤ Ω(S) := ϱ(−S)+ϱ(S)+(2/3)S²√(1−S²),
where ϱ is taken with G′ = G_0. This contradicts
 **[P: `cert_N121_ds.py`]** *Ω(S) < 0 for 0 ≤ S ≤ 2−3G_0 = 0.71636.* ∎
The margin is small at S = 0: the program proves Ω(0) = −1.0008…·10^{−5} and Ω″ < −0.30 on [0,0.1]; since Ω′(0) = 0 (for S < G_0 the function S ↦ ϱ(−S)+ϱ(S) is even), Ω < 0 on [0,0.1]; on [0.0999,0.71635] it proves Ω < −0.0016 by the mean value form on 620 intervals, and it treats the last interval [0.7163,0.71636] separately, because there the argument (3G_0+S)/2 comes to 1. (Proposition A10 says that the centroid of a planar convex body is at most 0.42788·R from the circumcentre. The best constant 0.42787… is a theorem of Yu. G. Dutkevich (Mat. Zametki 19 (1976), 161–164; English translation in Math. Notes 19 (1976), 97–99) and P. R. Scott (Quart. J. Math. Oxford (2) 40 (1989), 111–117); it is not used here.)

## A.6. Two ranges that are done by hand

By A.5 from now on **4m ≤ G < 0.42788 and n < 0.2.**

**Lemma A11 (S small).** If S ≤ 0.05, then Y ≥ 1.83G−0.84S.
*Proof.* Let w(y) be the length of K∩{height y} and z = (z_1,Y) ∈ K a highest point. The points of [p,z] and of [q,z] at the height S have the first coordinates cos ψ−(cos ψ−z_1)·2S/(Y+S) and −cos χ+(z_1+cos χ)·(S−c)/(Y−c). Since |z_1| ≤ 1, both numbers cos ψ−z_1 and z_1+cos χ are ≤ 2, and their sum is ≤ 2; the two quotients lie in [0,2S/(Y+S)], because c ≥ −S. If both numbers are ≥ 0, the two corrections add up to at most 2·2S/(Y+S); if one is negative, its correction helps, and the other one is at most 2·2S/(Y+S). So w(S) ≥ cos ψ+cos χ−4S/(Y+S) ≥ 2√(1−S²)−4S/(Y+S). By (1.1) Y ≥ (3·0.3354+S)/2 > 0.503+S/2; the last expression decreases in S, and at S = 0.05 it is > 1.99−0.2/0.578 > 1.6.

Put κ = 0.5425 and v(t) = w(S+t(Y−S)), 0 ≤ t ≤ 1. v is concave, 0 ≤ v ≤ 2 and v(0) ≥ 1.6. *Claim: ∫₀¹(t−κ)v(t)dt ≤ 0.* Let k = (v(κ)−1.6)/κ ≤ 0.4/κ. By concavity and v(0) ≥ 1.6 we have v(t) ≥ 1.6+kt for t ≤ κ and v(t) ≤ 1.6+kt for t ≥ κ; and v ≤ 2. For t ≤ κ also 1.6+kt ≤ 2 if k ≥ 0, and always if k < 0. So the integral is at most Ψ = ∫₀¹(t−κ)min{1.6+kt,2}dt. If k ≤ 0.4, then Ψ = 1.6(½−κ)+k(⅓−κ/2) ≤ −0.068+0.4·0.0621 < 0. If 0.4 < k ≤ 0.4/κ, put t_0 = 0.4/k ∈ [κ,1); then Ψ = 1−2κ−0.4∫₀^{t_0}(1−t/t_0)(t−κ)dt = −0.085+0.4(κt_0/2−t_0²/6) ≤ −0.085+0.4·3κ²/8 < −0.04. This proves the claim.
The part of K below the height S contributes ≤ 0 to ∫∫_K(y−S), so (G−S)|K| ≤ ∫_S^Y(y−S)w dy = (Y−S)²∫₀¹tv dt ≤ κ(Y−S)²∫₀¹v dt = κ(Y−S)∫_S^Yw dy ≤ κ(Y−S)|K|. Hence Y ≥ S+(G−S)/κ ≥ 1.8433G−0.8434S ≥ 1.83G−0.84S, because 0.0133G > 0.0034S. ∎

**Lemma A12 (S near 1).** If S ≥ 0.93 (and n < 0.2), then L > G/m.
*Proof.* Let S = cos β, Y = cos γ. By (1.1) Y > S, so 0 ≤ γ < β ≤ arccos 0.93 < 0.3764. Let z = (z_1,cos γ) ∈ K be a highest point, |z_1| ≤ sin γ. By (Q2) L ≥ |p−q|+|q−z|+|z−p|.
*(a) q may be replaced by −p.* For χ ≤ χ′ ≤ ψ let f(χ′) = |p−q_{χ′}|+|q_{χ′}−z|, n′ = (ψ−χ′)/2, and let ζ′ be the angle between the tangent vector (sin χ′,cos χ′) and z−q_{χ′}. Then f′(χ′) = sin n′−cos ζ′. As in Step 3(i) of Lemma A8 (q_{χ′} lies below the height Y, because sin χ′ ≤ S < Y) ζ′ ≤ ½(π−χ′−arcsin Y), and here arcsin Y = π/2−γ, χ′ = ψ−2n′ = π/2−β−2n′; so ζ′ ≤ n′+(β+γ)/2 < 0.58, cos ζ′ > 0.83 > sin 0.2 ≥ sin n′. So f decreases, and f(χ) ≥ f(ψ). Since |p−q_ψ| = 2, L ≥ 2+h(z_1) with h(x) = |(x,cos γ)−q_ψ|+|(x,cos γ)−p|, p = (sin β,−cos β), q_ψ = −p.
*(b) z_1 may be replaced by −sin γ.* h is convex. At x = −sin γ the two distances are 2sin((β−γ)/2) and 2cos((β−γ)/2), and
 h′(−sin γ) = (sin β−sin γ)/(2sin((β−γ)/2))−(sin β+sin γ)/(2cos((β−γ)/2)) = cos((β+γ)/2)−sin((β+γ)/2) > 0,
because (β+γ)/2 < π/4. So h increases on [−sin γ,sin γ]. With θ = (β−γ)/2 we get L ≥ 2+2sin θ+2cos θ.
*(c)* By (1.1) 3G ≤ 2Y−S = 2cos γ−cos β, and 1/(3m) = π/(3C_*) < 3.9744. So it suffices to show
 Δ := 2+2sin θ+2cos θ−3.9744(2cos γ−cos β) > 0 for γ ≥ 0, θ ≥ 0, γ+2θ = β ≤ 0.3764.
Use sin θ ≥ θ−θ³/6, cos θ ≥ 1−θ²/2, cos γ ≤ 1−γ²/2+γ⁴/24, cos β ≥ 1−β²/2, γ⁴/12 ≤ 0.00168 and β²/2−γ² = 4θ²−½(γ−2θ)². This gives
 Δ ≥ 0.0189+2θ−θ²−θ³/3−3.9744[4θ²−½(γ−2θ)²].
For θ ≤ 0.1 drop the square: Δ ≥ 0.0189+2θ−16.9θ²−θ³/3; the right side is concave, 0.0189 at θ = 0 and > 0.04 at θ = 0.1. For 0.1 ≤ θ ≤ 0.1882 we have γ ≤ 0.3764−2θ < 2θ, so (γ−2θ)² ≥ (4θ−0.3764)² and 4θ²−½(4θ−0.3764)² ≤ −4θ²+1.5056θ−0.0708. With θ³/3 < 0.0023 this gives Δ ≥ 0.2979−3.984θ+14.897θ², which is positive for all θ, since 3.984² = 15.87… < 4·14.897·0.2979 = 17.75…. ∎

## A.7. The remaining range

By A.5 and A.6 the following range remains:
 (7.1) 4m ≤ G < 0.42788, 0 ≤ S < 0.93, (3G+S)/2 ≤ Y ≤ 1, n < 0.2, and Y ≥ 1.83G−0.84S if S ≤ 0.05.
For these triples (S,G,Y) we choose τ ∈ (0,0.4), g_r and g_l with W ≤ 0. For G ∈ [4m,0.42788] put τ(G) = τ_*−0.3(G−G_*), and for 0 ≤ S ≤ 0.305
 y_2^±(S,G) = G+τ+√((G+τ)²−G²+¼(G±S)²+2(g_*±0.02S)), τ = τ(G).

**Lemma A13.** Let 4m ≤ G ≤ 0.42788, 0 ≤ S ≤ 0.3, y_2^+(S,G) ≤ Y ≤ 1. Take τ = τ(G) and mode (C) on both sides with g_0 = g_*+0.02S on the right (s = −S) and g_0 = g_*−0.02S on the left (s = S). This is admissible, and W(S,G,Y) ≤ 0, with equality only for S = 0, G = G_*, Y = 1.
*Proof.* *(a) Admissibility.* We have 0.1234 < τ(G) < 0.1513 and −0.0561 < g_0 < −0.0439, so −τ < g_0 < 0. The function 2Gτ(G)+τ(G)² of G has the second derivative −1.2+0.18 < 0, so its minimum is attained at an end of [4m,0.42788]; the values there are 0.1243… and 0.1209…. As (G+τ)²−G² = 2Gτ+τ², the radicand is at least q²+0.1209−0.1122 > q² with q = (G±S)/2. So y_2^± > G+τ+q > G+q = y_1. The radicand is larger for the upper sign, so y_2^− ≤ y_2^+ ≤ Y.
*(b) Dependence on Y.* Both functions g end with −τy; so the mismatch term is 0, and Y enters only through the upper limits: W(S,G,Y) = W(S,G,1)−2∫_Y^1(y−G−2τ)√(1−y²)dy. By **[P: `cert_N121_centroid.py`, Part 2, second output]** *y_2^+ > G+2τ and y_2^± < 1 on the whole range 0 ≤ S ≤ 0.305, 4m ≤ G ≤ 0.42788.* So W(S,G,Y) ≤ W(S,G,1), with equality only for Y = 1.
*(c) S = 0.* W_1(G) := W(0,G,1) = B(G,τ(G),g_*)+τ(G)G/m with the B of A.3. At G_* B = −τ_*L_* and G_*/m = L_*, so W_1(G_*) = 0. By Lemma A7 (κ_0 = 0 at the solution) W_1′(G_*) = −|K_*|+0.3L_*−0.3G_*/m+τ_*/m = −|K_*|+τ_*L_*/G_* = 0 by (E3). **[P: `cert_N121_centroid.py`, Part 1]** *W_1″ < −4.7 on [4m,0.42788].* So W_1(G) < 0 for G ≠ G_*.
*(d) S > 0.* **[P: `cert_N121_centroid.py`, Part 2, first output]** *S^{−1}∂W(S,G,1)/∂S ≤ −0.04 for 0 < S ≤ 0.305, 4m ≤ G ≤ 0.42788.* So W(S,G,1) < W_1(G) ≤ 0 for 0 < S ≤ 0.3. ∎

*The formula of Part 2.* Let 𝔅(s,g_0) be the 𝔅 of Lemma A4 in mode (C) with Y = 1 and fixed G, τ, for s < G; r_0 = √(τ²−g_0²), a = G−s, and
 N(s,g_0) = x_0+(3a/2)g_0/r_0+∫_{y_1}^{y_2}g(τ²−g²)^{−1/2}dy−√(1−y_2²), Q(s,g_0) = ∫_{y_1}^{y_2}τ²(τ²−g²)^{−3/2}dy.
As in Lemma A7 (now ∂g/∂s = −a/4 on [y_1,y_2], ∂y_1/∂s = −½, ∂y_2/∂s = −(a/4)/(y_2−G−τ)) one finds
 ∂𝔅/∂g_0 = N, ∂𝔅/∂s = −g_0s/x_0+ax_0+(3/8)a²(s/x_0+g_0/r_0)+r_0−(a/4)N,
 ∂N/∂g_0 = (3a/2)τ²/r_0³+Q, ∂N/∂s = −s/x_0−g_0/r_0−(a/4)Q.
W(S,G,1) = 𝔅(−S,g_*+0.02S)+𝔅(S,g_*−0.02S)+(2/3)S²√(1−S²)−2τ+τG/m. Differentiate, and write C = √(1−S²), k = 0.02, g_{r,l} = g_*±kS, r_{r,l} = √(τ²−g_{r,l}²), N_r = N(−S,g_r), N_l = N(S,g_l):

 (7.2) S^{−1}∂W/∂S = −2g_*/C−2C+¾(G²+S²)/C+(3/8)S^{−1}[(G−S)²g_l/r_l−(G+S)²g_r/r_r]+S^{−1}(r_l−r_r)+(¼G+k)S^{−1}(N_r−N_l)+¼(N_r+N_l)+(4/3)C−(2/3)S²/C.
The three quotients are evaluated without division by a small number: r_l²−r_r² = 4g_*kS, so S^{−1}(r_l−r_r) = 4g_*k/(r_l+r_r); by the mean value theorem S^{−1}(g_l/r_l−g_r/r_r) = −2kτ²(τ²−g_m²)^{−3/2} with some g_m ∈ [g_l,g_r], so the bracket is −2k(G²+S²)τ²(τ²−g_m²)^{−3/2}−2G(g_l/r_l+g_r/r_r); and for S ≤ 0.04 S^{−1}(N_r−N_l) = −2ν′(σ) with ν(σ) = N(σ,g_*−kσ) and some |σ| ≤ S. In ball arithmetic g_m and σ are balls that contain the whole interval. As functions of y the integrand of N is concave and the one of Q convex (g ≤ 0 is concave in y; g ↦ g(τ²−g²)^{−1/2} is increasing and concave, g ↦ τ²(τ²−g²)^{−3/2} decreasing and convex for g ≤ 0); so each integral lies between its trapezoidal and its midpoint sum. The range is covered by 47·61 boxes in (G,S).

**Lemma A14 [P: `cert_N121_centroid_boxes.cpp`, Parts 3 and 4].** *Let 0 ≤ S ≤ 0.93, 4m ≤ G ≤ 0.42788, (3G+S)/2 ≤ Y ≤ 1, and suppose that neither (S ≤ 0.05 and Y < 1.83G−0.84S) nor (S ≤ 0.3 and Y ≥ y_2^+(S,G)). Then there are τ ∈ (0,0.4) and functions g_r, g_l as in Lemma A5 with W(S,G,Y) < 0.*
*How it is proved.* The variables are S, u = 1−(3G+S)/2 ≥ 0 and λ ∈ [0,1] with Y = 1−u(1−λ); so G = (2−S−2u)/3, and λ = 0, 1 are the smallest and the largest Y. The range is divided into boxes. On every box τ, the two numbers g_0 and the two modes are constant; they come from a search in floating point, for which nothing has to be proved, because every admissible choice gives a true inequality. The program then checks on the whole box, in interval arithmetic with outward rounding, that 0 < τ < 0.4, that the modes are admissible (−τ < g_0 ≤ 0; y_2 real and y_1 ≤ y_2 ≤ Y in mode (C), g(Y) ≥ −τ in mode (F), S ≥ G+τ in mode (A)), and that W < 0. For this the integrals ∫√(τ²−g²)dy are bounded from below by trapezoidal sums with six subintervals: on [y_1,e] g ≤ 0 is a concave function of y and g ↦ √(τ²−g²) is increasing and concave for −τ ≤ g ≤ 0, so the integrand is concave. The other integrals have the closed forms (5.1). Without the mismatch term |g_r(Y)−g_l(Y)|√(1−Y²) the bound is a C¹ function of (S,u,λ) (for y > 1, which occurs only in the rounding margins, the functions (5.1) are continued by 0), and it is estimated by its value at the centre plus the enclosure of its gradient on the box times the half-widths. In the mismatch term the difference g_r(Y)−g_l(Y) is enclosed in the same way, and √(1−Y²) is replaced by its value at the smallest Y of the box. If a box meets S = G, both formulas for the left side (s < G and s ≥ G) are proved. A box is left out only if it lies completely in one of the two excluded sets or outside of 4m ≤ G ≤ 0.42788. The comparisons with G and Y have a margin of 10^{−9} on the safe side, and the boxes cover G ≥ 4m−10^{−10}, although 4m is only known up to 10^{−11}. In S the boxes end at 0.05 and 0.30 up to rounding errors < 10^{−14}; this does no harm, because the next boxes begin there. 19386 boxes, no failure.

## A.8. End of the proof of Theorem A

Let K be as in A.1, G ≥ 4m. By Propositions A9, A10 and Lemma A12 we may assume (7.1) (if S ≥ 0.93, then L > G/m; if S ≤ 0.05, then Y ≥ 1.83G−0.84S by Lemma A11). Choose τ, g_r, g_l for the triple (S,G,Y) by Lemma A13 if S ≤ 0.3 and Y ≥ y_2^+(S,G), and by Lemma A14 otherwise. In both cases 0 < τ < 0.4 and W(S,G,Y) ≤ 0. Then
 (8.1) −τL = J_{G,τ}(K) ≤ J_{G,τ}(K∩H) ≤ sup{J_{G,τ}(K″): K″ ∈ 𝒦(ψ)} ≤ W(S,G,Y)−τG/m ≤ −τG/m:
the equality is A.1(e), the first inequality is Lemma A2, the second one Lemma A8 (with G′ = G, χ_0 = χ, K′ = K∩H; ψ−χ = 2n < 0.4), the third one Lemma A5. So L ≥ G/m, that is |c(K)−o(K)| = G ≤ mL(K) = C_*w̄(K) by (Q1).

*Equality.* Let G = mL. If c(K) = 0 or G < 4m or S ≥ 0.93, the inequality is strict; so (8.1) applies, and all its inequalities are equalities; in particular W(S,G,Y) = 0. By Lemmas A13 and A14 S = 0, G = G_*, Y = 1. Then ψ = 0 and χ = 0, so p = (1,0), q = (−1,0), H is the upper half-plane, and τ = τ_*, g_r = g_l = g with the function g of 0.2 for (G_*,τ_*,g_*), followed by −τ_*y on [y_2,1]. By Lemma A2 K ⊂ H, so K ∈ 𝒦(0), and Lemma A5 holds for K′ = K with equality. Therefore Lemma A4 holds with equality for the two boundary functions ξ, η of K. As |g| < τ_* on [0,1), equality in (2.2) gives ξ′ = g(τ_*²−g²)^{−1/2} for almost all y ∈ [0,1]. With ξ(0) = 1 this means ξ = ξ_* on [0,y_2], and on [y_2,1] ξ′ = −y/√(1−y²); since ξ_*(y_2) = √(1−y_2²), ξ = ξ_* on [0,1]. In the same way η = ξ_*. So K = K_*. We used a rotation, a reflection and a scaling in A.1; so equality holds only for the bodies similar to K_*, and by A.3(e) it holds for them. ∎

## A.9. Overview of the cases, programs

| Case (G ≥ 4m) | Settled by |
|---|---|
| n ≥ 0.2 | Proposition A9 [P: centroid, Part 5]: impossible |
| G ≥ 0.42788 | Proposition A10 [P: ds]: impossible |
| n < 0.2, S ≥ 0.93 | Lemma A12, by hand: L > G/m |
| S ≤ 0.05, Y < 1.83G−0.84S | Lemma A11, by hand: impossible |
| S ≤ 0.3, Y ≥ y_2^+(S,G) | Lemma A13 [P: centroid, Parts 0, 1, 2] |
| all other cases with n < 0.2, S < 0.93, G < 0.42788 | Lemma A14 [P: boxes, Parts 3, 4] |

| Program | Arithmetic | Expected output | Time (processor) |
|---|---|---|---|
| `python3 cert_N121_centroid.py` | balls, 80 bits | "Part 0: True … C = [0.26349020013 +/- 6.57e-12]", "Part 1: True 40 intervals, second derivative <= -4.788", "Part 2: True 2867 boxes, W_S/S <= -0.049", "Part 5: True 2097 boxes", last line "all parts proved" | 4–11 s |
| `python3 cert_N121_ds.py` | balls, 80 bits | "Om(0) = [-1.0008299e-5 …]", "Om''<0 on [0,.1]: True max -0.302", "Om<0 on [.0999,.71635]: True max -0.0016…", "last piece: … True", last line "all parts proved" | 1 s |
| `g++ -O2 -frounding-math -ffp-contract=off cert_N121_centroid_boxes.cpp ; ./a.out 0 .93 93` | intervals, double precision, outward rounding | "Parts 3, 4 on S in [0,0.93]: proved, 19386 boxes, 0 failures" | 10–31 s |

The two Python programs print "all parts proved" at the end only if every single check was certain (in `cert_N121_ds.py` this includes Ω(0) < 0), and otherwise "NOT PROVED"; the C++ program says "NOT PROVED" in its last line if a box fails. The three programs were run from the copies in `code/` on 29 December 2026, 22:57–22:59 PT, one thread each, with these results (the processor times give the range of three runs on this evening). In the programs R stands for ϱ, Om for Ω, Bd for 𝔅, `gs`, `ts`, `Gs` for g_*, τ_*, G_*, and the constant m is the ball of Part 0 (in the C++ program the interval [0.26349020012,0.26349020014]/π).

# Part B. Steiner point and centroid of the boundary, diameter and circumradius

*Plan.* By Lemma B1 2π⟨c(∂K)−s(K),e_2⟩ is an integral over the tangent angle φ as a function of the arc length. We split ∂K into an arc D around the lowest point, on which |φ| ≤ q, and the rest U. On U the integrand is replaced by its pointwise maximum F_k; the numbers k and μ act as Lagrange multipliers for the two conditions (B.3), which say that ∂K is closed (Section B.3). On D the integral is a mean value over pairs of points and is compared with the distance of the end points of D, which is ≤ diam K (Sections B.4, B.5). The length t of D and the numbers q and k are taken from a fixed path in the (t,q)-plane; it contains a suitable point for every K for which the arc {|φ| ≤ π/2} is longer than 0.372, and the other bodies are settled directly (Section B.6).

*Notation.* Part B does not use the symbols of Part A; letters that occur in both parts (S, χ, t, q, k, W, P, M, N, A, m, …) are defined anew. Numbers in brackets, such as (B.3), are formulas; B.3 without brackets is a section, and B3 a lemma.

## B.0. The constants and the body K_D

For χ ∈ (0,π/2) let A(χ) = artanh(sin χ) (so A′ = 1/cos χ), and
 k(χ) = (π−χ−sin χ)/(A(χ)+tan χ), t(χ) = 1−(χ+k(χ)tan χ)/π.
By the definition of k(χ) also t(χ) = (sin χ+k(χ)A(χ))/π. For k ≥ 0 let
 H_k(χ) = ½k²(tan χ/cos χ+A(χ))−sin χ, and V(χ) = H_{k(χ)}(χ)/π+(1−k(χ))t(χ).
k(χ) is positive and strictly decreasing, because the numerator is > π/2−1 and decreases, and the denominator is positive and increases. Put
 (B.1) Γ = max{V(χ)/t(χ): 0.7 ≤ χ ≤ 1.2}, C_D = Γ/(2π).
By (P2) in B.6 and Lemma B8 the maximum is attained at exactly one point χ_D, 1.02531 < χ_D < 1.025314, and 0.254958347 < Γ < 0.2549583472, so C_D = 0.0405778812…. Put k_D = k(χ_D) = 0.4317…, t_D = t(χ_D) = 0.4471….

**The body K_D** has perimeter 1. Its boundary consists of the chord [−t_D/2,t_D/2]×{0} and of an arc over the chord, symmetric to the axis {x_1 = 0}: if ∂K_D is traversed counterclockwise, the tangent has the angle 0 on the chord and the angle π+χ on the arc, where χ runs from −χ_D to χ_D, and the point with the angle π+χ has the arc length (χ+k_D tan χ)/(2π) from the midpoint of the arc (negative for χ < 0). *This is the boundary of a planar convex body by (Q5):* the tangent angle increases from 0 over the arc to 2π, with two jumps π−χ_D ∈ (0,π) at the ends of the chord. The arc has the length (χ_D+k_D tan χ_D)/π = 1−t_D. The curve is closed: the arc is symmetric, and its horizontal extension is
 (1/2π)∫_{−χ_D}^{χ_D}cos χ(1+k_D/cos²χ)dχ = (sin χ_D+k_DA(χ_D))/π = t_D.

## B.1. The integral formula

Let K be a planar convex body. By scaling we may assume L(K) = 1, and by rotation it suffices to estimate ⟨c(∂K)−s(K),u⟩ for the vector u = e_2: if ⟨c(∂K)−s(K),u⟩ ≤ C_D·diam K for every K and u = e_2, then for all unit vectors u, hence |c(∂K)−s(K)| ≤ C_D·diam K. Let z(σ) = (z_1(σ),y(σ)), σ ∈ ℝ, be the parametrization of ∂K by arc length, counterclockwise, with period 1, and φ(σ) the angle of the tangent; by (Q5) φ is nondecreasing, φ(σ+1) = φ(σ)+2π, and z′ = (cos φ,sin φ) almost everywhere.

**Lemma B1.** 2π⟨c(∂K)−s(K),e_2⟩ = ∫₀¹(φ(σ)−2πσ)sin φ(σ)dσ. *The value does not change if σ or φ is replaced by σ+const, φ+2πj, j ∈ ℤ.*
*Proof.* Let ν(θ) = (cos θ,sin θ) and h(θ) = h_K(ν(θ)). h is Lipschitz, being the maximum of the functions θ ↦ ⟨z,ν(θ)⟩, z ∈ K; so it is differentiable for almost every θ. For such a θ every z ∈ K with ⟨z,ν(θ)⟩ = h(θ) also satisfies ⟨z,ν′(θ)⟩ = h′(θ), because ⟨z,ν(·)⟩ ≤ h with equality at θ. So there is exactly one boundary point Z(θ) with the outer normal ν(θ), and Z = hν+h′ν′. Partial integration gives ∫₀^{2π}Z dθ = ∫(hν+h′ν′)dθ = ∫(hν−hν″)dθ = 2∫hν dθ = 2πs(K). The outer normal at z(σ) has the angle φ(σ)−π/2. Substituting θ = φ−π/2 (an edge is one value of θ, a corner is an interval of θ on which Z is constant) we get 2πs(K) = ∫_{[0,1)}z dφ, a Stieltjes integral with the continuous function z. Therefore
 2π⟨c(∂K)−s(K),e_2⟩ = ∫₀¹y d(2πσ−φ) = [y(2πσ−φ)]₀¹−∫₀¹(2πσ−φ)y′dσ.
The boundary term is 0, because y and 2πσ−φ have period 1; and y′ = sin φ. The last statement holds because ∫₀¹sin φ dσ = 0. ∎

## B.2. An arc D around the lowest point

φ is defined outside a countable set of points; all statements about φ are meant there. Fix q ∈ [0,π/2]. We call a closed arc D of ∂K with the length t = |D| > 0 *q-admissible* if, with σ = 0 in the middle of D and a suitable normalization φ+2πj, −q ≤ φ ≤ q on D = [−t/2,t/2] and q ≤ φ ≤ 2π−q on the rest U = [t/2,1−t/2] of ∂K. (For q = 0 this means that D is contained in the edge with φ = 0, the bottom edge of K.) On D put θ = φ ∈ [−q,q], on U put
 χ = φ−π ∈ [−(π−q),π−q], x = 2π(σ−½) ∈ [−X,X], X = π(1−t).
Then φ−2πσ = χ−x and sin φ = −sin χ on U. With Lemma B1
 (B.2) W := 2π⟨c(∂K)−s(K),e_2⟩ = ∫_U(x−χ)sin χ dσ+∫_D(θ−2πσ)sin θ dσ,
and since ∂K is closed (∫₀¹cos φ dσ = ∫₀¹sin φ dσ = 0),
 (B.3) ∫_Ucos χ dσ = ∫_Dcos θ dσ, ∫_Usin χ dσ = ∫_Dsin θ dσ.
In B.2–B.5 K, q and a q-admissible arc D with t ≤ ½ are fixed, and k ≥ 0 is a parameter.

## B.3. The estimate on U

**Lemma B2.** For k ≥ 0 and x ∈ ℝ let F_k(x) = max_{|χ| ≤ π/2}[(x−χ)sin χ−(1−k)cos χ]. For k > 0 the maximum is attained only at the solution χ_k(x) ∈ (−π/2,π/2) of χ+k tan χ = x, and F_k(x) = k/cos χ_k−cos χ_k. For k = 0 it is attained only at χ_0(x) = min{max{x,−π/2},π/2}, and F_0(x) = −cos x for |x| ≤ π/2, F_0(x) = |x|−π/2 for |x| ≥ π/2. In all cases F_k is even, convex and C¹, F_k′(x) = sin χ_k(x), and sin χ_k is odd, nondecreasing on ℝ, and concave on [0,∞).
*Proof.* The derivative of the bracket with respect to χ is cos χ·(x−χ−k tan χ). For k > 0 the function χ+k tan χ increases from −∞ to ∞ on (−π/2,π/2), so the derivative changes its sign once, from + to −. At the maximum x−χ = k tan χ, and the bracket is k sin²χ/cos χ−(1−k)cos χ = k/cos χ−cos χ. For k = 0 the claim is immediate. The bracket is an affine function of x for every χ, so F_k is convex, and since the maximum point is unique and continuous in x, F_k is C¹ with F_k′(x) = sin χ_k(x). It is even, because (x,χ) ↦ (−x,−χ) does not change the bracket. For k > 0 and x ≥ 0 let C = cos χ_k(x); then (sin χ_k)′ = C/(1+k/C²) = C³/(C²+k), which increases with C, so it decreases in x. For k = 0 sin χ_0 = sin x up to π/2 and = 1 afterwards. ∎

**Lemma B3.** Let k ≥ 0 and
 (∗) (1−k)cos q ≤ (π/2−q)sin q.
Then (x−χ)sin χ−(1−k)cos χ ≤ F_k(x) for all x ∈ ℝ and |χ| ≤ π−q. For π/2 < |χ| ≤ π−q equality holds for at most two values of x.
*Proof.* For |χ| ≤ π/2 this is the definition; so for q = π/2 there is nothing more to prove. Let q < π/2. By symmetry let χ = π−q′, q ≤ q′ < π/2. Then the left side is (x−π+q′)sin q′+(1−k)cos q′. Let Δ(x) be F_k(x) minus this. Δ is convex, Δ′(x) = sin χ_k(x)−sin q′, and Δ′ vanishes where χ_k(x) = q′, that is, only at x = q′+k tan q′. There F_k(x) = (x−q′)sin q′−(1−k)cos q′, so
 min Δ = (π−2q′)sin q′−2(1−k)cos q′ = 2cos q′·[(π/2−q′)tan q′−(1−k)].
With y = π/2−q′ we have (π/2−q′)tan q′ = y/tan y, which decreases in y ∈ (0,π/2] and so increases strictly in q′. By (∗) (π/2−q)tan q ≥ 1−k. So min Δ ≥ 0, and min Δ > 0 for q′ > q. Hence equality is possible only for q′ = q, and only at one x; the other sign of χ gives a second value. ∎
(For q = 0 the condition (∗) is k ≥ 1.)

Let X = π(1−t) ≥ π/2 as in B.2 and put
 S = sin χ_k(X) > 0, U_k(t) = (1/2π)∫_{−X}^XF_k(x)dx, ς = sin θ on D,
and let 𝐄 be the mean value over D with respect to dσ/t. We shall need the condition
 (∗∗) sin q ≤ S.

**Lemma B4.** Let (∗) and (∗∗) hold. Then
 (B.4) ∫_U(x−χ)sin χ dσ ≤ U_k(t)+(1−k)t𝐄[cos θ]−(πt²/2S)(𝐄ς)².
Moreover U_k(t) = H_k(χ_k(X))/π for k > 0, and U_0(t) = −1/π+(π/2)(½−t)².
*Proof.* Let μ ∈ ℝ. On U we have |χ| ≤ π−q, so by Lemma B3 with x+μ in the place of x
 (x−χ)sin χ = [(x+μ−χ)sin χ−(1−k)cos χ]+(1−k)cos χ−μ sin χ ≤ F_k(x+μ)+(1−k)cos χ−μ sin χ.
Integrate over U (dσ = dx/2π) and use (B.3):
 ∫_U(x−χ)sin χ dσ ≤ Φ(μ)+(1−k)t𝐄[cos θ]−μt𝐄ς, Φ(μ) = (1/2π)∫_{−X}^XF_k(x+μ)dx.
Φ is even, Φ(0) = U_k(t), and for 0 ≤ μ ≤ X, since sin χ_k is odd,
 Φ′(μ) = (1/2π)[F_k(X+μ)−F_k(μ−X)] = (1/2π)∫_{μ−X}^{μ+X}sin χ_k(x)dx = (1/2π)∫_{X−μ}^{X+μ}sin χ_k(x)dx ≤ μS/π,
because sin χ_k is concave on [0,∞) and the interval has the midpoint X. So Φ(μ) ≤ U_k(t)+μ²S/(2π) for |μ| ≤ X. Choose μ = πt𝐄ς/S. This is allowed: |𝐄ς| ≤ sin q ≤ S gives |μ| ≤ πt ≤ π/2 ≤ X. Then μ²S/(2π)−μt𝐄ς = −πt²(𝐄ς)²/(2S). This is (B.4).
For k > 0 substitute x = χ+k tan χ, dx = (1+k/cos²χ)dχ: (k/cos χ−cos χ)(1+k/cos²χ) = k²/cos³χ−cos χ, and ∫₀^χcos^{−3} = ½(tan χ/cos χ+A(χ)). So ∫₀^XF_k dx = H_k(χ_k(X)). For k = 0 ∫₀^XF_0 dx = −1+½(X−π/2)². ∎

## B.4. The estimate on D, and pairs of points

**Lemma B5.** ∫_D(θ−2πσ)sin θ dσ = t𝐄[θ sin θ]−(π/2)t²𝐄|ς−ς′|, where ς, ς′ belong to two independent points of D.
*Proof.* θ is nondecreasing on D with values in [−q,q] ⊂ [−π/2,π/2], so ς = sin θ is nondecreasing in σ. Hence ∬_{D×D}|ς(σ)−ς(σ′)|dσdσ′ = 2∬_{σ>σ′}(ς(σ)−ς(σ′))dσdσ′ = 2∫_Dς(σ)[(σ+t/2)−(t/2−σ)]dσ = 4∫_Dσς dσ. So 2π∫_Dσς dσ = (π/2)t²𝐄|ς−ς′|. ∎

**Lemma B6.** Let P = πt/(2S), a = |ς−ς′|, ℓ(θ) = θ/sin θ−(1−k)/(1+cos θ), ℓ(0) = (1+k)/2 (the limit). Under (∗) and (∗∗)
 (B.5) W ≤ U_k(t)+(1−k)t+t sin²q·(ℓ(q)−P)⁺+t𝐄[½Pa²−PSa],
and the last term is ≤ 0. (For q = 0 the third term is 0.)
*Proof.* Add (B.4) and Lemma B5. Since πt²/(2S) = tP and (π/2)t² = tPS,
 W ≤ U_k(t)+(1−k)t+t{𝐄g(θ)−P(𝐄ς)²−PS𝐄a}, g(θ) = θ sin θ−(1−k)(1−cos θ).
*ℓ is even and nondecreasing on (0,π/2], and g = ℓ sin²θ.* The second statement follows from (1−cos θ)/sin²θ = 1/(1+cos θ). For the first one write ℓ = [θ/sin θ−1/(1+cos θ)]+k/(1+cos θ). The second summand is nondecreasing. The derivative of the first one is
 [(sin θ−θcos θ)(1+cos θ)²−sin³θ]/(sin²θ(1+cos θ)²),
and with sin²θ = (1−cos θ)(1+cos θ) the numerator is (1+cos θ)cos θ[2sin θ−θ(1+cos θ)] = (1+cos θ)²cos θ[2tan(θ/2)−θ] ≥ 0.
So g(θ) ≤ ℓ(q)sin²θ ≤ P sin²θ+(ℓ(q)−P)⁺sin²q for |θ| ≤ q. Since 𝐄ς²−(𝐄ς)² = ½𝐄a², (B.5) follows. Finally a ≤ 2sin q ≤ 2S, so ½Pa²−PSa ≤ 0. ∎

## B.5. The diameter

**Lemma B7.** Let (∗) and (∗∗) hold, 0 ≤ β ≤ 1 and Γβ sin q ≤ P(S−sin q). Then
 (B.6) W−Γ·diam K ≤ U_k(t)+(1−k)t−Γ[(1−β)/π+βt]+t sin²q·(ℓ(q)−P)⁺.
*Proof.* By (Q1) diam K ≥ w̄(K) = 1/π. The end points of D have the distance |∫_De^{iθ}dσ| = t|𝐄e^{iθ}| ≥ t|𝐄e^{iθ}|² = t𝐄cos(θ−θ′), where θ, θ′ belong to two independent points of D. So diam K ≥ (1−β)/π+βt𝐄cos(θ−θ′). With (B.5) it remains to show that for all θ, θ′ ∈ [−q,q]
 (B.7) M := ½Pa²−PSa+Γβ(1−cos(θ−θ′)) ≤ 0.
For q = 0 M = 0. Let q > 0, δ = |θ−θ′|/2, b = |θ+θ′|/2. Then b+δ = max{|θ|,|θ′|} ≤ q, a = 2cos b sin δ, 1−cos(θ−θ′) = 2sin²δ, and
 M = 2sin δ·[P cos²b sin δ−PS cos b+Γβ sin δ].
For fixed δ the bracket is a convex function of cos b, and b runs through [0,q−δ]; so it suffices to consider b = 0 and b = q−δ. By assumption Γβ ≤ P(S/sin q−1).
 *b = 0:* the bracket is (P+Γβ)sin δ−PS ≤ PS sin δ/sin q−PS ≤ 0.
 *b = q−δ:* sin δ = sin(q−b) = sin q cos b−cos q sin b, so cos b−sin δ/sin q = cot q·sin b ≥ 0. The bracket is at most
 P[(cos²b−1)sin δ−S(cos b−sin δ/sin q)] = −P[sin²b sin δ+S cot q sin b] ≤ 0. ∎
*Addition.* If Γβ sin q < P(S−sin q) and θ ≠ θ′, then M < 0, because in both cases the bracket is then smaller by a positive multiple of sin δ.

## B.6. The choice of (t,q) and k; end of the proof of the inequality

**(a) Which pairs (t,q) occur.** Let z_0 be a lowest point of K, and let φ be normalized near z_0 so that −π ≤ φ ≤ 0 before z_0 and 0 ≤ φ ≤ π after z_0. For 0 ≤ q ≤ π/2 the sets {|φ| < q} and {|φ| ≤ q} are arcs around z_0 (possibly empty or a point), because φ is monotone. Let N(q−) and N(q) be their lengths (N(0−) = 0). N is nondecreasing and continuous from the right on [0,π/2), N(q−) is its limit from the left, N(π/2) > 0 (on this arc x_1 increases from its minimum on K to its maximum), and N(0) < ½, because an edge is shorter than the rest of ∂K. *If 0 < t and N(q−) ≤ t ≤ N(q), then there is a q-admissible arc of length t:* {|φ| ≤ q} arises from {|φ| < q} by adding the edges with φ = q and φ = −q (if they exist), so there is an arc D ∋ z_0 of length t with {|φ| < q} ⊂ D ⊂ {|φ| ≤ q}. After D we have φ ≥ 0 and |φ| ≥ q, so φ ≥ q; in the same way φ ≤ −q before D. (For q = 0 D is a part of the bottom edge that contains z_0.)

**(b) A path.** Let k_2 = k(1.2) = 0.2377…, t_2 = t(1.2) = 0.4233…, and q_2 = 0.746; this number satisfies (∗) for k = k_2 by (P1) below. For 0 < k < 1 let q_min(k) be the smallest q ∈ [0,π/2] with (∗); since (π/2−q)tan q increases strictly from 0 to the limit 1 on [0,π/2) (proof of Lemma B3), q_min(k) is the solution of (π/2−q)tan q = 1−k, and (∗) holds exactly for q_min(k) ≤ q ≤ π/2. For k ≥ 1 let q_min(k) = 0. q_min is continuous and nonincreasing in k. Consider the following path in the (t,q)-plane, with a number k at each point of its pieces (where two pieces with different k meet, either k may be used):
- II: t = 0.372, q decreases from π/2 to q_2, k = 1−(π/2−q)tan q (k = 0 for q = π/2);
- II′: q = q_2, t increases from 0.372 to t_2, k = k_2;
- II″: t = t_2, q decreases from q_2 to q_min(k_2), k = k_2;
- III: χ decreases from 1.2 to 0.7, t = t(χ), q = q_min(k(χ)), k = k(χ);
- IV: q = 0, t increases from t(0.7) = 0.4774… to ½, k = 1.

By (P1) below t(χ) is strictly decreasing on [0.7,1.2], and k(χ) decreases; so along the whole path t does not decrease and q does not increase. k(0.7) = 1.118… > 1, so q = 0 at the end of III. (∗) holds at every point of the path: with equality on II and III (as long as k ≤ 1), by the choice of q_2 on II′, by q ≥ q_min(k_2) on II″, and because k = 1 on IV.

**(c) The point of K on the path.** Let (t(s),q(s)), 0 ≤ s ≤ 1, run through the path from (0.372,π/2) to (½,0), and let N(π/2) > 0.372. The set {s: t(s) < N(q(s))} contains 0. Let s_0 be its supremum, t_0 = t(s_0), q_0 = q(s_0). There are s_n ≤ s_0 in this set with s_n → s_0; then q(s_n) ≥ q_0, q(s_n) → q_0, and since N is continuous from the right (for q_0 = π/2 we have q(s_n) = q_0), t_0 ≤ N(q_0). In particular s_0 < 1, because t(1) = ½ > N(0). For s > s_0 we have t(s) ≥ N(q(s)). If q(s) = q_0 for some s > s_0, then q = q_0 on [s_0,s], and t_0 ≥ N(q_0) ≥ N(q_0−). Otherwise q(s) < q_0 for all s > s_0, and s ↓ s_0 gives t_0 ≥ N(q_0−). By (a) there is a q_0-admissible arc D of length t_0. **So for every K with N(π/2) > 0.372 there is a point (t,q) of the path with a q-admissible arc of length t ≤ ½.** We use this arc and the number k of this point.

**(d) What is taken from the program** [P: plane_diam]. Let Γ_1 = 0.254958347, Γ_2 = 0.2549583472. (The program works on slightly larger intervals than those written here, so that the statements hold for the exact decimals.)
- (P1) On [0.7,1.2] t′(χ) < 0; 0.475 < t(0.7) < 0.48; k(0.7) > 1; 0.423 < t_2 < 0.424. For every χ ∈ [0.7,1.2] there is a q̂ that satisfies (∗) for k = k(χ), such that with S = sin χ, P = πt(χ)/(2S) and ℓ formed with k(χ)
 (B.8) q̂ < χ, ℓ(q̂) < P, Γ sin q̂ < P(S−sin q̂).
 For χ = 1.2 the number q_2 satisfies (∗) and (B.8).
- (P2) Let 𝒟(χ) = −[t(k/cos χ−cos χ)+H_k(χ)/π] with k = k(χ), t = t(χ). Then 𝒟 < 0 on [0.7,1.02531], 𝒟 > 0 on [1.025314,1.2], and V/t < Γ_2 on [1.02531,1.025314]; V/t > Γ_1 at χ = 1.02531212. With Lemma B8 this gives Γ_1 < Γ < Γ_2.
- (P3) For t = 0.372, q ∈ [q_2,1.5607], k = 1−(π/2−q)tan q: q < χ_k(X), and for some β ∈ [0,1] with Γβ sin q ≤ P(S−sin q) the right side of (B.6) is < 0.
- (P4) The same for q = q_2, k = k_2, t ∈ [0.372,t_2].
- (P5) 1−(π/2−q)tan q ≤ 5·10⁻⁵ for q ≥ 1.5607; π/2−1+5·10⁻⁵ < 0.186π; U_0(0.372)+0.372+10⁻⁴ < Γ/π; π/8−1/π < Γ/π; U_1(0.475) < 0.475Γ.

*How (P1), (P2) are computed.* By the definition of k(χ), πt = 𝒩/ℳ with 𝒩 = sin χ tan χ+(π−χ)A(χ), ℳ = A(χ)+tan χ; the program encloses 𝒩′ℳ−𝒩ℳ′. For (P2) we need the derivative of V/t:

**Lemma B8.** On [0.7,1.2] (V/t)′ = 𝒟·t′/t². V/t has exactly one maximum point χ_D on [0.7,1.2], and 1.02531 < χ_D < 1.025314.
*Proof.* V(χ) = E(t(χ),k(χ)) with E(t,k) = U_k(t)+(1−k)t, because χ_k(X) = χ for k = k(χ), X = π(1−t(χ)) = χ+k tan χ. For fixed x ∂F_k(x)/∂k = cos χ_k(x) (the maximum point is unique, the derivative of the bracket with respect to k is cos χ). So
 ∂E/∂k = (1/π)∫₀^Xcos χ_k(x)dx−t = (1/π)∫₀^χcos c(1+k/cos²c)dc−t = (sin χ+kA(χ))/π−t = 0 for k = k(χ), t = t(χ),
 ∂E/∂t = −F_k(X)+1−k = 1−k−k/cos χ+cos χ = (1+cos χ)(1−k/cos χ) =: m(χ).
Hence V′ = m t′ and (V/t)′ = (tm−V)t′/t², and tm−V = 𝒟. By (P1) and (P2) V/t increases on [0.7,1.02531] and decreases on [1.025314,1.2]. In between 𝒟′ = t′m+tm′−V′ = tm′, and m′ > 0: with κ(χ) = k(χ)/cos χ = (π−χ−sin χ)/d, d = A(χ)cos χ+sin χ, we have d′ = 1+cos χ−A(χ)sin χ, and on [1.02,1.03] cos χ > 0.514, sin χ < 0.858, A(χ) < 1.285, so d′ > 0.41, d < d(1.03) < 1.52, κ′ ≤ −(1+cos χ)/d, and
 m′ = −sin χ(1−κ)−(1+cos χ)κ′ ≥ −0.858+1.514²/1.52 > 0.6.
So 𝒟 has exactly one zero χ_D, and V/t increases before it and decreases after it. ∎

**(e) The estimate W < Γ·diam K or W ≤ Γ·diam K in all cases.** Let L(K) = 1.

*Case I: N(π/2) ≤ 0.372.* Take q = π/2, D = {|φ| ≤ π/2}, t = N(π/2) > 0, k = 0. (∗) reads 0 ≤ 0. Since X = π(1−t) ≥ π/2, χ_0(X) = π/2, S = 1, (∗∗) holds; P = πt/2, ℓ(π/2) = π/2−1. By (B.6) with β = 0
 W−Γ·diam K ≤ U_0(t)+t+t(π/2−1−πt/2)⁺−Γ/π, U_0(t) = −1/π+(π/2)(½−t)².
If t ≤ 1−2/π, the bracket is ≥ 0, and U_0(t)+t+t(π/2−1−πt/2) = π/8−1/π < Γ/π by (P5). If 1−2/π < t ≤ 0.372, the bracket is negative, and U_0(t)+t has the derivative 1−π(½−t) > 0 (as t > ½−1/π); so U_0(t)+t ≤ U_0(0.372)+0.372 < Γ/π by (P5). Hence W < Γ·diam K.

*Case II: N(π/2) > 0.372.* By (c) there are a point (t,q) of the path and a q-admissible arc D of length t; k belongs to this point, and (∗) holds.

- **Piece II, q ≥ 1.5607.** Here t = 0.372, 0 ≤ k ≤ 5·10⁻⁵ by (P5) (k decreases in q). *(∗∗) holds:* for q = π/2 this is clear (k = 0, S = 1). For q < π/2 let y = π/2−q > 0; then k = 1−y cot y > 0 and
 q+k tan q = π/2−y+(1−y cot y)cot y = π/2−(y−sin y cos y)/sin²y < π/2 ≤ X,
 so q < χ_k(X). The brackets in the definitions of F_k and F_0 differ by k cos χ ≤ k, so F_k ≤ F_0+k and U_k(t) ≤ U_0(t)+kX/π ≤ U_0(t)+k. Also ℓ(q) ≤ ℓ(π/2) = π/2−1+k < 0.186π = πt/2 ≤ P by (P5). So (B.6) with β = 0 gives
 W−Γ·diam K ≤ U_0(0.372)+k+0.372−Γ/π < 0 by (P5).
- **Piece II, q_2 ≤ q ≤ 1.5607, and piece II′.** By (P3), (P4) (∗∗) holds, there is an admissible β, and the right side of (B.6) is negative. So W < Γ·diam K.
- **Piece II″.** t = t_2 = t(1.2), k = k_2, q_min(k_2) ≤ q ≤ q_2. Here X = π(1−t(1.2)) = 1.2+k_2tan 1.2, so χ_k(X) = 1.2 and S = sin 1.2. By (P1) (B.8) holds for q_2, and then for all smaller q, because q, ℓ(q) and Γ sin q−P(S−sin q) are nondecreasing in q. So (∗∗) holds, β = 1 is allowed in Lemma B7, (ℓ(q)−P)⁺ = 0, and
 W−Γ·diam K ≤ U_k(t)+(1−k)t−Γt = V(1.2)−Γt(1.2) < 0 (Lemma B8).
- **Piece III.** t = t(χ), k = k(χ), q = q_min(k). Again X = χ+k tan χ, χ_k(X) = χ, S = sin χ. The q̂ of (P1) satisfies (∗), so q ≤ q̂, and (B.8) holds for q as well. As before, with β = 1,
 (B.9) W−Γ·diam K ≤ V(χ)−Γt(χ) ≤ 0, and < 0 for χ ≠ χ_D.
- **Piece IV.** q = 0, k = 1, t ≥ t(0.7) > 0.475 by (P1). D is a segment with θ = 0, so diam K ≥ t, a = 0, (∗∗) is 0 ≤ S, and (B.5) gives W ≤ U_1(t). By Lemma B2 F_1 = 1/cos χ_1−cos χ_1 ≥ 0, so U_1(t) = (1/π)∫₀^{π(1−t)}F_1 decreases in t, and W ≤ U_1(0.475) < 0.475Γ ≤ Γt ≤ Γ·diam K by (P5).

So W ≤ Γ·diam K in all cases, that is ⟨c(∂K)−s(K),e_2⟩ ≤ (Γ/2π)diam K = C_D·diam K. By B.1 this proves |s(K)−c(∂K)| ≤ C_D·diam K for every planar convex body K. Since a disc of radius R(K) contains K, diam K ≤ 2R(K), and |s(K)−c(∂K)| ≤ 2C_D·R(K).

## B.7. Equality, sharpness, the circumradius

**Lemma B9.** K_D lies in the disc with radius t_D/2 around the midpoint of its chord. Hence diam K_D = t_D = 2R(K_D).
*Proof.* Let the midpoint of the chord be 0, k = k_D. On the arc z′ = −(cos χ,sin χ), dσ = (1+k/cos²χ)dχ/(2π), and z = (∓t_D/2,0) for χ = ±χ_D. Integration gives
 2πz(χ) = (−sin χ−kA(χ), k/cos χ_D−k/cos χ+cos χ−cos χ_D),
 2π⟨z,z′⟩ = cos χ(sin χ+kA(χ))−sin χ(k/cos χ_D−k/cos χ+cos χ−cos χ_D) = sin χ·{k[cos χ·A(χ)/sin χ+1/cos χ]−(k/cos χ_D−cos χ_D)}.
For 0 < χ ≤ χ_D we have A(χ) = artanh(sin χ) ≥ sin χ, so the bracket { } is at least k(cos χ+1/cos χ)−(k/cos χ_D−cos χ_D) ≥ 2k_D−0.314 > 0 (by 1.02531 < χ_D < 1.025314 we have k_D = 0.4317…, cos χ_D = 0.5188…, k_D/cos χ_D−cos χ_D = 0.3133…). So |z|² increases with χ on [0,χ_D], |z| ≤ t_D/2 there, and by symmetry on the whole arc. The end points of the chord have the distance t_D. ∎

**Lemma B10.** ⟨c(∂K_D)−s(K_D),e_2⟩ = C_D·t_D.
*Proof.* D = chord, θ = 0; on the arc x = χ+k tan χ with k = k_D by the definition of K_D (B.0), χ = χ_k(x), X = π(1−t_D) = χ_D+k tan χ_D. By (B.2), Lemma B2 and (B.3)
 W = ∫_U[(x−χ)sin χ−(1−k)cos χ]dσ+(1−k)∫_Ucos χ dσ = (1/2π)∫_{−X}^XF_k dx+(1−k)t_D = V(χ_D) = Γt_D. ∎

By B9 and B10 |s(K_D)−c(∂K_D)| ≥ C_D·diam K_D = 2C_D·R(K_D); so both inequalities of Theorem B are equalities for K_D, and both constants are best possible.

**All cases of equality.** Let |s(K)−c(∂K)| = C_D·diam K. Scale and rotate K so that L(K) = 1 and c(∂K)−s(K) is a positive multiple of e_2 (the left side is not 0). Then W = Γ·diam K. By B.6(e) only piece III with χ = χ_D is possible; so there is a q-admissible arc D of length t_D, with k = k_D, q = q_min(k_D), S = sin χ_D, and all estimates that led to (B.9) are equalities.
1. *θ is constant on D.* By (B.8) Γ sin q < P(S−sin q). We show M < 0 in (B.7) for β = 1 if θ ≠ θ′ (then q > 0, δ > 0). In the proof of Lemma B7 the bracket is < (P+P(S/sin q−1))sin δ−PS ≤ 0 for b = 0 and < −P[sin²b sin δ+S cot q sin b] ≤ 0 for b = q−δ, because now Γ < P(S/sin q−1) and sin δ > 0; by convexity it is < 0 for all b ∈ [0,q−δ]. Equality in Lemma B7 therefore requires θ = θ′ for almost all pairs of points of D.
2. *θ = 0 on D.* Let θ = θ_0 on D. In the proof of Lemma B6 𝐄g(θ)−P(𝐄ς)² = (ℓ(θ_0)−P)sin²θ_0, and ℓ(θ_0) ≤ ℓ(q) < P for θ_0 ≠ 0. Equality in (B.9), where this term is estimated by 0, requires θ_0 = 0. So D is a segment with the direction e_1.
3. *The arc.* Now ς = 0 on D, so μ = 0 in the proof of Lemma B4, and equality there means (x−χ)sin χ−(1−k)cos χ = F_k(x) for almost all points of U. By Lemma B3 the points with |χ| > π/2 belong to at most two values of x; for the others χ = χ_k(x) by Lemma B2. So for almost all σ ∈ U φ = π+χ_k(x), x = 2π(σ−½) ∈ [−X,X], X = π(1−t_D).

By 2 and 3 ∂K has the same tangent angle as ∂K_D as a function of the arc length; so K is a translate of K_D. We used scalings and rotations. Hence equality holds exactly for the bodies similar to K_D (K_D is symmetric, so reflections give nothing new).
*Addition.* If |s(K)−c(∂K)| = 2C_D·R(K), then equality holds everywhere in |s(K)−c(∂K)| ≤ C_D·diam K ≤ 2C_D·R(K), so K is similar to K_D; and for K_D equality holds by B9 and B10. This completes the proof of Theorem B. ∎

## B.8. Overview of the cases, program

| Case (L(K) = 1) | t, q, k | β | Settled by |
|---|---|---|---|
| I: N(π/2) ≤ 0.372 | t = N(π/2), q = π/2, k = 0 | 0 | by hand, two numbers of (P5) |
| II, q ≥ 1.5607 | t = 0.372, k = 1−(π/2−q)tan q | 0 | by hand, three numbers of (P5) |
| II, q_2 ≤ q ≤ 1.5607 | t = 0.372, k = 1−(π/2−q)tan q | chosen by the program | (P3) |
| II′ | 0.372 ≤ t ≤ t_2, q = q_2, k = k_2 | chosen by the program | (P4) |
| II″ | t = t_2, q_min(k_2) ≤ q ≤ q_2, k = k_2 | 1 | (P1) for q_2, Lemma B8 |
| III | t = t(χ), k = k(χ), q = q_min(k) | 1 | (P1), (P2), Lemma B8; equality at χ_D |
| IV | t(0.7) ≤ t ≤ ½, q = 0, k = 1 | – | (P5) |

| Program | Arithmetic | Expected output | Time (processor) |
|---|---|---|---|
| `python3 cert_N121_plane_diam.py` | balls, 100 bits | "Gamma >= [0.254958347144 …] C_D >= [0.0405778812305 …] C_D <= [0.0405778812394 …]", "P1 proved, 63 intervals", "P1 at chi = 1.2 with q2 proved", "P2 …, 73 intervals", "P2 …, 85 intervals", "P3 …, 983 intervals", "P4 …, 29 intervals", last line "all parts proved" | below 1 s |

The program was run from the copy in `code/` on 29 December 2026 at 22:57 PT, one thread, with this result. It needs the package python-flint. Every check is an assertion; a check that fails stops the program before its last line. (With the option -O, which switches assertions off, the program refuses to run.) In (P3), (P4) q (or t) runs through intervals that are bisected until the right side of (B.6) is negative on the whole interval; k and X are enclosed on it, S = sin χ_k(X) is enclosed by checking the signs of χ+k tan χ−X at two points, and β is the lower end of an enclosure of P(S/sin q−1)/Γ_2, cut off to [0,1]. Since Γ ≤ Γ_2, this β satisfies Γβ sin q ≤ P(S−sin q). In the term −Γ[(1−β)/π+βt] and in (P5) Γ is replaced by the value of V/t at χ = 1.02531212, which is ≤ Γ.

*Numerical test (not a part of the proof).* For K_D, computed as a polygon with 4001 vertices (on the arc, equally spaced in χ) directly from the definitions of s, c(∂K) and the diameter, the quotient |s−c(∂K)|/diam is 0.04057787829 (C_D = 0.04057788123…).

# For the auditor

**Part A.** An error would be most likely here:
1. **Lemma A8** (reduction to antipodal contact points): the comparison bodies need not have circumradius 1 and their centroid is arbitrary; J_{G′,τ} is used with fixed G′, τ. Formula (4.1) and the bound 1/cos ε ≤ 2/(Y−c).
2. **Lemma A4**, step (iv): the choice y_1 = (3G−s)/2 and the conditions for the three modes; in mode (C) the root must be real.
3. **Lemma A5**: the end terms for Y < 1, where ξ(Y) or η(Y) may be negative.
4. **Lemma A13 and Lemma A14**: that the two excluded sets of Lemma A14 are exactly those of Lemmas A11 and A13, with the same y_2^+ (the one of the right side); and that the boxes begin below G = 4m, which is only known up to 10^{−11}.
5. **A.3(c), (d)**: the equivalence of (E1)–(E3) with F = 0, and that m is computed from the zero of F.

**Part B.** An error would be most likely here:
1. **Lemma B3**: the angles with |χ| > π/2 (the tangent on U may turn back below the horizontal); the whole choice of the path serves the condition (∗).
2. **Lemma B4**: the signs in the choice of μ, the bound |μ| ≤ X, and the concavity of sin χ_k on [0,∞) with the interval [X−μ,X+μ] around X.
3. **Lemma B7**: the bracket is convex in cos b for fixed δ, and only its two ends are checked; the condition Γβ sin q ≤ P(S−sin q) must hold with Γ, not only with a lower bound for Γ.
4. **B.6(a), (c)**: edges of K with φ = ±q, the one-sided limits of N, and the vertical and horizontal pieces of the path (II, II′, II″, IV), where only one of t, q moves.
5. **Lemma B8**: that V/t may be differentiated with k = k(χ) as if k were fixed (∂E/∂k = 0), and the uniqueness of the zero of 𝒟.
