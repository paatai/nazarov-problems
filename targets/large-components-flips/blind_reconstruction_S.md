Curated by Paata Ivanisvili

# N091, statements S: blind reconstruction

Started: Wed Dec 30 12:23:03 AM PST 2026
Level 1. Input: targets/large-components-flips/blind_statements_S.md (md5 57c4ce93…). Not opened: constructor_S.md, folder "old", other_reader_*, audits. Used: my own report n091_uncond_blind_reconstruction.md
(called [U] below: Lemma 3.2 on non-degeneracy, nets, Kac-Rice with marks, the arc argument 7.1(1)).

## Status table (updated after every step)
| Claim | Verdict |
|---|---|
| Deterministic lemma (domains -> components) | PROVED (level 1) |
| Theorem B | PROVED (level 1) |
| Theorem C | PROVED (level 1), with C = 3000 or larger |
| Corollary B' | PROVED (level 1) |

## Step 0: tests and plan
- No upper bound for π₄ is available, so the four sectors at a saddle may be joined only very far away. So one cannot close a component near one saddle; the count has to be global.
- Idea: *pin* k saddles with |f| tiny and four arms up to R at the value 0. The nodal set becomes a planar 4-regular graph with k vertices, so it has at least k+2 faces incident to vertices, of average degree < 4, all of diameter >= R (each contains a sector). Now give the k saddles random
  signs: a face is a nodal domain of its own if all its vertices are "closed" for it; this has probability >= p^{deg}. So the mean number of large nodal domains is >= ck-C, and large domains give large components.
- Test of extreme graphs: all k saddles between the same two domains (2 faces of one sign, k of the other): with random signs about k/2 large domains; all in a chain: the same by duality. Fine.
- Theorem B: with |f| <= n^{-2+0.02} there are only n^{0.02} such saddles on the whole sphere; they are far apart, their signs can be made almost independent. Theorem C: n²θ^C saddles, more than the dimension 2n+1 of the space, so no joint independence;
  but only the <= 8 vertices of one face of low degree have to be moved at a time.
- Antipodes: f(-x) = (-1)^n f(x), so signs at y and -y are linked. For odd n a face incident to y and -y cannot be closed at both. At most 4 faces are concerned (Step 2). This explains the constants "-3", "-C".

## Step 1: deterministic lemmas
**Lemma 1 (the quoted lemma) — PROVED.** Let T be the tree with the nodal domains as vertices and the nodal circles as edges. If diam γ < d/2 (d/2 <= n/8), x in γ, then γ lies in B(x,d/2), whose complement is connected; so one side of γ, the small side, lies in B(x,d/2) and contains
no set of diameter >= d. Remove from T all edges of diameter < d/2. No removed edge separates two of the m given domains (one of them would be on the small side); so these lie in one component T' of the rest, a tree with >= m vertices, hence >= m-1 edges, all circles of diameter >= d/2.  QED
**Pinned functions.** Let g be C² on S with finitely many critical zeros, all non-degenerate saddles; Z their set, k = |Z| >= 1. *Faces* are the components of {g ≠ 0}; a face is incident to z in Z if it contains a sector at z; deg v = number of the sectors at points of Z that lie in v. So Σ_v deg v = 4k.
**Lemma 2.** (a) At least k+2 faces are incident to Z. (b) If g(-x) = ±g(x) for all x, at most 4 faces are incident to both z and -z for some z in Z.
*Proof.* (a) Let Γ_1,...,Γ_c be the components of {g = 0} that meet Z, k_i = |Z∩Γ_i|. Γ_i is a connected planar graph with k_i vertices and 2k_i edges, so S∖Γ_i has k_i+2 components U, all with connected boundary; the points of U near ∂U belong to one face φ(i,U), incident to Z. The graph with
the vertices Γ_i and all faces and an edge (i,U) between Γ_i and φ(i,U) is a forest: the different U at Γ_i cannot be connected without Γ_i. So Σ(k_i+2) <= c+#{faces incident to Z}-1, i.e. #faces >= k+c+1.
(b) If v is incident to z and -z, let γ be a curve from z to -z with interior in v; κ = γ∪(-γ) is a closed curve, not contractible in the projective plane P = S/±. If v' is another such face, with z', κ', then κ and κ' meet (two non-contractible closed curves in P meet). If v' is not ±v, the faces
±v, ±v' are disjoint from each other, so the common points are ends: z' = ±z. So all such faces contain a sector at the same z: at most 4.  QED
**Lemma 3.** If y is a non-degenerate zero saddle of g, B(y,r) contains no other critical zero, r < πn/2, and no two of the four sectors at y are joined in B(y,r), then every face incident to y has diameter >= r. *Proof.* [U, 7.1(1)]: the four zero arcs that start at y reach ∂B(y,r) (an arc that returned to y would join two sectors along
one of its sides); a sector contains points next to such an arc.  QED
**Lemma 4 (small displacement).** Let f_u = f+uh, 0 <= u <= 1, on an open set W, |h| <= t, |∇h| <= a, and |∇f| >= 2a at all points of W with |f| <= 2t. There are continuous curves x_u, x_0 = x, |x_u-x| <= t/a, with sign f_u(x_u) = sign f(x), depending continuously and injectively on x, for all x with d(x,S∖W) > t/a.
*Proof.* Flow of V_u = -χ(f_u/t)h∇f_u/|∇f_u|², χ = 1 on [-½,½], χ = 0 off [-1,1]: where χ ≠ 0, |f| <= 2t, |∇f_u| >= a, |V_u| <= t/a; d/du f_u(x_u) = (1-χ)h vanishes near f_u = 0.  QED

## Step 2: probabilistic facts (f = f_n on the sphere of radius n, n >= n_0; ϵ := 1/300)
**(P1)** K(x,y) = E f(x)f(y) = P_n(cos(d/n)). Bernstein's inequality |P_n(cos τ)| <= (2/(πn sin τ))^{1/2} and interior elliptic estimates (K(·,y) is an eigenfunction, eigenvalue n(n+1)/n² ~ 1) give for all derivatives of order <= 12: |∂K(x,y)| <= C min(1, d(x,y)^{-1/2}+d(x,-y)^{-1/2}).
**(P2)** (f(x),∇f(x)) and the traceless part (a,b) of ∇²f(x) are independent Gaussian vectors with covariances between c and C; if f(x) = 0, det∇²f(x) = -(a²+b²) ([U], 1.1). **(P3)** For r = d(x,x') <= πn/2 the density of (f,∇f)(x),(f,∇f)(x') is <= C max(1,r^{-5}) ([U], 3.2(i): given the 1-jet at x,
(∇f(x')/r, (f(x')-…)/r³) is uniformly non-degenerate for r <= 2; compactness and (P1) for r >= 2).
**(P4) Kac-Rice.** For a critical point y of f put f_y = f-f(y)K(·,y); it has a zero critical point at y. Given f(y) = v, ∇f(y) = 0, f_y has the law of f given the zero 1-jet at y, for every v, and det∇²f(y) = det∇²f_y(y)+O(v²). So for t <= 1, events 𝓑 and a set Q of positive measure
(2.1) E#{y in Q critical, |f(y)| <= t, f_y in 𝓑} = |Q|·t·κ_n·(π(𝓑)+O(t²)), 0 < c <= κ_n <= C, π = law of f° (centre y).
**Near-critical points.** For 0 < t < t_0 let 𝒩_t = {x : |f(x)| <= t, |∇f(x)| <= t^{0.9}}. Let r_* in [1,n]. A point x in 𝒩_t is *abnormal* if (a1) ||f||_{C^6(B(x,r_*))} > t^{-ϵ}, or (a2) |det∇²f(x)| <= t^{10ϵ}, or (a3) there is x' in 𝒩_t with t^{20ϵ} <= d(x,x') <= r_*; otherwise *normal*.
**Lemma 5.** For a disc Q of radius 1: P(Q contains an abnormal point) <= C(r_*²e^{-ct^{-2ϵ}}+t^{1+8ϵ}+t^{2-64ϵ}+r_*²t^{2-4ϵ}).
*Proof.* (a1): Gaussian tails. Off (a1) take a net of mesh t^{0.9} (t^{-1.8} points per unit area). If x in 𝒩_t, the next net point z has |f(z)| <= 2t, |∇f(z)| <= 2t^{0.9-ϵ}: probability Ct·t^{1.8-2ϵ}. (a2): in addition a²+b² <= 3t^{10ϵ}, probability Ct^{10ϵ}; sum: t^{1+8ϵ}. (a3): pairs of net points at distance ~ r:
<= Ct^{-3.6}r² pairs, probability <= C max(1,r^{-5})(t^{2.8-2ϵ})²; sum over dyadic r from t^{20ϵ} to r_*: t^{2-4ϵ}(t^{-60ϵ}+r_*²).  QED
**Normal points.** If x is normal, f has exactly one critical point y in B(x,2t^{20ϵ}); d(x,y) <= t^{0.8}, |f(y)| <= 2t, |det∇²f(y)| >= ½t^{10ϵ}; all points of 𝒩_t in B(x,r_*) lie in B(y,2t^{20ϵ}) (Newton; ϵ = 1/300). In B(y,t^{13ϵ}) f-f(y) is a standard saddle. Such y are called normal near-zero saddles.

## Step 3: joining radius, pinning
For a function g with a non-degenerate zero saddle y let ρ_g(y) in (0,∞] be the infimum of the r for which two sectors of the same sign at y are joined in B(y,r). For a critical point y of f: ρ_f(y) := ρ_{f_y}(y), f_y as in (P4). So π₄(R) = π(ρ >= R) up to a null set.
**Lemma 6 (stability).** Let y be a normal near-zero saddle of f at the level C_0t (isolation radius r_*), |f(y)| <= 4t, and let g_0, g_1 be C²-functions on B(y,r_*), each with a zero saddle y_i in B(y,t^{0.8}), with |g_i-f|, |∇(g_i-f)| <= C_1t off B(y,t^{14ϵ}) and |∇^j(g_i-f)| <= t^{0.9} (j <= 2) in B(y,t^{14ϵ}). Then |ρ_{g_0}(y_0)-ρ_{g_1}(y_1)| <= t^{0.05} if one of them is <= r_*-1;
g_i has no other critical zero in B(y,r_*-1). (C_0 depends on C_1, t < t_0.)
*Proof.* In B(y,t^{13ϵ}) both functions are standard saddles with nearly equal sectors (∇²f(y) has the eigenvalues ±λ+O(t), λ >= ct^{5ϵ}, ||f||_{C³} <= t^{-ϵ}). Off B(y,t^{14ϵ}), |f| <= C_0t implies |∇f| > (C_0t)^{0.9} in B(y,r_*) (else a second point of 𝒩_{C_0t}). So Lemma 4 applies to g_0 -> g_1 with t/a <= Ct^{0.1}: a curve in {g_0 > 0} that joins two sectors has a part outside B(y,½t^{13ϵ})
that joins them; it is moved by <= Ct^{0.1} into {g_1 > 0}, and its ends stay in the sectors.  QED
**Pinning.** Let y be a normal near-zero saddle of f (level C_0t), |f(y)| <= 4t. Replace f in B(y,t^{14ϵ}) by f-f(y)χ, χ a cut-off = 1 in the half disc. This creates a zero saddle at y and no other critical zero (|f(y)∇χ| <= Ct^{1-14ϵ}, but |∇f| >= ct^{19ϵ} where ∇χ ≠ 0), and the hypotheses of Lemma 6 hold. Faces are changed only near y. If f(y) > 0, the
negative sectors at y are separated at y for f, the positive ones are connected through y ("closed for negative faces"); reversed for f(y) < 0. So: **(3.1)** *let g be f pinned at a set Z of such saddles, v a face of g of sign τ. If sign f(y) = -τ for all y in Z incident to v, then v, slightly shrunk near these y, is a nodal
domain of f.* (In the disc around y the set {τg > 0} consists of two sectors, both in faces incident to y; and τf < τg there if sign f(y) = -τ.)

## Step 4: Theorem B — PROVED
We may assume n^{0.01}π₄(R) >= A, A a large absolute constant (else the right side is <= 0 for c <= 3/A). δ = 1/50, s = n^{-2+δ}, L = log n, t = 4sL, r_* = n^{0.9}, f = (1-s²)^{1/2}f_1+sf_2 with independent copies f_1, f_2 of f_n.
**4.1 Good event.** 𝒢: no abnormal point of f_1 at the level C_0t; #𝒴 <= n^{0.1}, 𝒴 = {normal near-zero saddles y of f_1 with |f_1(y)| <= t}; |f_i|, |∇f_i|, |∇²f_i| <= L on S (i = 1,2). By Lemma 5 (n² discs), P(𝒢^c) <= n^{-0.03}: the terms are n^δt^{8ϵ}L <= n^{-0.032}, n²t^{2-64ϵ}, n^{3.8}t^{2-4ϵ} <= n^{-0.12}, and
E#𝒴 <= Cn^δL. On 𝒢: 𝒴 = -𝒴, the distances in 𝒴 are >= n^{0.9}/2; f-f_1 = O(sL) in C²; the critical zeros that can occur between f_1 and f lie at the points of 𝒴; near y in 𝒴 f has one critical point y', f(y') = f_1(y)+sf_2(y)+O(s^{1.5}).
**4.2 Good saddles.** 𝒴_g = {y in 𝒴 : |f_1(y)| <= s, ρ_{f_1}(y) >= R}, k = #𝒴_g. For any pinned version g of f_1 or f (at sets containing y), Lemmas 6 and 3 give: every face incident to y has diameter >= R-1 >= R/2. By (P4), for k* = #{critical y : |f_1(y)| <= s, ρ >= R}, Ek* >= c n^δπ₄(R)-1, and E(k*)² <= Cn^{2δ} (two-point
Kac-Rice: with values v, v' at distance r <= 1 the density is <= Cr^{-5}e^{-c(v-v')²/r⁶} and both determinants are O(r²+sr) in mean square; these pairs give O(n²s²); y' near -y is the pair (y,-y')). So E[k*;𝒢^c] <= Cn^{δ-0.015} <= ½Ek*, since Ek* >= cAn^{δ-0.01}-1. Hence E[k;𝒢] >= c n^δπ₄(R).
**4.3 Signs.** Fix f_1 with its part of 𝒢. Let y_1,...,y_m, 2m = #𝒴 <= n^{0.1}, represent 𝒴 mod ±. The covariances of the f_2(y_i) are O(n^{-0.45}) by (P1), so the law of (f_2(y_i))_i has total variation distance <= n^{-0.3} from m independent standard normal variables (relative entropy <= C Σ|K(y_i,y_j)|²).
Let σ_i = sign f(y_i'). By 4.1 σ_i = sign((1-s²)^{1/2}f_1(y_i)+sf_2(y_i)) except with probability <= Cs^{0.4}. So, up to total variation 2n^{-0.3}, the σ_i are independent, and for y_i in 𝒴_g both signs have probability >= p_0 = 0.15 (|f_1(y_i)| <= s, P(N(0,1) > 1.01) > 0.15). Moreover f(-y_i') = (-1)^nf(y_i').
**4.4 Faces.** Let g be f pinned at the points y', y in 𝒴_g; g(-x) = ±g(x). *The incidence structure of the faces of g with 𝒴_g depends only on f_1 and on the signs σ_i with y_i not in 𝒴_g*: f_1 pinned at all of 𝒴 and f pinned at all y', y in 𝒴, are joined by a path of functions whose only critical zeros are the pinned saddles
(4.1), so their zero sets are ambient isotopic; then the points outside 𝒴_g are resolved according to σ_i. By Lemma 2, >= k+2 faces of g are incident to 𝒴_g, their degrees add up to 4k, and all but <= 4 of them are not incident to a pair y', -y'. For these the sign pattern "closed" of (3.1) has probability >= p_0^{deg v} in the
independent model. If k >= 4, at least k-2 such faces have mean degree <= 4k/(k-2) <= 8, so by convexity the mean number of closed faces is >= p_0^8(k-2)-4k·2n^{-0.3}; for k <= 3 this is trivial with k-3 in place of k-2.
**4.5 Conclusion.** Closed faces are (shrunk) nodal domains of f of diameter >= R-2 >= R/2 (4.2). So E#{nodal domains of diameter >= R/2} >= p_0^8(E[k;𝒢]-3)-½, and by Lemma 1 with d = R/2 <= n/4: EN_{R/4} >= p_0^8E[k;𝒢]-2 >= c n^δπ₄(R)-2.  QED
*Parity.* n even: σ_{-y} = σ_y; n odd: σ_{-y} = -σ_y. Both are covered, since only faces that see at most one of y, -y are used.

## Step 5: Theorem C
**5.0 Parameters.** C_1 = 150, C >= 20C_1 (large, chosen at the end), ϵ = 1/300, s = θ^{C_1}, t = C_*s (C_* large absolute), r_* = s^{-1/10}. If n²θ^C <= C/c, the right side is <= 0. So let n²θ^C >= 1; then n >= s^{-10}. Since θ <= 1/R: R <= s^{-1/150}, so 4R < r_*/100, and s <= R_0^{-150} is as small as we like.
**5.1 Bad points.** A *borderline* point is a critical point y of f with | |f(y)|-s | <= s^{1.04}, or with |f(y)| <= 2s and |ρ_f(y)-ρ_0| <= s^{0.04}. Here ρ_0 in [3R,4R-1] is chosen so that π(|ρ-ρ_0| <= s^{0.04}) <= 4s^{0.04} (average over ρ_0). Let 𝒜 be the set of all abnormal points of 𝒩_t (with the
isolation radius r_*) and all borderline points; 𝒜 = -𝒜. By Lemma 5 and (2.1), for a disc Q of radius 1: P(Q∩𝒜 ≠ ∅) <= Cs^{1+8ϵ}.
**5.2 The graph.** Z = {critical points y of f, normal (as points of 𝒩_t), |f(y)| <= s, ρ_f(y) >= ρ_0}, k = #Z, g = f pinned at Z. Then Z = -Z, distances in Z are >= r_*, g(-x) = ±g(x), and Z is the set of critical zeros of g. By Lemmas 6 and 3 every face incident to Z has diameter >= ρ_0-1.
*Ek >= c n²sπ₄(4R).* By (2.1) (ρ_0 <= 4R, s² << π₄(4R)) this holds for all critical y with |f(y)| <= s, ρ_f(y) >= ρ_0. The mean number of abnormal critical y with |f(y)| <= s is <= Cn²s·s^{10ϵ}: (2.1) with (a1) (Gaussian tails), (a2) (E[|det|; |det| <= t^{10ϵ}]), (a3) (net of x' given the 1-jet at y: probability
<= C(t^{1-62ϵ}+r_*²t^{1-2ϵ}) <= t^{0.7}, and Cauchy-Schwarz for the weight |det|). And s^{10ϵ} = θ^5 << π₄(4R).
*Good faces*: faces w of g incident to Z with deg w <= 8, not incident to a pair y, -y, and d(w,𝒜) > 2. By Lemma 2 there are >= k+2-4k/9 faces of degree <= 8 incident to Z if k >= 1; <= 4 are lost for antipodal pairs. If a face w of diameter > 20 has distance <= 2 from a disc Q of centre q, it crosses the circles of radii 3.5 and 4.5
about q; on one of them g = f; so there are <= 2+ν_Q such faces, ν_Q = number of zeros of f on the two circles. All moments of ν_Q are bounded (Jensen's formula: ν_Q <= C log(M/m), M = sup of the holomorphic extension of f, m = |f| at a point of the circle). By Hölder the mean number of faces lost by d(w,𝒜) <= 2 is
<= Cn²s^{1+4ϵ}, and s^{4ϵ} = θ² << π₄(4R). So **(5.1)** E#{good faces} >= ½Ek-4-Cn²s^{1+4ϵ} >= c n²sπ₄(4R)-4.
**5.3 Harmless flips.** **Lemma 7.** Let ĝ be a function with zero saddles at the points of a finite set H (and perhaps others), the balls B(y,ρ_0), y in H, being disjoint, and suppose that for each y in H two sectors of the same sign at y are joined in B(y,ρ_0). For σ : H -> {±} let ĝ^σ be ĝ, resolved at each y in H with the sign σ(y).
Let w be a face of ĝ^σ of sign τ with a point p outside all these balls. Then the face w' of ĝ^{σ'} of sign τ with p in w' coincides with w outside the balls B(y,ρ_0), y in H.
*Proof.* Change one sign at a time, at y. Let A, A' be the two τ-sectors at y. If they are joined by a curve α in {τĝ > 0}∩B(y,ρ_0), then both resolutions have the same components of {τ· > 0}, up to the small disc around y. If not, the (-τ)-sectors are joined there; with y this gives a Jordan curve in {τĝ < 0}∪{y} inside B(y,ρ_0);
it separates A from A', so the component D of {τĝ > 0} that contains one of them, say A, lies in B(y,ρ_0). The two resolutions differ only in this: D is joined to the component of A' or not. This does not matter outside B(y,ρ_0).  QED
**5.4 Transfer.** Let Y = {y_1,...,y_j}, 1 <= j <= 8, be points with d(y_i,y_l), d(y_i,-y_l) >= r_* (i ≠ l) and d(y_i,-y_i) >= r_*. By (P1), (P2) the covariance matrix of the 1-jets at Y is block-diagonal up to O(s^{0.05}), so it has a bounded inverse, and given f(y_i) = v_i, ∇f(y_i) = 0 the field f has the law of
(5.2) f^v = f⁰+Σv_iG_i, with f⁰ independent of v, G_i(y_l) = δ_il, ∇G_i(y_l) = 0, G_i = K(·,y_i)+O(s^{0.05}) with all derivatives of order <= 6; so |G_i| <= C, and |G_i| <= Cs^{0.05} outside B(y_i,r_*/4)∪B(-y_i,r_*/4).
For a function f and a nodal domain w' of f let Y(f,w') be the set of all critical points y of f with 0 < |f(y)| < s, ρ_f(y) >= ρ_0, d(y,w') <= s^{0.4}. Let T(f,Y) be the event: f has a nodal domain w' of diameter >= ρ_0-2 with Y(f,w') = Y.
**Lemma 8.** Fix Y and f⁰, let v in [-s,s]^j, and suppose that f = f^v has a good face w (sign τ) whose set of incident points of Z is exactly Y. Then T(f^{v'},Y) holds for almost all v' with 0 < -τv'_i < s (i = 1,...,j), and |det∇²f^{v'}(y_i)| >= ½|det∇²f^v(y_i)|.
*Proof, part 1 (isotopy).* f' = f^{v'} (without critical zeros, for a.e. v'), h = f'-f, f_u = f+uh: h = O(s) in C², h = O(s^{1.05}) outside the balls B(±y_i,r_*/4). The last claim is clear, since |det∇²f(y_i)| >= t^{10ϵ}. Let W = {x : d(x,𝒜) > 1}. A critical zero of f_u in W lies in 𝒩_t (C_* large) and is normal; so it is the critical point y(u) of f_u near a
normal, not borderline critical point y in 𝒩_t of f (y(0) = y; y(1) belongs to f'). Different such y have distance >= r_*. Let H be the set of those y not in Z for which f_u(y(u)) = 0 for some u. As ±y_i in Z, y in H has distance >= r_* from ±y_i, so |f(y)| <= Cs^{1.05} < s; as y is not in Z, ρ_f(y) < ρ_0, and as y is not borderline, ρ_f(y) < ρ_0-s^{0.04}.
Let ĝ_u be f_u, pinned at all y(u), y in Z∪H. In W, ĝ_u has no critical zeros except these. So (Lemma 4 off the discs B(y,t^{14ϵ}), Morse lemma with parameters in these discs, for all normal y, pinned or not) there are homeomorphisms Φ_u, defined at distance >= 3/2 from 𝒜, moving points by <= t^{13ϵ}, with {±ĝ_0 > 0} -> {±ĝ_u > 0}, y -> y(u).
*Part 2 (flips).* Let σ(y) = sign f(y), σ'(y) = sign f'(y(1)) for y in H. Then g = f pinned at Z is ĝ_0 resolved with σ, and g' := f' pinned at the y(1), y in Z, is ĝ_1 resolved with σ' (near w). Let w_1 = Φ_1(w), a face of ĝ_1 resolved with σ. The balls B(y(1),ρ_0), y in H, are disjoint and far from Y; by Lemma 6 two sectors of the same
sign at y(1) are joined in B(y(1),ρ_0) for ĝ_1. By Lemma 7 there is a face w'_0 of g' of sign τ that coincides with w_1 outside these balls (p = a point of w_1 close to a point of Y). Only the y in H incident to w or to w'_0 matter; they are not in 𝒜, and a ball B(y,r_*) with y normal contains no other point of 𝒩_t, so
also the pieces added in B(y(1),ρ_0) are far from 𝒜 and from Z. Hence the points of Z at which w'_0 has a sector are the same as for w: exactly those of Y. By Lemmas 6 and 3 at a point of Y, w'_0 has diameter >= ρ_0-1. The signs of f' at the points of Y are -τ. By (3.1) w'_0, shrunk near Y, is a nodal domain w' of f', of diameter >= ρ_0-2.
*Part 3 (Y(f',w') = Y).* "⊃": 0 < |f'(y_i)| = |v'_i| < s; w' comes within s^{0.4} of y_i (f'(y_i) = O(s), and |det| >= ½t^{10ϵ}); f'_{y_i}-f_{y_i} = O(s^{1.05}) in B(y_i,r_*/4), and y_i is not borderline (d(w,𝒜) > 2), so ρ_{f'}(y_i) >= ρ_0+s^{0.04}-t^{0.05} >= ρ_0 by Lemma 6.
"⊂": let y' be a critical point of f', |f'(y')| < s, ρ_{f'}(y') >= ρ_0, d(y',w') <= s^{0.4}. Then y' is in 𝒩_t. If y' is in B(y(1),ρ_0+1) with y in H incident to w or w'_0, then y' = y(1), but ρ_{f'}(y(1)) < ρ_0 by Lemma 6: impossible. So y' is within distance 1 of w, hence y' is not within 1 of 𝒜, and it is near a normal critical point y of f,
not borderline. If y = y_i, we are done. y = -y_i is impossible: w has no sector at -y_i, so d(w,-y_i) >= t^{14ϵ}/2. Otherwise d(y,±y_i) >= r_* for all i, |f(y)-f'(y')| <= Cs^{1.05}, |ρ_f(y)-ρ_{f'}(y')| <= t^{0.05}, and y not borderline gives |f(y)| < s, ρ_f(y) >= ρ_0: y is in Z. As w' comes within s^{0.4} of y', w'_0 has a sector at y,
so y is in Y, a contradiction.  QED
**5.5 Counting.** Let G_j be the number of good faces with exactly j incident points of Z (1 <= j <= 8), N_j = #{Y : #Y = j, T(f,Y)}, M = #{nodal domains of f of diameter >= ρ_0-2}. A nodal domain w' determines Y(f,w'), so Σ_jN_j <= M. By Kac-Rice for j-tuples (uniformly non-degenerate 1-jets, 5.4)
EG_j = (1/j!)∫dY∫_{[-s,s]^j}dv p_Y(v)E[Π_i|det∇²f^v(y_i)|·#{good w with incident set Y}], EN_j >= (1/j!)∫dY∫_{[-s,s]^j}dv' p_Y(v')E[Π_i|det∇²f^{v'}(y_i)|1_{T(f^{v'},Y)}],
Y over the sets of 5.4, p_Y(v) = density of the 1-jets at (v_i,0)_i; p_Y(v) <= 2p_Y(v'). Fix Y, f⁰. A point of Y has 4 sectors, so # <= 4. Let V be the set of v with # >= 1; if V is not empty take v in V with Π|det| >= ½sup_V. By Lemma 8 the inner integral of the first line is <= 4(2s)^j·2Π|det∇²f^v(y_i)| <= 8·4^j·∫(...)dv'
over the box {0 < -τv'_i < s} of volume s^j. So EG_j <= 2^{20}EN_j, and with (5.1): EM >= 2^{-20}E#{good faces} >= c n²sπ₄(4R)-1.
**5.6 Conclusion.** d = ρ_0-2 satisfies 2R <= d <= 4R <= n/4 (if the constant c in R <= cn is <= 1/16). Lemma 1: N_R >= N_{d/2} >= M-1. So EN_R >= c n²θ^{C_1}π₄(4R)-2 >= c n²θ^{C_1+1}-2 >= c n²θ^C-C.  QED

## Step 6: Corollary B' — PROVED (from Theorem B)
R = 4n^{1-α}. If 1-α < min(0.4,c_2) and n is large, R_0 <= R <= min(n^{0.4},n^{c_2}). So EN_{n^{1-α}} = EN_{R/4} >= c n^{0.01}·cR^{-C_2}-3 >= c'n^{0.01-C_2(1-α)}-3 >= c'n^{0.006}-3 >= c n^{0.005}, if C_2(1-α) <= 0.004 and n is large.  QED

## Step 7: second (hostile) reading
1. *Order of choices in Theorem C*: ϵ = 1/300, C_1 = 150, C_*, then R_0 (s <= R_0^{-150} small), then C, c. Exponents used: R <= s^{-1/150} << r_* = s^{-0.1} <= n^{0.01}; P(Q∩𝒜 ≠ ∅) <= Cs^{1+8ϵ} (borderline: s^{1.04}, (a3): s^{1.78}); s^{4ϵ} = θ² <= π₄(4R)/R_0². Correct.
2. *Where could a flip spoil the count?* (i) At points of Z not incident to w: no effect, they are pinned for both functions. (ii) At -y_i, whose value moves together with that of y_i: -y_i is in Z and not incident to w (good faces see no antipodal pair). (iii) At points with |f| > s: no flip, h = O(s^{1.05}) there. (iv) At points with
ρ_f < ρ_0: a flip is possible, but by Lemma 7 it only cuts off or adds a piece inside B(y,ρ_0). (v) At abnormal or borderline points: w stays at distance > 2 from them. This is why sπ₄(4R) has to be compared only with s^{1+4ϵ}, and why the exponent C is large.
3. *Multiplicity*: the target domain w' determines Y; for this the borderline points had to be excluded, otherwise new points could enter Y(f',w'). Checked with |f| and ρ separately.
4. *Lemma 2* on examples: figure eight: k = 1, 3 faces; two disjoint figure eights: 5 faces = k+c+1; all saddles between the same two domains: k+2 faces. n odd: v ≠ -v always; n even: v = -v possible; the proof of (b) covers both.
5. *Theorem B*: P(𝒢^c)^{1/2}·(E(k*)²)^{1/2} <= n^{0.005} while Ek* >= cA n^{0.01}; this is the only place where the assumption n^{0.01}π₄(R) >= A is used. Total variation error times number of faces: n^{0.1-0.3}.
6. *Not used*: crossing estimates, positive association, any upper bound for π₄ (or π₄(R) -> 0), numerics.
7. *Used as known*: Kac-Rice with marks for j <= 8 points with uniformly non-degenerate 1-jets, Bernstein's inequality for P_n, isotopy of zero sets along paths without new critical zeros, Jensen's formula, the two facts from [U] (non-degeneracy of pairs of 1-jets, arcs reach the boundary).
8. *Remark.* Both theorems are conditional on lower bounds of π₄; B' needs a polynomial lower bound at the scale n^{1-α}. The statements themselves give no lower bound for π₄.

Finished: Wed Dec 30 12:42:04 AM PST 2026
