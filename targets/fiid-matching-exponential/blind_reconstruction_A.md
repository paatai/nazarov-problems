Curated by Paata Ivanisvili

# Blind reconstruction A — perfect matchings in hyperfinite one-ended graphings (N196), no growth assumption

Level 1 reconstruction (hypotheses and claimed conclusions only). Version of 21 December 2026, 23:53 PT.

## 0. Verdicts and reading record

| Claim | Verdict | Proof here | Imported results |
|---|---|---|---|
| P1 | **VALID** | complete, Sections 2–7 | Edmonds' (perfect) matching polytope theorems; Borel colourings |
| P2 | **VALID** | complete, Sections 2–6 | the same |
| P3 | **VALID** | complete, Section 8 | P1; Ornstein–Weiss |
| P4 | **VALID**, given the black boxes | Section 8 | P3; Csóka–Lippner Thm 1.1 (non-amenable); Bowen–Kun–Sabok Thm 1.4 (bipartite) |
| P5 | **VALID**, given the black boxes | Section 9, with an own proof for two-ended groups | P4; Csóka–Lippner Thm 1.1; Bowen–Kun–Sabok Thm 1.4 (two-ended bipartite); structure of two-ended groups |
| P6 | **VALID** | complete, Section 10 | P1 |
| P7 | **SUPPORTED** by a literature search, with two precisions | Section 13 | |

**Reading record** (Pacific time, 21 December 2026). Files of the repository opened for this task: `targets/fiid-matching-exponential/blind_statements_A.md` (22:45). Outside the repository: the rules file (22:45). My own report on the subexponential target, finished by me at 22:32 before this task, was not reopened. No other file of either folder, no problem sheet, no catalog and no git history was opened. Literature: for the earlier task I had read parts of arXiv:2106.01988, 1211.2374, 2104.14646 and of the Kechris–Marks survey (22:15–22:31). All proofs in Sections 2–10 were written and saved (23:48) before any literature was consulted for this task; afterwards (23:49–23:53) I checked the wording of the imported theorems and searched for prior results (Sections 13, 14).

**Idea.** Let w be a fractional perfect matching lying strictly inside the perfect matching polytope (for transitive graphs w = 1/degree), and let M be a matching with a very small uncovered set U. Join the points of U by a set J of edges of small measure (a U-join). Consider x = θw + (1−θ)M, where θ = 1 on J, θ decays slowly away from J, and θ is never smaller than a small constant β > 0. Short odd closed walks correct the vertex sums. All odd-cut constraints hold: large cuts because of the background β, and small minimal cuts because every edge lies in only finitely many of them, so that θ can be made almost constant on each of them. So x is a fractional perfect matching in the polytope which is L¹-close to M. By Edmonds' polytope theorem on finite tiles, x can be rounded to a matching M' close to M which leaves as few points uncovered as we like. Iterating with summable changes gives a measurable perfect matching. No growth assumption is used.

## 1. Conventions and imported facts

Graphs are simple. For a graph H = (V,E) and K ⊂ V, ∂K is the set of edges with exactly one end in K, ∂v = ∂{v} is the set of edges at v, E[K] is the set of edges with both ends in K; K is *connected* if the induced graph H[K] is. For z : E → ℝ and a set C of edges, z(C) = Σ_{e∈C} z_e. A *bond* is a set ∂K, ∅ ≠ K ≠ V, such that K and V∖K are both connected. A matching is a set of pairwise disjoint edges; we also write M for its indicator function; U(M) is the set of uncovered vertices, and M(v) is the partner of v (M(v) = v if v ∈ U(M)). For U ⊂ V, a *U-join* is a set J of edges such that every vertex has finite degree in J, and the degree is odd exactly at the vertices of U. V(J) is the set of ends of edges of J. A set of vertices is called *odd* if it is finite and has an odd number of elements.

**(PM) Edmonds' polytope theorems** (Edmonds 1965; Lovász–Plummer, *Matching Theory*, Theorems 7.3.1 and 7.3.4). Let H = (V,E) be a finite graph.
- *Matching polytope:* z ∈ ℝ^E is a convex combination of matchings if and only if z ≥ 0, z(∂v) ≤ 1 for all v, and z(E[S]) ≤ (|S|−1)/2 for all odd S ⊂ V.
- *Perfect matching polytope* (|V| even): z is a convex combination of perfect matchings if and only if z ≥ 0, z(∂v) = 1 for all v, and z(∂S) ≥ 1 for all odd S ⊂ V.

**Measure.** 𝒢 is a p.m.p. graphing on (X,μ), 𝓔 is the relation "same component", d(·,·) is the graph metric in the components, and B_r(x) are its balls. I use the mass transport principle: for Borel f : 𝓔 → [0,∞), ∫Σ_y f(x,y)dμ(x) = ∫Σ_y f(y,x)dμ(x). It follows from the definition of p.m.p. by writing 𝓔 as a countable disjoint union of graphs of injective Borel maps. Consequences: the 𝓔-saturation of a null set is null; if ℱ ⊂ 𝓔 is a Borel equivalence relation with finite classes, an inequality Σ_{x∈L}f(x) ≤ Σ_{x∈L}g(x) for all classes L integrates to ∫f ≤ ∫g. We may discard null invariant sets. Finite choices inside finite classes are made lexicographically with respect to a fixed Borel linear order of X, so they are Borel.

**Exhaustion.** If 𝒢 is hyperfinite, there are Borel equivalence relations E_1 ⊂ E_2 ⊂ … ⊂ 𝓔 with finite classes such that for almost every x and every r there is j with B_r(x) ⊂ [x]_{E_j}. Indeed, let ℱ_i be as in the definition with κ = 2^{−i} and E_j = ⋂_{i≥j}ℱ_i. By Borel–Cantelli almost every x has, together with all points of its component, the property that for all large i every neighbour is ℱ_i-equivalent; since B_r(x) is finite and connected, the claim follows.

## 2. Bonds

**Lemma 1 (reduction to bonds).** Let H be a one-ended graph and x : E → [0,∞). For every odd S ⊂ V there is an odd S' with ∂S' ⊂ ∂S such that S' and V∖S' are connected. Hence, if x(∂S') ≥ 1 for all odd S' for which ∂S' is a bond, then x(∂S) ≥ 1 for all odd S.

*Proof.* H[S] has a component S_1 of odd size, and ∂S_1 ⊂ ∂S. H∖S_1 has exactly one infinite component R_∞ and finitely many finite components R_1,…,R_l (each contains a neighbour of S_1). There are no edges between different components, so the boundary of each of them is contained in ∂S_1. If some R_i is odd, take S' = R_i; its complement is the union of S_1 and of the other components, all attached to the connected set S_1, so it is connected. Otherwise S' = S_1 ∪ R_1 ∪ … ∪ R_l is odd and connected and its complement R_∞ is connected. ∎

**Lemma 2 (small bonds are locally finite).** Let H be an infinite connected locally finite graph, e_0 an edge and m ∈ ℕ. Then only finitely many bonds of size at most m contain e_0.

*Proof.* Let e_0 = ab and suppose there are infinitely many different bonds ∂K_1, ∂K_2, … of size ≤ m containing e_0; we may assume b ∈ K_i, a ∉ K_i. After passing to a subsequence, the K_i converge pointwise to a set K; b ∈ K, a ∉ K, and |∂K| ≤ m because every finite subset of ∂K is contained in ∂K_i for large i. As ∂K is finite, ∂K ⊂ ∂K_i for large i. Fix such an i. Since K_i is connected and no edge inside K_i belongs to ∂K_i ⊃ ∂K, the set K_i lies entirely in K or in V∖K; as b ∈ K_i ∩ K, K_i ⊂ K. In the same way V∖K_i ⊂ V∖K, because a is in both. So K_i = K for all large i, a contradiction. ∎

For a one-ended H and m ∈ ℕ let 𝒟_m be the graph on V in which u ≠ v are adjacent if uv ∈ E, or if there is an odd S such that ∂S is a bond, |∂S| ≤ m, and u and v are both ends of edges of ∂S. By Lemma 2, 𝒟_m is locally finite.

## 3. The fractional lemma

**Lemma 3.** For every c ∈ (0,1) and L ∈ ℕ there is η = η(c,L) ∈ (0,1] with the following property. Let H = (V,E) be a one-ended graph and w : E → [c,1] such that
- (a) w(∂v) = 1 for every v;
- (b) w(∂S) ≥ 1+c for every odd S with |S| ≥ 3;
- (c) through every vertex v there is a closed walk W_v of odd length at most L.

Let β ∈ (0,1] and m = ⌈2/(cβ)⌉. Let M be a matching of H, U = U(M), J a U-join, Y = V(J), and

θ(v) = max( β, exp(−η·dist_{𝒟_m}(v,Y)) ) for v ∈ V (θ ≡ β if Y = ∅), θ_e = max(θ(u),θ(v)) for e = uv ∈ E.

Then there is x : E → [0,1] with
- (i) x(∂v) = 1 for every v;
- (ii) x(∂S) ≥ 1 for every odd S ⊂ V;
- (iii) x_e ≤ 2θ_e for every e ∉ M.

*Proof.* By (a) and w ≥ c all degrees are at most Δ := ⌊1/c⌋. By definition θ ≤ 1, θ = 1 on Y, and

(3.1) θ(v) ≤ e^η θ(u) whenever u, v are adjacent in 𝒟_m (in particular whenever uv ∈ E).

*First approximation.* Let x⁰_e = θ_e w_e + (1−θ_e) M_e and b(v) = 1 − x⁰(∂v). If v ∈ U, then some edge of J contains v, so θ(v) = 1, θ_e = 1 for all e ∈ ∂v, and b(v) = 0. If v ∉ U, then M(∂v) = 1 = w(∂v), so

b(v) = −Σ_{e∈∂v} θ_e(w_e − M_e) = −Σ_{e∈∂v} (θ_e − θ(v))(w_e − M_e),

and 0 ≤ θ_e − θ(v) ≤ (e^η−1)θ(v) by (3.1). Hence |b(v)| ≤ 2(e^η−1)θ(v) for all v.

*Correction along odd closed walks.* Let W_v = (v_0,…,v_ℓ), v_0 = v_ℓ = v, ℓ ≤ L odd, and c_v(e) = Σ_{i=1}^{ℓ} (−1)^{i−1} 1[e = v_{i−1}v_i]. For every vertex u,

Σ_{e∈∂u} c_v(e) = Σ_{i=1}^{ℓ} (−1)^{i−1}( 1[v_{i−1} = u] + 1[v_i = u] ) = 1[v_0 = u] + (−1)^{ℓ−1} 1[v_ℓ = u] = 2·1[u = v],

because the contributions of v_1,…,v_{ℓ−1} cancel and ℓ is odd. Put x = x⁰ + Σ_v (b(v)/2) c_v. The sum is locally finite, since c_v(e) ≠ 0 only if v has distance ≤ L from the ends of e. By construction x(∂u) = 1 − b(u) + b(u) = 1. This is (i). For e = pq, at most C_L := Σ_{i=0}^{L}Δ^i vertices v contribute, |c_v(e)| ≤ L, and θ(v) ≤ e^{ηL}θ(p) ≤ e^{ηL}θ_e for each of them. So

(3.2) |x_e − x⁰_e| ≤ τθ_e, τ = τ(η) := L·C_L·(e^η−1)e^{ηL}.

Since τ(η) → 0 as η → 0, we can choose η ∈ (0,1], depending only on c and L, such that

(3.3) τ ≤ c/2 and (1 − τ/c) e^{−η} (1+c) ≥ 1.

From (3.2) and w_e ≥ c we get for every edge

(3.4) x_e ≥ (1−θ_e)M_e + (w_e−τ)θ_e ≥ (1−θ_e)M_e + (1−τ/c)w_eθ_e ≥ 0.

With (i), 0 ≤ x_e ≤ 1. If e ∉ M, then x_e ≤ (w_e+τ)θ_e ≤ 2θ_e, which is (iii).

*Odd cuts.* By Lemma 1 it is enough to prove x(∂S) ≥ 1 for odd S such that ∂S is a bond. If |S| = 1 this is (i). Let |S| ≥ 3.

*Large bonds.* If |∂S| > m, then by (3.4), θ ≥ β and (3.3), x(∂S) ≥ (1−τ/c)·c·β·|∂S| ≥ ½cβm ≥ 1.

*Small bonds.* Let |∂S| ≤ m. Let N = M △ J (symmetric difference). At every vertex v the N-degree is odd: modulo 2 it is 1[v∉U] + 1[v∈U] = 1. Summing over S, |N ∩ ∂S| ≡ Σ_{v∈S}deg_N(v) ≡ |S| ≡ 1 mod 2. So there is an edge e_1 ∈ ∂S with e_1 ∈ J or e_1 ∈ M. All ends of edges of ∂S are pairwise equal or adjacent in 𝒟_m, so θ_e ≥ e^{−η}θ_{e_1} for all e ∈ ∂S by (3.1), and by (b) and (3.3)

(3.5) (1−τ/c) Σ_{e∈∂S} w_eθ_e ≥ (1−τ/c) e^{−η}(1+c) θ_{e_1} ≥ θ_{e_1}.

If e_1 ∈ J, then θ_{e_1} = 1 and x(∂S) ≥ 1 by (3.4) and (3.5). If e_1 ∈ M, then (3.4) and (3.5) give x(∂S) ≥ (1−θ_{e_1}) + θ_{e_1} = 1. ∎

*Comments.* One-endedness is used in Lemma 1 only: in a two-ended graph an odd set S can have a boundary consisting of two far apart pieces, and then ∂S is not a bond and Lemma 2 does not apply. No uniformity in the one-endedness of H is needed. The number m depends on β, but η does not.

## 4. Rounding

**Lemma 4.** Let 𝒢 be hyperfinite, let M be a Borel matching and x : 𝒢 → [0,1] a symmetric Borel function such that in almost every component x(∂v) = 1 for all v and x(∂S) ≥ 1 for all odd S. Let κ = ½∫Σ_{e∈∂v∖M} x_e dμ(v) be the mass of x outside M. Then for every ε > 0 there is a Borel matching M' with

μ(U(M')) ≤ ε and μ{v : M'(v) ≠ M(v)} ≤ 2κ + 2ε.

*Proof.* Let A = 2(κ+1)/ε and choose a Borel equivalence relation ℱ with finite classes, contained in 𝓔, such that ∂ℱ := {v : some neighbour of v is not ℱ-equivalent to v} has measure at most ε/(4A+2). Let L be a class of ℱ, E_L the set of edges of 𝒢 inside L and x_L the restriction of x to E_L. For v ∈ L, x_L(∂v) ≤ 1, with equality if v ∉ ∂ℱ. For odd S ⊂ L,

2x(E[S]) = Σ_{v∈S} x(∂v) − x(∂S) ≤ |S| − 1.

By (PM) x_L is a convex combination of matchings of the finite graph (L,E_L). Consider the affine function g_L(z) = A(|L| − 2z(E_L)) + z(E_L∖M). For a matching N of (L,E_L), g_L(N) = A·#{v ∈ L uncovered by N} + |N∖M|. So there is a matching N_L with g_L(N_L) ≤ g_L(x_L), and since |L| − 2x(E_L) = Σ_{v∈L}(1 − x_L(∂v)) ≤ |L ∩ ∂ℱ|,

A·#{v ∈ L uncovered by N_L} + |N_L∖M| ≤ A|L ∩ ∂ℱ| + x(E_L∖M).

Let M' be the union of the N_L. Integrating over the classes, A·μ(U(M')) + ½μ{v : v ∉ U(M'), M'(v) ≠ M(v)} ≤ Aμ(∂ℱ) + κ. Hence μ(U(M')) ≤ μ(∂ℱ) + κ/A ≤ ε/2 + ε/2, and μ{v : M'(v) ≠ M(v)} ≤ μ(U(M')) + 2Aμ(∂ℱ) + 2κ ≤ ε + ε/2 + 2κ. ∎

## 5. Small joins

**Lemma 5.** Let 𝒟 be a locally finite Borel graph on X whose edges join points of the same component of 𝒢, and let η, δ > 0. There is σ > 0 such that ∫exp(−η·dist_𝒟(x,Y))dμ(x) ≤ δ for every Borel Y ⊂ X with μ(Y) ≤ σ.

*Proof.* Let n_R(x) < ∞ be the number of points at 𝒟-distance ≤ R from x. Choose R with e^{−ηR} ≤ δ/3, then K with μ{n_{2R} > K} ≤ δ/3, and σ = δ/(3K). Let Q be the set of x with n_{2R}(x) ≤ K and dist_𝒟(x,Y) ≤ R, and let each x ∈ Q send mass 1 to a point y(x) ∈ Y at 𝒟-distance ≤ R. If y ∈ Y receives mass from some x ∈ Q, then all points sending mass to y lie in the 𝒟-ball of radius R around y, which is contained in the 𝒟-ball of radius 2R around x; so y receives at most K. Hence μ(Q) ≤ Kμ(Y) ≤ δ/3, and the integral is at most e^{−ηR} + μ{n_{2R} > K} + μ(Q) ≤ δ. ∎

**Lemma 6 (superlinear growth).** Let 𝒢 be a p.m.p. graphing with almost surely one-ended components. Then μ{x : |B_r(x)| ≤ Kr} → 0 as r → ∞, for every K.

*Proof.* If not, then, after enlarging K, there are ρ > 0 and infinitely many integers r with μ(A_r) ≥ ρ, where A_r = {x : |B_{2r}(x)| ≤ 2Kr}. Let γ_x be the lexicographically first geodesic ray starting at x, and S_i(x) the sphere of radius i around x. If x ∈ A_r, then fewer than r/4 of the indices i ≤ 2r satisfy |S_i(x)| > 8K; so at least r/4 of the integers i ∈ (r/2, r] satisfy |S_i(x)| ≤ 8K. Let every x ∈ A_r send mass 1/r to γ_x(i) for each of these i. The total mass is at least ρ/4. If y receives mass from x ∈ A_r, then all senders lie in B_r(y) ⊂ B_{2r}(x), so y receives at most 2K. Hence the set Y_r of receiving points has measure at least ρ/(8K). This holds for infinitely many r, so a set of positive measure of points y lies in Y_r for infinitely many r. Take such a y in a one-ended component. For infinitely many r there are x_r and i_r ∈ (r/2, r] with y = γ_{x_r}(i_r) and |S_{i_r}(x_r)| ≤ 8K. Put H_r = B_{i_r}(x_r) and T_r = S_{i_r}(x_r) ⊂ H_r. Every edge leaving H_r has its end in H_r in T_r; the points γ_{x_r}(i_r−j), 0 ≤ j ≤ i_r, form a geodesic of length i_r > r/2 in H_r starting at y; the points γ_{x_r}(i_r+j), j ≥ 1, form a ray outside H_r starting at a neighbour of y. By local finiteness we may pass to a limit along a subsequence: we get sets T ⊂ H with |T| ≤ 8K, a ray in H starting at y, and a ray outside H, such that every edge leaving H has its end in H in T. Delete the finite set T. The first ray has a tail in H∖T, the second ray lies outside H, and no edge joins H∖T to the complement of H. So there are at least two infinite components, a contradiction. ∎

**Lemma 7 (small joins).** Let 𝒢 be hyperfinite with almost surely one-ended components. For every σ > 0 there is ε > 0 such that for every Borel U ⊂ X with μ(U) ≤ ε there is a Borel set J of edges which is a U-join in almost every component and satisfies μ(V(J)) ≤ σ.

*Proof.* *Step 1 (one scale).* For integers r ≥ 4, K ≥ 1 let P_{r,K} = {x : |B_{⌊r/4⌋}(x)| < Kr}. *Claim:* for every Borel V_0 ⊂ X and ε' > 0 there are a Borel V_1 ⊂ V_0 with μ(V_1) ≤ ε' and a Borel (V_0∖V_1)-join J_1 with

(5.1) μ(V(J_1)) ≤ 3/K + 12μ(P_{r,K}) + (2r+1)μ(V_0).

Let (E_j) be the exhaustion of Section 1, N ≥ 2/ε' an integer, and j so large that W = {x : B_{r+N}(x) ⊄ [x]_{E_j}} has measure ≤ ε'/2. Let L be a class of E_j and L_r = {x ∈ L : B_r(x) ⊂ L}. Let 𝒩 ⊂ L_r be a maximal subset with pairwise distances > r. The balls B_{⌊r/2⌋}(z), z ∈ 𝒩, are disjoint subsets of L. At most |L|/(Kr) of them have at least Kr points. If |B_{⌊r/2⌋}(z)| < Kr, then every y ∈ B_{⌊r/4⌋}(z) satisfies B_{⌊r/4⌋}(y) ⊂ B_{⌊r/2⌋}(z), so y ∈ P_{r,K}; and |B_{⌊r/4⌋}(z)| ≥ r/4 because the component is infinite. So

(5.2) |𝒩| ≤ |L|/(Kr) + 4|P_{r,K} ∩ L|/r.

By maximality every y ∈ L_r has some π(y) ∈ 𝒩 with d(y,π(y)) ≤ r. Let Λ be the graph on 𝒩 in which z ≠ z' are adjacent if z = π(y), z' = π(y') for some adjacent y, y' ∈ L_r. Then a geodesic from z to y, the edge yy' and a geodesic from y' to z' form a walk from z to z' with at most 2r+2 vertices, all in L. Let 𝒩^1,…,𝒩^l be the components of Λ and L^i = {y ∈ L_r : π(y) ∈ 𝒩^i}. Since π maps adjacent points of L_r to equal or Λ-adjacent points,

(5.3) every connected subset of L_r is contained in one of the disjoint sets L^i.

Let V^i = V_0 ∩ L^i, and let T^i = V^i if |V^i| is even and T^i = V^i∖{v_i}, v_i the first point of V^i, if |V^i| is odd. Let Y^i be the union of 𝒩^i, of the above walks for the edges of a spanning tree of Λ[𝒩^i], and of geodesics from v to π(v), v ∈ V^i. Then Y^i ⊂ L is connected, contains V^i, and |Y^i| ≤ (2r+1)(|𝒩^i|+|V^i|). Since |T^i| is even, a spanning tree of 𝒢[Y^i] contains a T^i-join J^i (the sum modulo 2 of tree paths joining the points of T^i in pairs). Let J_1 ∩ L be the sum modulo 2 of J^1,…,J^l, and let V_1 consist of all the points v_i and of the points of V_0 outside all sets L_r. Then J_1 is a (V_0∖V_1)-join and V(J_1) ∩ L ⊂ ⋃Y^i, so with (5.2) and 2r+1 ≤ 3r

|V(J_1) ∩ L| ≤ (2r+1)(|𝒩| + |V_0∩L|) ≤ 3|L|/K + 12|P_{r,K}∩L| + (2r+1)|V_0∩L|,

which gives (5.1). If v ∈ (V_1∩L)∖W, then B_{r+N}(v) ⊂ L, so B_N(v) ⊂ L_r; hence v = v_i for some i, and by (5.3) B_N(v) ⊂ L^i, so |L^i| > N. This happens for at most |L|/N indices i. So μ(V_1) ≤ μ(W) + 1/N ≤ ε'.

*Step 2 (all scales).* For k ≥ 1 choose K_k with 3/K_k ≤ σ2^{−k−2}, then r_k ≥ 4 with 12μ(P_{r_k,K_k}) ≤ σ2^{−k−2} (Lemma 6; note r ≤ 7⌊r/4⌋), and ε_k = σ2^{−k−1}/(2r_k+1). Let ε = ε_1 and let μ(U) ≤ ε. Put V_0 = U and apply Step 1 successively with V_{k−1}, r_k, K_k and ε' = ε_{k+1}, k = 1, 2, …. We get V_0 ⊃ V_1 ⊃ … with μ(V_k) ≤ ε_{k+1} and (V_{k−1}∖V_k)-joins J_k with μ(V(J_k)) ≤ σ2^{−k}. By Borel–Cantelli, in almost every component every point lies in only finitely many V(J_k) and not in ⋂V_k. In such a component let J be the sum modulo 2 of all J_k. The degree of v in J is congruent to Σ_k 1[v ∈ V_{k−1}∖V_k] = 1[v ∈ U], and μ(V(J)) ≤ Σ_kσ2^{−k} = σ. ∎

*Remark.* If one uses the published theorem on one-ended spanning forests, Lemma 7 has a one-line proof: let f(x) be the parent of x, let desc(x) be the finite set of descendants of x (including x), and J = {(x,f(x)) : |desc(x)∩U| odd}. This is a U-join, and μ{x : desc(x)∩U ≠ ∅} → 0 as μ(U) → 0, because a point u has at most K ancestors with at most K descendants. The proof above does not need this theorem.

## 6. Proof of P2

After discarding a null set, all components are one-ended and satisfy (a), (b), (c), with c ∈ (0,1). By (a) and w ≥ c the degrees are at most Δ = ⌊1/c⌋. Let η = η(c,L) be given by Lemma 3. For k = 1, 2, … put

β_k = 2^{−k}/(6Δ), m_k = ⌈2/(cβ_k)⌉,

let σ_k be given by Lemma 5 for the graph 𝒟_{m_k} of Section 2 (it is Borel, because it is defined by quantifiers over the countably many finite subsets and finite paths of a component), η and δ = 2^{−k}/(6Δ), and let ε_k ≤ 2^{−k} be given by Lemma 7 for σ = σ_k. All these numbers are fixed before the construction.

*The fractional matching near a given matching.* Let M be a Borel matching with μ(U(M)) ≤ ε_k. Take J from Lemma 7, so μ(Y) ≤ σ_k for Y = V(J), and apply Lemma 3 in every component with β = β_k. The walks W_v are chosen in a Borel way, so x is Borel. By (iii) of Lemma 3, θ_e ≤ e^ηθ(v) ≤ 3θ(v) for e ∈ ∂v, and Lemma 5, the mass of x outside M is

κ ≤ ½∫Σ_{e∈∂v} 2θ_e dμ(v) ≤ 3Δ∫θ dμ ≤ 3Δ( β_k + ∫exp(−η·dist_{𝒟_{m_k}}(v,Y))dμ(v) ) ≤ 2^{−k}.

*Construction.* Lemma 4 for M = ∅ and x = w gives a Borel matching M_1 with μ(U(M_1)) ≤ ε_1. Given M_k with μ(U(M_k)) ≤ ε_k, let x_k be the function just constructed for M = M_k, and let M_{k+1} be given by Lemma 4 for M_k, x_k and ε = ε_{k+1}. Then

μ(U(M_{k+1})) ≤ ε_{k+1} and μ{v : M_{k+1}(v) ≠ M_k(v)} ≤ 2·2^{−k} + 2ε_{k+1} ≤ 4·2^{−k}.

*Limit.* Both sequences of measures are summable. By Borel–Cantelli there is a conull 𝓔-invariant Borel set X_1 such that for x ∈ X_1 the sequence M_k(x) is eventually constant, with limit M_∞(x), and x ∉ U(M_k) for all large k. If y = M_∞(x), then M_k(x) = y and M_k(y) = x for all large k, so M_∞(y) = x; and y ≠ x is a neighbour of x. So M = {(x,M_∞(x)) : x ∈ X_1} is a symmetric Borel subset of 𝒢, every point of X_1 has exactly one partner, and no point has more than one. **P2 is proved.** ∎

## 7. Proof of P1

**Lemma 8 (edge cuts).** Let G be an infinite connected vertex-transitive graph of degree d ≥ 3. (a) |∂K| ≥ d for every finite nonempty K. (b) If |∂K| = d for some finite K with |K| ≥ 2, then every vertex lies in exactly one d-clique and has exactly one neighbour outside it.

(These are Lemmas 2.3 and 2.5 of Csóka–Lippner. A proof, for completeness.) For finite K, K' counting edges gives |∂(K∩K')|+|∂(K∪K')| ≤ |∂K|+|∂K'| and |∂(K∖K')|+|∂(K'∖K)| ≤ |∂K|+|∂K'|.

*(a)* Let λ be the minimum of |∂K| over finite nonempty K, attained by K with k = |K| minimal. If g is an automorphism with gK ≠ K and gK∩K ≠ ∅, then gK∩K has boundary λ by the first inequality, and is smaller than K, a contradiction. So the images of K are equal or disjoint, and the stabiliser of K acts transitively on K; G[K] is regular of some degree t, d−t ≥ 1 since some edge leaves K, and λ = k(d−t). If k ≥ d, then λ ≥ d. If k ≤ d, then t ≤ k−1 and λ ≥ k(d−k+1) = d+(k−1)(d−k) ≥ d.

*(b)* Let k ≥ 2 be the smallest size of a finite K with |K| ≥ 2, |∂K| = d. As 2d−2 > d, k ≥ 3. If K ≠ K' are two such sets of size k and K∩K' ≠ ∅, then by the two inequalities and (a) the sets K∖K', K'∖K, K∩K' have boundary d; being smaller than k they have one element each, so k = 2, a contradiction. So such sets are disjoint, and as in (a) d = k(d−t), d−t ≥ 1. Then k ≤ d and d ≥ d+(k−1)(d−k), so k = d, t = d−1, and K is a d-clique with one outside edge at each vertex. By transitivity every vertex lies in such a clique; every d-clique has boundary d and size k, so different d-cliques are disjoint. ∎

**Proof of P1.** G is one-ended, so its degree d is at least 3 (d ≤ 1: finite; d = 2: a two-way infinite path, two ends).

*Exceptional case:* G is as in Lemma 8(b). Then the set of all (x,y) ∈ 𝒢 such that x, y do not lie in a common d-clique is a Borel perfect matching (on the components isomorphic to G).

*General case:* |∂K| ≥ d+1 for all finite K with |K| ≥ 2. Let w = 1/d on all edges and c = 1/d. Then w(∂v) = 1 and w(∂S) ≥ (d+1)/d = 1+c for every odd S with |S| ≥ 3. Since G is not bipartite and is connected and vertex-transitive, there is an odd L such that every vertex lies on a closed walk of length L. So the hypotheses (a), (b), (c) of P2 hold in almost every component, and P2 gives a measurable perfect matching of 𝒢. **P1 is proved.** ∎

By the remark in Section 10, a p.m.p. graphing with components isomorphic to a vertex-transitive graph G is hyperfinite as soon as G is amenable. So "hyperfinite" in P1 can be replaced by "G is amenable".

## 8. Proofs of P3 and P4

**P3.** Let Γ, S be as in P3 and let Γ act essentially freely and p.m.p. on (X,μ). On an invariant conull Borel set X' the action is free; let 𝒢 = {(x,s·x) : x ∈ X', s ∈ S}. For Borel A, B ⊂ X', ∫_A#{y∈B:(x,y)∈𝒢}dμ = Σ_sμ(A∩s^{−1}B) = Σ_sμ(sA∩B) = Σ_sμ(B∩s^{−1}A), so 𝒢 is a p.m.p. graphing with degrees |S|. The map g ↦ g^{−1}·x is an isomorphism from Cay(Γ,S) onto the component of x, since it maps {g,gs} to {g^{−1}x, s^{−1}g^{−1}x}. Cay(Γ,S) is vertex-transitive, one-ended and not bipartite. By the Ornstein–Weiss theorem the orbit equivalence relation is, on a conull set, the union of an increasing sequence of Borel equivalence relations with finite classes; so 𝒢 is hyperfinite. By P1, 𝒢 has a measurable perfect matching M.

For the FIID statement take X = [0,1]^Γ with the product measure and (h·ω)_g = ω_{h^{−1}g}. Almost every ω has pairwise different coordinates, so the action is essentially free. For almost every ω all points of Γ·ω have exactly one M-partner; put M(ω) = { {g,gs} : (g^{−1}·ω, s^{−1}g^{−1}·ω) ∈ M }. This is a perfect matching of Cay(Γ,S), measurable in ω, and {g,gs} ∈ M(h·ω) ⇔ {h^{−1}g,h^{−1}gs} ∈ M(ω), so M(h·ω) = h·M(ω). **P3 is proved.** ∎

*Examples.* BS(1,2) is solvable, hence amenable, and one-ended (an amenable group has at most two ends, and BS(1,2) is not virtually cyclic); the relation tat^{−1} = a² has odd length 5, so its Cayley graph for {a^{±1},t^{±1}} is not bipartite. Its growth is exponential. For lamplighter groups and lattices in Sol the statement applies to every S for which the Cayley graph is not bipartite.

**P4.** Let Γ be one-ended and S arbitrary. If Γ is not amenable, use Csóka–Lippner, Theorem 1.1. If Γ is amenable and Cay(Γ,S) is not bipartite, use P3. If Γ is amenable and Cay(Γ,S) is bipartite, use Bowen–Kun–Sabok, Theorem 1.4: a bipartite Cayley graph of a finitely generated group which is not of the form ℤ⋉Δ, Δ a finite normal subgroup of odd order, has an FIID perfect matching; groups ℤ⋉Δ have two ends. **P4 is proved** (given the two black boxes). ∎

## 9. Proof of P5

Let Γ be infinite and finitely generated, G = Cay(Γ,S), d = |S|.

**9.1. "Only if".** Let Δ be a finite normal subgroup of odd order with Γ/Δ ≅ ℤ, h : Γ → ℤ the projection, t ∈ Γ with h(t) = 1. Suppose that M is an FIID perfect matching of G. Let c_n be the number of edges of M between {h < n} and {h ≥ n}; it is finite, since h changes by a bounded amount along edges and the sets h^{−1}(n) are finite. An edge between the slice h^{−1}(n) and its complement is counted in exactly one of c_n, c_{n+1}, and an edge not meeting the slice is counted in both or in none of them. Since M is perfect, c_n + c_{n+1} ≡ |h^{−1}(n)| = |Δ| ≡ 1 mod 2. So the event {c_0 even} is mapped by t to its complement, up to null sets; it is t²-invariant and has probability 1/2. But ⟨t²⟩ acts on [0,1]^Γ as a Bernoulli shift, because it is infinite and acts freely on Γ, and a Bernoulli shift of an infinite group is ergodic. Contradiction. So there is no FIID perfect matching, for any S.

**9.2. "If".** Suppose Γ is not of the form ℤ⋉Δ with |Δ| odd. By Hopf and Freudenthal, Γ has one, two or infinitely many ends.
- *One end:* P4.
- *Infinitely many ends:* by Stallings' theorem Γ splits over a finite subgroup and contains a non-abelian free group, so it is not amenable; use Csóka–Lippner, Theorem 1.1.
- *Two ends:* there is a finite normal subgroup Δ such that Γ/Δ is isomorphic to ℤ or to the infinite dihedral group D_∞ (Scott–Wall, Theorem 5.12).

*An observation.* If S contains an element s of finite even order, G has an FIID perfect matching: the cosets g⟨s⟩ with the edges {g,gs} are disjoint even cycles (single edges if s² = 1); in each of them choose one of its two perfect matchings by a rule depending on the labels in the coset.

*Γ/Δ ≅ D_∞.* The image of S generates D_∞, so some s ∈ S is mapped to a reflection, an element of order 2. Then s² ∈ Δ, so s has finite order, and the order is even. Use the observation.

*Γ/Δ ≅ ℤ.* Then Γ = ℤ⋉Δ, so |Δ| =: q is even. If S contains an element of even order, use the observation. If G is bipartite, use Bowen–Kun–Sabok, Theorem 1.4. The remaining case is settled by the following proposition, which is proved by the method of this report (item (6)(e) of the problem sheet is not used).

**Proposition 9.** Let h : Γ → ℤ be a surjective homomorphism with finite kernel Δ of even order q. Let S be a finite symmetric generating set without elements of even order (and 1 ∉ S) such that G = Cay(Γ,S) is not bipartite. Then for every essentially free p.m.p. action of Γ the graphing 𝒢 = {(x,s·x)} has a measurable perfect matching. In particular G has an FIID perfect matching.

**9.3. Half-spaces.** Let H_n = {h ≥ n}. A *half-space* is a set H ⊂ Γ such that H △ H_0 is finite; its *type* is the parity of |H △ H_0|. As all slices h^{−1}(n) have even size q, the type is also the parity of |H △ H_n| for every n.

**Lemma 10.** Under the assumptions of Proposition 9, d ≥ 4 and |∂H| ≥ d+1 for every half-space H of odd type.

*Proof.* S contains no involution, so d is even; d = 2 would make Γ cyclic, hence Δ trivial, against q even. So d ≥ 4. Write S = S_0 ⊔ S_+ ⊔ S_+^{−1}, S_0 = S∩Δ, S_+ = {s ∈ S : h(s) > 0} ≠ ∅; d = |S_0| + 2|S_+|. For s ∈ S_+ the left cosets of ⟨s⟩ are two-way infinite paths …, gs^{−1}, g, gs, … running from the complement of H into H, so each of them contains an edge of ∂H. There are [Γ:⟨s⟩] = q·h(s) of them, and for different s ∈ S_+ they have no common edges. Let e_0(H) be the number of edges {g,gs} ∈ ∂H with s ∈ S_0. Then

(9.1) |∂H| ≥ q Σ_{s∈S_+} h(s) + e_0(H).

*Case S_0 = ∅.* Here d = 2|S_+|. If q ≥ 4, then |∂H| ≥ 4|S_+| = 2d. If q = 2 and h(s) = 1 for all s ∈ S_+, then every edge changes h by ±1 and G is bipartite, which is excluded. So for q = 2, Σh(s) ≥ |S_+|+1 and |∂H| ≥ d+2.

*Case S_0 ≠ ∅.* Let Δ_0 = ⟨S_0⟩ and p = |Δ_0|. The elements of S_0 have odd order ≥ 3, so p ≥ 3, and |S_0| ≤ p−1. Since H has odd type, |(H△H_0) ∩ h^{−1}(n)| is odd for some n, and as q is even, |H ∩ h^{−1}(n)| is odd. The slice h^{−1}(n) is a union of left cosets of Δ_0.

If p is even, some left coset C of Δ_0 in this slice has |H∩C| odd, so H∩C is a nonempty proper subset of C. The edges with s ∈ S_0 inside C form a graph isomorphic to Cay(Δ_0,S_0), which is finite, connected, vertex-transitive and of degree |S_0|. The argument of Lemma 8(a) applies to it (take K minimal with minimal boundary; then |K| ≤ |C|/2, so two intersecting images of K do not cover C) and shows that every nonempty proper subset has boundary at least |S_0|. So e_0(H) ≥ |S_0|. Also q ≥ p ≥ 4. So |∂H| ≥ 4|S_+| + |S_0| ≥ d+2.

If p is odd, then q is even and divisible by p, so q ≥ 2p, and |∂H| ≥ 2p|S_+|. Since d ≤ p−1+2|S_+|, we get |∂H| − d ≥ (2p−2)|S_+| − p + 1 ≥ p − 1 ≥ 2. ∎

We may also assume that G is not exceptional in the sense of Lemma 8(b), since in the exceptional case the outside edges form an invariant perfect matching. So with w = 1/d on all edges:

(9.2) w(∂S) ≥ 1 + 1/d for odd S with |S| ≥ 3, and w(∂H) ≥ 1 + 1/d for half-spaces H of odd type.

Let 𝒫_0 be the set of all x : E → [0,1] with x(∂v) = 1 for all v, x(∂S) ≥ 1 for all odd S and x(∂H) ≥ 1 for all half-spaces H of odd type. By (9.2), w ∈ 𝒫_0.

**Lemma 11.** If x : E → [0,∞), and x(∂B) ≥ 1 for all bonds ∂B where B is odd or a half-space of odd type, then x(∂B) ≥ 1 for all odd B and all half-spaces B of odd type.

*Proof.* Let B be odd. As in Lemma 1 we pass to an odd component B_1 of G[B]; if some finite component of G∖B_1 is odd, it gives a bond; otherwise add all finite components to B_1 and get an odd connected set B_2 such that G∖B_2 has only infinite components, one or two. If there is one, ∂B_2 is a bond. If there are two, R_+ and R_−, where R_+ contains all but finitely many points of H_0 and R_− all but finitely many points of its complement, then R_+ and R_+∪B_2 are half-spaces whose symmetric difference B_2 is odd; so one of them, say H, has odd type. Both have boundary contained in ∂B_2, and both are connected with connected complement. So x(∂B) ≥ x(∂H) ≥ 1.

Let B be a half-space of odd type. As ∂B is finite and G has two ends, G[B] has exactly one infinite component B_1 and finitely many finite ones. If one of these is odd, use the first part. Otherwise B_1 is a half-space of odd type. In the same way the complement of B_1 has one infinite component R and finitely many finite ones; if one of these is odd, use the first part; otherwise the complement of R is a connected half-space of odd type with connected complement, and its boundary is contained in ∂B. ∎

**9.4. Rounding with parity.** Let k_0 = max_{s∈S}|h(s)|. For x ∈ 𝒫_0 and an interval of slices L = {n_1 ≤ h < n_2} let L_− = {n_1 ≤ h < n_1+k_0} and L_+ = {n_2−k_0 ≤ h < n_2}.

**Lemma 12.** Let x ∈ 𝒫_0 and n_2−n_1 ≥ 3k_0. Then the restriction of x to E[L] is a convex combination of matchings N of G[L] which cover all points of L∖(L_−∪L_+) and leave an even number of points of L_− and an even number of points of L_+ uncovered.

*Proof.* For v ∈ L let u_v = x(∂v∖E[L]). Edges from L to H_{n_2} start in L_+, edges from L to {h < n_1} start in L_−, and L_−∩L_+ = ∅; so u_v = 0 for v ∉ L_−∪L_+. Let u_± = Σ_{v∈L_±}u_v ≤ qk_0. Let Ĝ be the finite graph consisting of G[L], of two disjoint cliques K_−, K_+ of the same even size k, and of all edges between L_− and K_− and between L_+ and K_+. Let z = x on E[L], z = u_v/k on the edges from v ∈ L_± to K_±, and z = ξ_± := (1−u_±/k)/(k−1) on the edges inside K_±. For k large, z ≥ 0 and i(k−i)ξ_± ≥ 1 for 2 ≤ i ≤ k−2 (the smallest value is 2(k−2)ξ_± → 2). Clearly z(∂v) = 1 for all v. Let S be an odd set of vertices of Ĝ.

If i = |S∩K_+| satisfies 0 < i < k, then the edges inside K_+ contribute i(k−i)ξ_+ to z(∂S), and for every v ∈ L_+ the edges from v to K_+ contribute at least u_v/k. So z(∂S) ≥ i(k−i)ξ_+ + u_+/k, which is 1 for i ∈ {1,k−1} and at least 1 otherwise. The same holds for K_−.

In the remaining cases S contains all or nothing of each of K_−, K_+. As k is even, S_L = S∩L is odd. Let S̃ ⊂ Γ be the union of S_L, of H_{n_2} if K_+ ⊂ S, and of {h < n_1} if K_− ⊂ S. There are no edges between {h < n_1} and H_{n_2}, so z(∂S) = x(∂S̃). If S contains neither clique, S̃ is odd. If it contains both, the complement L∖S_L of S̃ is odd, because |L| = q(n_2−n_1) is even. If it contains only K_+, S̃ is a half-space with |S̃△H_{n_2}| = |S_L|, so of odd type. If it contains only K_−, the complement (L∖S_L)∪H_{n_2} of S̃ is a half-space of odd type. In all cases x(∂S̃) ≥ 1, since x ∈ 𝒫_0.

By (PM), z is a convex combination of perfect matchings N̂ of Ĝ. The restriction N of N̂ to E[L] leaves uncovered exactly the points matched by N̂ to K_− or K_+; these lie in L_− and L_+ respectively, and their numbers are congruent to |K_±| = k ≡ 0 mod 2. ∎

**9.5. Proof of Proposition 9.** Discard a null set, so that Γ acts freely on X. The map g ↦ g^{−1}x is an isomorphism from G onto the component of x; it maps the slices h^{−1}(n) onto the Δ-orbits. The group Γ/Δ ≅ ℤ acts freely on the standard Borel space X/Δ. For R ∈ ℕ choose a Borel set of *marked* slices such that consecutive marked slices in every component have distance between R and 2R (a maximal Borel set of slices with pairwise distances ≥ R, which exists by the Borel colouring theorem). They cut the components into tiles L = {n_1 ≤ h < n_2}, n_1, n_2 consecutive marked levels.

*Joins.* There is an integer r_1 depending only on G such that any two points of {−k_0 ≤ h < k_0} are joined by a path inside {−r_1 ≤ h < r_1}; by translation the same holds around every level. Let R ≥ 5(r_1+k_0)+1, and let M be a matching which in every tile L is one of the matchings of Lemma 12. The uncovered points near a marked level n lie in {n−k_0 ≤ h < n+k_0} and their number is even (even on both sides). So there is a U(M)-join J contained in the disjoint slabs {n−r_1 ≤ h < n+r_1}, n marked. Since every tile has at least Rq points,

(9.3) μ(U(M)) ≤ 2k_0/R, μ(V(J)) ≤ 2r_1/R.

*Parity.* Let N = M △ J. All N-degrees are odd. *Claim:* |N∩∂H| is odd for every half-space H of odd type. Choose a level n in some tile {n_1 ≤ h < n_2} with n_1+r_1+k_0 ≤ n ≤ n_2−r_1−k_0. No edge of J belongs to ∂H_n. The edges of M in ∂H_n lie inside the tile L. The set L∩H_n has an even number of points, an even number of them (those of L_+) is uncovered, so the number of edges of M leaving L∩H_n inside L is even. So |N∩∂H_n| is even. Modulo 2, |N∩∂H| + |N∩∂H_n| ≡ |N∩∂(H△H_n)| ≡ Σ_{v∈H△H_n}deg_N(v) ≡ |H△H_n| ≡ 1. This proves the claim. For odd S, |N∩∂S| ≡ |S| ≡ 1 as before.

*Fractional matching.* Let L_0 be odd such that every vertex of G lies on a closed walk of length L_0, η = η(1/d,L_0) from Lemma 3, β ∈ (0,1], m = ⌈2d/β⌉. Let 𝒟'_m be defined like 𝒟_m, with all bonds ∂B of size ≤ m, where B is odd or a half-space of odd type; it is locally finite by Lemma 2. Define θ and x as in Lemma 3 with 𝒟'_m in place of 𝒟_m. The proof of Lemma 3 shows without change that x(∂v) = 1, 0 ≤ x ≤ 1, x_e ≤ 2θ_e off M, and x(∂B) ≥ 1 for all bonds ∂B with B odd or a half-space of odd type: large bonds are treated with β, and a small bond contains an edge of J or of M by the parity of |N∩∂B|, and has w(∂B) ≥ 1+1/d by (9.2) if |B| ≠ 1. By Lemma 11, x ∈ 𝒫_0.

*Iteration.* As in Section 6, choose β_k = 2^{−k}/(6d), m_k = ⌈2d/β_k⌉, σ_k from Lemma 5 for 𝒟'_{m_k}, η and δ = 2^{−k}/(6d), and R_k ≥ 5(r_1+k_0)+1 with 2r_1/R_k ≤ σ_k and 2k_0/R_k ≤ 2^{−k}. Let M_1 be obtained from w ∈ 𝒫_0 by choosing in every tile for R_1 one of the matchings of Lemma 12. Given M_k, built from tiles for R_k, let x_k ∈ 𝒫_0 be the function above; its mass outside M_k is at most 2^{−k}. In every tile L for R_{k+1} one of the matchings N of Lemma 12 for x_k satisfies |N∖M_k| ≤ x_k(E[L]∖M_k), because both sides are values of the same linear functional and x_k is a convex combination of these N. Let M_{k+1} be the union of these matchings. Then μ(U(M_{k+1})) ≤ 2^{−k−1} and μ{v : M_{k+1}(v) ≠ M_k(v)} ≤ 2^{−k−1} + 2·2^{−k}. The limit exists almost everywhere and is a measurable perfect matching, as in Section 6. The FIID statement follows as in Section 8. **Proposition 9 and P5 are proved** (P5 given the black boxes for non-amenable groups and for bipartite graphs). ∎

## 10. Proof of P6

Let G = (V,E) be amenable, one-ended, vertex-transitive and not bipartite, A = Aut(G) with the topology of pointwise convergence, o ∈ V, and Ω = [0,1]^V with the product λ of Lebesgue measures and (gω)(v) = ω(g^{−1}v). Let Ω' be the conull invariant Borel set of all ω with pairwise different values. If g ∈ A fixes some ω ∈ Ω', then g = 1.

**The graphing.** Let X be the set of orbits of A on Ω'×V, g(ω,v) = (gω,gv), and π : Ω'×V → X the quotient map. As A is transitive on V, X is the orbit space of the compact group A_o acting continuously on Ω'; it is a standard Borel space and there is a Borel selector X → Ω'. Let μ be the distribution of π(ω,o), ω ~ λ. Since π(ω,go) = π(g^{−1}ω,o), π(ω,v) has distribution μ for every v. Let 𝒢 = {(π(ω,u),π(ω,v)) : ω ∈ Ω', uv ∈ E}. Using the selector, 𝒢 is a finite union of graphs of Borel functions, so it is Borel; it is symmetric. For fixed ω ∈ Ω' the map v ↦ π(ω,v) is injective, because gω = ω implies g = 1, and for the same reason it is an isomorphism from G onto a component of 𝒢. So all components are isomorphic to G.

**𝒢 is p.m.p.** Let C ⊂ 𝒢 be Borel and F(u,v) = λ{ω : (π(ω,u),π(ω,v)) ∈ C} for uv ∈ E, so F(gu,gv) = F(u,v). Then α := ∫#{y : (x,y) ∈ C}dμ(x) = Σ_{v∈N(u)}F(u,v) and α' := ∫#{x : (x,y) ∈ C}dμ(y) = Σ_{v∈N(u)}F(v,u) for every u ∈ V. Sum over u in a finite set K. Both α|K| and α'|K| lie between the sum of F(u,v) over all ordered pairs of adjacent u, v ∈ K and this sum plus |∂K|. So |α−α'|·|K| ≤ |∂K|, and α = α' because G is amenable. So every Borel injection with graph in 𝒢 preserves μ, and by composition so does every Borel injection with graph inside the components.

**𝒢 is hyperfinite.** *Step A.* Let Z ⊂ X be Borel with μ(Z) > 0 and δ > 0. Choose a finite K ⊂ V with |∂K| < δμ(Z)|K|. For ω ∈ Ω' let Q_ω = {π(ω,v) : v ∈ K} ∩ Z. The expectation of |Q_ω| is |K|μ(Z), and the number e(Q_ω, Z∖Q_ω) of edges of 𝒢 between Q_ω and Z∖Q_ω is at most |∂K|. So with positive probability e(Q_ω, Z∖Q_ω) < δ|Q_ω|. Hence the set Z' of all points of Z contained in some set Q ⊂ Z of at most |K| points and of diameter at most diam K, with e(Q, Z∖Q) < δ|Q|, satisfies λ{ω : π(ω,v) ∈ Z' for some v ∈ K} > 0, and so μ(Z') > 0.

*Step B.* Let δ > 0 and Z_0 = X. For n = 1, 2, … let 𝒬_n be a maximal Borel family of pairwise disjoint sets Q ⊂ Z_{n−1}, each inside a component, with |Q| ≤ n, diameter ≤ n and e(Q, Z_{n−1}∖Q) ≤ δ|Q|, and let Z_n = Z_{n−1}∖⋃𝒬_n. (Maximal Borel families exist, because the intersection graph of these sets has bounded degrees and hence a finite Borel colouring.) Let Z = ⋂Z_n. If μ(Z) > 0, then by Step A there is a set Q ⊂ Z, nonempty and finite, with e(Q, Z∖Q) < δ|Q|. For large n the neighbours of Q outside Z are outside Z_{n−1}, so e(Q, Z_{n−1}∖Q) < δ|Q|, |Q| ≤ n, diam Q ≤ n, and Q is disjoint from all members of 𝒬_n since Q ⊂ Z ⊂ Z_n. This contradicts the maximality of 𝒬_n. So μ(Z) = 0. The members of all 𝒬_n (and the points of Z) are the classes of a Borel equivalence relation ℱ with finite classes. Outside a null set an edge between different classes Q ∈ 𝒬_n, Q' ∈ 𝒬_{n'}, n ≤ n', is counted in e(Q, Z_{n−1}∖Q). So the measure of these edges is at most δ and the set of points with a neighbour in another class has measure at most 2δ. As δ was arbitrary, 𝒢 is hyperfinite.

**Conclusion.** By P1, 𝒢 has a measurable perfect matching M. For ω ∈ Ω' let M(ω) = {uv ∈ E : (π(ω,u),π(ω,v)) ∈ M}. The set of points of X without exactly one partner is null, and each π(ω,v) has distribution μ; so for almost every ω, M(ω) is a perfect matching of G. Since π(gω,gu) = π(ω,u), M(gω) = gM(ω). **P6 is proved.** ∎

**Remark (hyperfiniteness is automatic in P1 if G is amenable).** Let 𝒢 be any p.m.p. graphing with components isomorphic to an amenable vertex-transitive graph G. For x ∈ X let φ_x be a random isomorphism from G to the component of x with φ_x(o) = x, distributed according to the Haar measure of the stabiliser A_o. For v ∈ V the point φ_x(v) is uniformly distributed on a set O_v(x) with |A_o v| elements, and #{x : y ∈ O_v(x)} = |A_v o|. By mass transport |A_o v| = |A_v o|, and if x has distribution μ, then so has φ_x(v). So Step A works with Q = φ_x(K) ∩ Z, and Step B is unchanged. Conversely, a hyperfinite 𝒢 has finite classes with small boundary, so G is amenable.

## 11. Role of the hypotheses, attempts to refute

- **Growth.** In my earlier report on subexponential growth a matching was repaired exactly inside a tube of constant width around a sparse connected set, and for exponential growth the boundary of such a tube can spoil its interior. I first tried to turn this into a counterexample to P1. It is not one: here the perturbation x − M is spread over the whole component with density O(θ). Its total mass is small only because Y is sparse (Lemma 5: first the radius R is fixed, then μ(Y) is made small), and integrality is restored only at the end, on tiles with small boundary. The decay rate η is never compared with the growth rate.
- **One-endedness** is used in Lemma 1 and in Lemma 7. It cannot be dropped in P2: the graph of the Bernoulli shift of ℤ×ℤ/3 with S = {(±1,0),(0,±1)} is hyperfinite and satisfies (a), (b), (c) with w = c = 1/4 (Lemma 8), but by 9.1 it has no measurable perfect matching. In this graph the set of the slices 1,…,k, k odd, has two far apart boundary parts of weight 3/4 each, and U-joins of small measure need not exist.
- **Uniformity.** The components in P2 may be one-ended in a non-uniform way. A first version of my proof used a radius s such that near every edge of a bond ∂S, S odd, the weight of ∂S inside the ball of radius s is at least 1+c/2. For transitive graphs this is true by compactness, in general it is false. The constant background β together with Lemma 2 makes such a radius unnecessary.
- **Non-bipartiteness**, condition (c), is used only for the local correction of the vertex sums. In a bipartite graph the imbalance between the two classes cannot be corrected locally, and the argument says nothing.
- **Slack**, condition (b), is what makes θw + (1−θ)M feasible: without it the factor (1−τ/c)e^{−η} could not be absorbed. In P1 it fails exactly for graphs partitioned into d-cliques, which have a canonical perfect matching.
- **Hyperfiniteness** is used in Lemma 4 (tiles) and Lemma 7.
- **Order of the constants.** η depends on (c,L) only; then β_k, m_k, σ_k, ε_k are chosen in this order, before any matching is constructed. The matchings M_k have uncovered sets that need not decrease; only the summability of their measures is used.
- **Degenerate cases.** If U = ∅ in a component, then x = βw+(1−β)M there, which is feasible. If M = ∅, only x = w is used. Ergodicity is never used.

## 12. Numerical check of Lemma 3 (not part of the proof)

`code_blind_A/fraction_test.cpp`, output in `output_fraction_test.txt`. On finite quotients of BS(1,2) (60 and 378 vertices) and of a Sol lattice (48 and 250 vertices), and on a triangular torus, I took matchings with 2–6 uncovered vertices, a join J inside a breadth first search tree, θ = max(0.02, e^{−η dist(·,V(J))}) with the graph distance, and corrections along odd closed walks of length 5 or 3. The minimum of x(∂S) over all odd S was computed exactly with a Gomory–Hu tree (Padberg–Rao). For η ≤ 0.1 always x ≥ 0, vertex sums 1 up to rounding, and minimum odd cut 1, attained at single vertices. For η = 0.4 positivity fails, as the condition "η small" suggests. As a negative control, on the long cylinder C_60 × K_3, where two far apart cross-sections form one bond, the graph distance is not adapted to the small bonds, and for η = 0.2 the program finds a violated odd set (87 vertices, x(∂S) = 0.79).

`halfspace_check.py` (output in `output_halfspace_check.txt`) checks Lemma 10 by brute force for nine non-bipartite Cayley graphs of ℤ×Δ with Δ = ℤ/2, ℤ/4, ℤ/6, (ℤ/2)²: the minimum of |∂H| over half-spaces of odd type that differ from {h ≥ n} in a window of 3–7 slices is always at least d+2. For the excluded cases (bipartite; an involution in S) it is d in the two examples tried.

## 13. P7: literature

Searches were made between 23:49 and 23:53 PT, after all proofs had been written and saved (23:48 PT): arXiv listings (28 queries on perfect matchings, graphings, factors of IID, one-ended and amenable graphs, in this and in my earlier task), the lists of papers citing Lyons–Nazarov, Csóka–Lippner and Bowen–Kun–Sabok, and one general web search. No text from a copy of this project appeared.

- *Known:* non-amenable groups (Lyons–Nazarov for bipartite graphs, Csóka–Lippner in general); all bipartite Cayley graphs, and all regular one-ended hyperfinite bipartite graphings (Bowen–Kun–Sabok, arXiv:2106.01988, Theorem 1.4, Corollary 1.2); abelian groups of rank ≥ 2 with arbitrary S, even with Borel edge colourings in |S| colours (Weilacher, arXiv:2104.14646, Theorem 2).
- *Status of the question:* Bowen–Kun–Sabok state that they expect the non-bipartite amenable one-ended case and ask it as Question 1.5; in the Kechris–Marks survey (version of October 2020) the general question of Lyons–Nazarov is Problem 14.5. A 2025 lecture series of one of the authors and the papers of 2025–2026 that cite Bowen–Kun–Sabok (among them arXiv:2512.17071, 2602.05185, 2606.11558, 2610.13551, 2611.31136, 2612.10338) treat other questions; I found no answer to Question 1.5.
- *Related, but different:* Baire category analogue for non-amenable vertex-transitive graphs (arXiv:2310.20047); Borel *fractional* perfect matchings in quasi-transitive amenable graphs (arXiv:2501.07352).

**Verdict on P7: SUPPORTED** (a search cannot prove novelty), with two precisions. (1) If S contains an element of finite even order, a perfect matching is immediate for every free action; this is noted in the Kechris–Marks survey. So "has not been answered" should be read as "has not been answered in general". (2) Special cases of P1 and P3 are in print: abelian groups of rank ≥ 2 (Weilacher).

## 14. Imported statements and limits of this reconstruction

- *Edmonds' polytope theorems:* wording checked in the text of Lovász–Plummer, Theorems 7.3.1 and 7.3.4.
- *Csóka–Lippner, Theorem 1.1* and *Bowen–Kun–Sabok, Theorem 1.4 and Corollary 1.2:* wording checked in arXiv:1211.2374 and arXiv:2106.01988v2. Their proofs were not re-derived. They enter only in P4 and P5 (non-amenable groups, bipartite graphs).
- *Borel colourings* (Kechris–Solecki–Todorcevic, Proposition 4.6): used only for the existence of maximal Borel families in Sections 9.5 and 10; wording checked through a quotation in a later paper.
- *Ornstein–Weiss theorem, Stallings' theorem, structure of two-ended groups* (Scott–Wall, Theorem 5.12): quoted from memory as textbook facts; the last one agrees with its quotation in arXiv:2106.01988, Section 9.
- *One-ended spanning forests:* used only in the remark after Lemma 7. Conley–Gaboriau–Marks–Tucker-Drob, arXiv:2104.07431, Theorem 2.1: an aperiodic locally finite p.m.p. graph has a Borel a.e. one-ended spanning subforest if and only if it is nowhere two-ended.
- Black boxes not used: Csóka–Lippner Lemma 2.5 (proved here as Lemma 8), item (6)(e) of the problem sheet (replaced by Proposition 9).
- *Corrections to the statements:* none needed for P1–P6. For P7 see above. In P1 the hypothesis "hyperfinite" is equivalent to "G is amenable" (remark in Section 10).
- *Not proved:* nothing beyond the statements; no Borel matching defined at every point, no rates. The constants are not optimised.
