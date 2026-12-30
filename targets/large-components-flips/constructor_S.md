Curated by Paata Ivanisvili

# N091, constructor S, version 2: growth of the number of large nodal components from the four-arm bound alone; what is missing for all alpha

Times: Pacific. Started 29 December 2026, 19:40; this version 30 December 2026, 00:06. Working notes: `old/notes_S_1_to_15.md` (not needed for the proofs below).

**Status.** Theorems B and C: complete proofs, checked by the author only. Corollary A is formal; it uses Theorem 4 of `other_reader_notes_N.md`. The question for ALL alpha in (0,1) is NOT settled: no claim there (Section 6).

## 1. Setting and claims

f = f_n is the random spherical harmonic of degree n on the sphere S of radius n (so the wavelength is of order 1), E f(x)^2 = 1, K(x,y) = P_n(cos(d(x,y)/n)), d = geodesic distance, K_x = K(x,.). N_R = number of nodal components (components of {f = 0}) of diameter >= R. At a point o let f° be f under the Palm law of a critical point with the value 0 at o (Gaussian law of f given f(o) = 0, grad f(o) = 0, with the weight |det Hess f(o)|, normalized). A_R = the event that no two of the four sectors at o are joined in {f°>0} ∩ B(o,R) or in {f°<0} ∩ B(o,R); π_4(R) = π_4^{(n)}(R) = P(f° ∈ A_R).

**Theorem B.** There are absolute constants c > 0, R_0, n_0 such that for n >= n_0 and R_0 <= R <= n^{0.4}

  E N_{R/4} >= c n^{0.01} π_4^{(n)}(R) − 3.

*No parity of n, no coupling with the plane wave, no upper bound for π_4, no circuit is used.*

**Theorem C (density version, Section 5).** There are absolute constants c, C > 0 and R_0 such that for all n and R_0 <= R <= cn, with θ = π_4^{(n)}(4R)/R,

  E N_R >= c n^2 θ^C − C.

(Not trivial only if n^2θ^C > C; so only for R <= n^{c'}.)

*Theorem B is the simplest form of the method (few contacts, all flipped at once); Theorem C contains it up to the exponents, and its proof flips only the corners of one domain at a time. A reader who wants only growth for α near 1 can stop after Section 4.*

**Corollary B'.** If π_4^{(n)}(R) >= c R^{−C_2} for 1 <= R <= n^{c_2} (Theorem 4 of `other_reader_notes_N.md`), then for every α with 0 < 1−α <= min(c_2/2, 1/3, 1/(200 C_2)) the mean number of nodal components of f_n (unit sphere) of diameter >= n^{−α} is at least c n^{0.005} for large n (take R = 4n^{1−α}). By Theorem C it is even at least c n^{2−C'(1−α)}. So the lower bound of Theorem 5 of `other_reader_notes_N.md` (for the number of components of diameter >= n^{−α}) follows from Theorem 4 alone; Theorem 1 of `notes_K.md` (upper bound for π_4) is needed only for the upper end of the window of diameters in Theorem 5.

**Corollary A (two-sided power bounds in the whole range).** There are absolute constants c, C > 0 with

  c n^2 R^{−C} <= E N_R <= C n^2 R^{−1−c},  1 <= R <= cn, n >= 1.

*Proof.* The upper bound is on the sheet (item (2)). Lower bound: for R <= C' the barrier method (sheet, item (6)); for C' <= R <= n^{β_0} Theorem C and Theorem 4 of `other_reader_notes_N.md` (β_0 a small absolute constant). For n^{β_0} <= R <= cn sheet, item (6), gives a component of diameter >= R with probability >= 1/2, so E N_R >= 1/2 >= (1/2) n^2 R^{−2/β_0}. ∎ *Honest comment:* for R >= n^{2/C} the lower bound is < 1, weaker than E N_R >= 1/2; it says nothing about growth for α far from 1.

## 2. Preliminaries and the good event

*Idea.* On the level s = n^{−1.99} the critical points with |f| < s are few (about n^{0.01}) and far apart, and their values can be changed independently of each other without any other change of the topology. So their signs are independent fair coins. If M of them have four long arms, Euler's formula gives about cM large nodal domains, whatever the global picture is (for instance one single tree-like nodal line).

*Facts.* Let d*(x,y) = min(d(x,y), d(x,−y)); f(−x) = (−1)^n f(x), so everything is symmetric under x -> −x.
(F1) |∂^a_x ∂^b_y K(x,y)| <= C(1+d*(x,y))^{−1/2} for |a|,|b| <= 4. At one point f, ∇f and the trace free part of ∇²f are independent; Var ∂_jf = 1/2+O(1/n); Δf = −(1+1/n)f.
(F2) For x ≠ ±y and r = min(1, d*(x,y)) the vector (f,∇f)(x), (f,∇f)(y) has a density <= C r^{−5}, and given values of size <= r^3 the second and third derivatives at x and y have bounded conditional moments. (For d* <= D compare with the plane wave and use divided differences: δ^{−1}(∂_jf(y)−∂_jf(x)) and δ^{−3}(f(y)−f(x)−(δ/2)∂_u(f(x)+f(y))) converge to independent functionals of a solution of Δu+u = 0; for d* >= D the two blocks are almost independent by (F1).)
(F3) ‖f‖_{C^3(S)} <= log n outside an event of probability n^{−10}; f has at most Cn^2 critical points, if their number is finite (Bezout), which holds almost surely.

*Parameters.* s = n^{−1.99}, a = s n^{−0.2}, b = n^{−0.9}, η = n^{−0.06}, ρ = n^{−0.07}. C_1 is a large absolute constant. 𝒫 = {critical points p of f with |f(p)| < s} = −𝒫. ±λ(x) = eigenvalues of the trace free part of ∇²f(x), λ >= 0. f^{(p)} = f − f(p)K_p.

*Good event 𝒢:*
(0) ‖f‖_{C^3} <= log n. (1) |𝒫| <= n^{0.2}. (2) λ(p) >= η for p ∈ 𝒫.
(3) For p ∈ 𝒫 there is no x with ρ <= d*(x,p) <= n^{0.5}, |f(x)| <= 4C_1s, |∇f(x)| <= b, and none with n^{0.5} <= d*(x,p) <= n^{0.8}, |f(x)| <= 4C_1s, |∇f(x)| <= C_1s.
(4) There is no x ∈ S with |∇f(x)| <= C_1a and one of the properties: |f(x)| <= C_1a; or | |f(x)|−s | <= C_1a; or |f(x)| <= 2s and λ(x) <= n^{−0.1}; except points x with d*(x,𝒫) <= n^{0.8}/2.
(5) For p ∈ 𝒫 there is no x with d(x,p) = R, |f^{(p)}(x)| <= C_1a, |∂_τ f^{(p)}(x)| <= C_1a (∂_τ along the circle).

**Lemma 1.** P(𝒢^c) <= n^{−0.18}, and the number V' of p ∈ 𝒫 with λ(p) >= η satisfies E V'^2 <= C n^{0.02}.
*Proof.* By the Kac–Rice formula E#{p ∈ 𝒫: λ(p) < η} <= C n^2 s·η^2·η^2 = C n^{−0.23} (|det ∇²f| <= λ²+s², P(λ < η) <= Cη²). If (0) holds and λ(p) >= η, then |∇f(x)| >= (η/2)|x−p| for |x−p| <= ρ, because ρ log n <= η/4; so two such points have d* >= ρ unless they are equal or antipodal. By (F2) E V'^2 <= 2E V' + C(n^2s)^2 + C n^2 s^2 ρ^{−3} + n^{−5} <= C n^{0.02}; so (1) fails with probability <= C n^{−0.23}+C n^{−0.38}. For (3)–(5) use a mesh. If |f(x)| <= 4C_1s, |∇f(x)| <= b, then at a mesh point x' at distance <= s/b: |f(x')| <= Cs, |∇f(x')| <= 2b; the mean number of such pairs (p,x') is <= C n^2 s·(n + ρ^{−3})·(b/s)^2·s b^2 = C n^2(n+ρ^{−3}) b^4 <= C n^{−0.6}. With mesh width s: the second part of (3) fails with probability <= C n^2 s·n^{1.6}·s^{−2}·s (s log n)^2 <= n^{−0.37}. With mesh width a: (4) fails with probability <= C n^2 a^{−2}(a log n)^2 (a + s n^{−0.2}) <= n^{−0.185}; (5) with probability <= C n^2 s·(R/a)·a·a log n <= n^{−1}. ∎

## 3. The values at the points of 𝒫 are independent coins

Fix a hemisphere S^+; almost surely no critical point lies on its boundary. Let 𝒫 ∩ S^+ = {p_1,…,p_k}, so 𝒫 = {±p_i}. By (3) the points p_i have mutual distances d* >= n^{0.8} on 𝒢.

**Lemma 2.** Let k <= n^{0.2} and d*(p_i,p_j) >= n^{0.8} (i ≠ j). There are h_i ∈ span{K_{p_j}, ∂K_{p_j}} with h_i(p_j) = δ_{ij}, ∇h_i(p_j) = 0. In C²: ‖h_i‖ <= C; Σ_i 1{d*(x,p_i) >= n^{0.8}/2} |h_i(x)| <= C n^{−0.2} (with derivatives of order <= 2); |h_i − K_{p_i}| <= C n^{−0.4}.
*Proof.* The Gram matrix of the 3k functionals f(p_j), ∇f(p_j) is M = diag(1, 1/2+O(1/n), 1/2+O(1/n)) + E, |E_{αβ}| <= C n^{−0.4} by (F1), so ‖E‖_{ℓ^∞→ℓ^∞} <= C n^{−0.2} and M^{−1} − diag^{−1} has entries O(n^{−0.4}). h_i is the row of M^{−1} belonging to f(p_i), applied to the functions K_{p_j}, ∂K_{p_j}. At most one ±p_j lies within n^{0.8}/2 of x; the other functions are O(n^{−0.4}) at x. ∎

For v ∈ [−s,s]^k put g_v = f + Σ_i (v_i − f(p_i))h_i. So g_v(p_i) = v_i, ∇g_v(p_i) = 0, and g_{f(p)} = f. If C_1 is large, then |g_v − f| <= C_1 s in C²(S), and |g_v − f| <= C_1 a in C² at the points x with d*(x,𝒫) >= n^{0.8}/2.

**Lemma 3.** Let f ∈ 𝒢. (i) For every v ∈ [−s,s]^k the only critical zeros of g_v are the points ±p_i with v_i = 0; they are nondegenerate saddles. (ii) For every ε ∈ {±1}^k the set 𝒫 of g_{εf(p)} (values ε_if(p_i)) is again {±p_i}. (iii) For every v and i with v_i = 0: f^{(p_i)} ∈ A_R(p_i) if and only if g_v ∈ A_R(p_i) (the sectors at p_i, inside B(p_i,R)).
*Proof.* (i) Let g_v(x) = 0, ∇g_v(x) = 0. If d*(x,p_i) < ρ, the estimate |∇g_v(x)| >= (η/3)|x−p_i| gives x = p_i, so v_i = 0. If ρ <= d*(x,p_i) <= n^{0.8}, then |f(x)|,|∇f(x)| <= C_1s <= b contradicts (3). Otherwise |f(x)|,|∇f(x)| <= C_1a contradicts (4). (ii) Let x ≠ ±p_i be a critical point of g = g_{εf(p)} with |g(x)| < s. As in (i), x is far from 𝒫, |∇f(x)| <= C_1a and |f(x)| < s + C_1a. By (4) |f(x)| <= s − C_1a and λ(x) > n^{−0.1}. By Newton's method f has a critical point x' with |x'−x| <= 3C_1a n^{0.1}, |f(x')| <= |f(x)|+a < s; so x' ∈ 𝒫, far from 𝒫: a contradiction. (iii) In B(p_i,R) the two functions differ by <= C_1a in C², because R <= n^{0.4}, and both vanish at p_i with their gradients. On the segment between them there is no other critical zero in B(p_i,R), by (3) and the argument of (i), and no tangency of the nodal set with ∂B(p_i,R), by (5). So the closed disc with its nodal set changes only by an isotopy. ∎

**Lemma 4 (fair coins).** For every measurable Φ >= 0 on H_n
  E[1_𝒢(f) 2^{−k} Σ_{ε∈{±1}^k} Φ(g_{εf(p)})] <= (1+o(1)) E Φ(f).
*Proof.* Let g^0 be the part of f that is independent of all f(p_j), ∇f(p_j). By the Kac–Rice formula with marks, for Ψ >= 0
E[Ψ(f); |𝒫∩S^+| = k] = (1/k!)∫_{(S^+)^k}dp ∫_{(−s,s)^k}dv q_p(v) E[Ψ(g^0+Σv_ih_i) Π_i|det ∇²(g^0+Σ_jv_jh_j)(p_i)|; 𝒫∩S^+ = {p_1,…,p_k}],
q_p(v) = density of the values v and the gradients 0. Take Ψ = 1_𝒢·Φ(g_{εf(p)}) with a fixed ε and compare with Ψ = Φ after the substitution v -> εv. By Lemma 3 (ii) the condition on 𝒫 is the same. The density changes by a factor exp(O(ks²)), and each determinant, of modulus >= η²/2, by O(s log n); together this is a factor 1+O(n^{0.2}·s·η^{−2}·log n) = 1+o(1). Sum over ε with the weight 2^{−k} and over k. ∎

**Lemma 5.** Let V be the number of p ∈ 𝒫 with f^{(p)} ∈ A_R(p). Then E[V;𝒢] >= c n^{0.01}π_4(R) − C n^{−0.08}.
*Proof.* Given f(x) = v, ∇f(x) = 0 we have f = f^{(x)}+vK_x, where f^{(x)} has the law of f given f(x) = 0, ∇f(x) = 0, and |det ∇²f(x)| >= |det ∇²f^{(x)}(x)| − v². So E V >= c n²s(π_4(R)−Cs²). Points with λ < η contribute <= C n^{−0.23}; the others at most (E V'^2)^{1/2}P(𝒢^c)^{1/2} <= C n^{0.01−0.09} on 𝒢^c. ∎

## 4. Euler's formula and the end of the proof

**Lemma 6.** Let g have a nondegenerate saddle with the value 0 at p, no other critical zero in the closed disc B(p,R), and let {g = 0} be transversal to ∂B(p,R). Then g ∈ A_R(p) if and only if each of the four nodal half-lines that start at p leaves B(p,R) before it returns to p.
*Proof.* If two sectors of the same sign are joined inside the disc, there is a Jordan curve in the disc through p, on which g ≠ 0 except at p; it encloses one of the half-lines, which cannot leave. Conversely, a half-line that does not leave returns to p along another one; call the closed curve c. Next to c the function g has one sign on each side. So the two half-lines are neighbours, and on the side of c that contains the three other sectors the two sectors next to c (they have the same sign) are joined along c inside the disc. ∎

**Lemma 7.** Let 0 < d <= n/4. If m nodal domains of a function g without critical zeros have diameter >= d, then at least m−1 nodal components of g have diameter >= d/2.
*Proof.* The domains are the vertices of a tree, the nodal components its edges. If a component γ has diameter δ < d/2, one of the two parts of S∖γ lies in a disc of radius δ, so it contains no domain of diameter >= d. So in the smallest subtree that contains the m domains every edge has diameter >= d/2; it has at least m−1 edges. ∎

**Proposition 8.** Let f ∈ 𝒢, let V be as in Lemma 5. Then 2^{−k} Σ_ε N_{R/4}(g_{εf(p)}) >= 2^{−9}V − 2.
*Proof.* Let L = {i: f^{(p_i)} ∈ A_R(p_i)}; so V = 2|L| (A_R is invariant under f -> −f). Fix ε_j for j ∉ L. Let g' = g_v with v_i = 0 (i ∈ L), v_j = ε_jf(p_j) (j ∉ L).
*(a) The graph.* By Lemma 3 (i) the critical zeros of g' are the V points ±p_i, i ∈ L ("vertices"). Let G be the union of the components of {g' = 0} that contain a vertex: a graph on the sphere, all vertices of degree 4, so 2V edges. If G has q components, Euler's formula gives 1+q−V+2V >= V+2 faces. A *corner* of a nodal domain D of g' is a sector at a vertex that belongs to D; there are 4V corners. Every face of G contains a nodal domain with a corner (next to an edge of its boundary, at an end of the edge). So at least V+2 nodal domains of g' have corners; at most 4V/9 of them have more than 8 corners; at least 5V/9+2 have between 1 and 8 corners.
*(b) Bad domains, n odd.* Let D have corners at p and at −p. A path in D ∪ {±p} from p to −p gives a non-contractible closed curve in the projective plane S/±. If D' ≠ ±D has corners at p' and −p', the two curves intersect (two non-contractible closed curves always do), and since ±D, ±D' are pairwise disjoint (for n odd D and −D have opposite signs), they intersect at a vertex: p' = ±p. So all such domains have a corner at one fixed vertex; there are at most 4. We omit them if n is odd.
*(c) Isolated domains.* Now let ε_i, i ∈ L, be independent fair signs, and g'' = g_{εf(p)}. At the vertex p_i g'' has the sign of ε_if(p_i), at −p_i the same sign (n even) or the opposite one (n odd). Call D (sign σ) isolated if g'' has the sign −σ at all its vertices. For a domain with at most 8 corners, not omitted, this fixes the values of at most 8 of the ε_i, without contradiction (for n even D has the sign σ at both ±p_i). So it is isolated with probability >= 2^{−8}, and the mean number of isolated domains is >= 2^{−8}(5V/9−2) >= 2^{−9}V − 1.
*(d) Isolated domains give different large nodal domains of g''.* Let G_u = g'+u(g''−g'), 0 <= u <= 1. All G_u are of the form g_v, so |G_u−g'| <= 2C_1s, and by Lemma 3 (i) G_u has no critical zero for 0 < u <= 1. Let D be isolated, with a corner at p. By (iii) and Lemma 6 the half-lines that bound the corner leave B(p,R), so D meets all circles |x−p| = r, r < R. D contains points y_1, |y_1−p| <= 1, and y_2, |y_2−p| >= R/2+1, with |g'| >= 3C_1s: y_1 lies on the bisector of the sector at distance ρ/2; for y_2 start from x ∈ D, |x−p| = 3R/4; if |g'(x)| < 3C_1s, then |∇g'(x)| >= b/2 by (3), and at distance n^{−0.95} from x in the direction in which |g'| grows we have |g'| >= n^{−1.86} > 3C_1s. On D, σg' > 0, so for small u > 0 the points y_1, y_2 are joined in {σG_u > 0}. Neither G_u(y_i) nor a critical value of G_u vanishes for 0 < u <= 1, so they are joined for u = 1. In the same way, for small u the component of {σG_u > 0} that contains y_1 stays in a small neighbourhood of D, because it is cut at all corners; so different isolated domains belong to different components, and this persists up to u = 1. So g'' has at least as many nodal domains of diameter >= R/2 as there are isolated domains.
By Lemma 7 with d = R/2 the mean of N_{R/4}(g'') over the signs is >= 2^{−9}V − 2. ∎

**End of the proof of Theorem B.** Lemma 4 with Φ = N_{R/4}, Proposition 8 and Lemma 5 give (1+o(1))E N_{R/4} >= E[2^{−9}V−2; 𝒢] >= c n^{0.01}π_4(R) − C n^{−0.08} − 2. ∎

## 5. Density version: Theorem C

**Theorem C.** There are absolute constants c, C > 0 and R_0 such that for all n and R_0 <= R <= cn, with θ = π_4^{(n)}(4R)/R,

  E N_R >= c n^2 θ^C − C.

So Theorem 4 of `other_reader_notes_N.md` (π_4 >= cR^{−C_2} for R <= n^{c_2}) implies E N_R >= c n^2 R^{−C'} for R_0 <= R <= n^{c'}: the lower bound of Theorem 5 there, without an upper bound for π_4.

*Idea.* We do not flip all contacts, but for one domain D of the contact graph with at most 8 corners only its corners, so that D is cut off. This map (f,D) -> (new field, new nodal domain) has boundedly many preimages and changes the measure by a bounded factor. So the mean number of large nodal domains is at least c times the mean number of such D, and by Euler's formula this is at least c times the number of contacts. The graph is made from f by *local* changes at the contacts; so the number of contacts may be as large as n^2R^{−C}.

**5.1. Parameters, clean points, contacts.** We may assume θ >= n^{−1/10} (otherwise the right side is negative for a suitable C). Note R <= 1/θ. Put
𝓁 = C_0 (log(1/θ))^{1/2}, η = θ^{10}, ρ = θ^{11}, R_1 = θ^{−6}, s = θ^{100}, s' = C_0 s R_1^{−1/2} = C_0 s θ^3, b = θ^{39}; K is a large absolute constant.
A *K-place* is a point x with |f(x)| <= Ks, |∇f(x)| <= Ks. A critical point p with |f(p)| <= 2s is *K-clean* if
(c0) ‖f‖_{C^3(B(p,2R_1))} <= 𝓁; (c1) λ(p) >= η; (c2) there is no K-place x with ρ <= d*(x,p) <= R_1; (c3) there is no x with d(x,p) = 4R, |f(x)|, |∂_τf(x)| <= Ks; (c4) there is no x with ρ <= d(x,p) <= 4R, |f(x)| <= Ks, |∇f(x)| <= b.
*Weakly clean* means the same with K/2, 2𝓁, η/2, b/2 in place of K, 𝓁, η, b; *very weakly clean* the same with K/4, 4𝓁, η/4, b/4. If two functions differ by <= Cs in C^3 on B(p,2R_1) and K is large, a clean point of one is a weakly clean point of the other (moved by <= Cs/η), and a weakly clean point is very weakly clean.
χ_p is a smooth bump function: 1 on B(p,ρ/2), 0 outside B(p,ρ), |∇^jχ_p| <= Cρ^{−j}. If p is (weakly) clean, f − f(p)χ_p has in B(p,ρ) the only critical point p, a saddle with the value 0, because |f(p)|/ρ << ηρ; its nodal set in B(p,ρ) consists of two curves that cross at p, so there are four sectors. We write p ∈ L(f) if no two of these sectors are joined in {±(f−f(p)χ_p) > 0} ∩ B(p,4R).
*Contacts:* 𝒱(f) = {p critical: |f(p)| < s, p clean, p ∈ L(f)} = −𝒱(f). *Weak contacts* 𝒱_w(f): the same with "weakly clean".

**Lemma 9.** (i) The mean number of critical points with |f(p)| <= 2s that are not clean is <= C n^2 s θ^{20}. (ii) E#𝒱(f) >= c n^2 s π_4(4R). (iii) The mean number of clean p ∈ L(f) with s−s' <= |f(p)| <= s+s' is <= C n^2 s'(π_4(4R)+θ^{20}).
*Proof.* (i) As in Lemma 1. The mean number of p for which (c0) fails is <= C n^2 s R_1^2 e^{−c𝓁²}; (c1): C n^2 s η^4; (c2), mesh width s: C n^2 s (R_1^2+ρ^{−3})·s𝓁²; (c3): C n^2 s·R s 𝓁; (c4), mesh width s/b: C n^2 s (R^2+ρ^{−3}) b^4/s. With the parameters all are <= C n^2 s θ^{20}. (ii), (iii) For a clean p the functions f−f(p)χ_p and f^{(p)} = f−f(p)K_p differ by <= Cs in C^1 on B(p,4R)∖B(p,ρ); on the segment between them there is no critical zero except p, by (c2), and no tangency at ∂B(p,4R), by (c3). So p ∈ L(f) if and only if f^{(p)} ∈ A_{4R}(p). Now use the Kac–Rice formula as in Lemma 5 and (i); θ^{20} << π_4(4R). ∎

**5.2. The graph and the cut.** Different contacts (not antipodal) have d* >= R_1, by (c2). Put f̃ = f − Σ_{p∈𝒱(f)} f(p)χ_p. Almost surely f has no critical zero, so the critical zeros of f̃ are the points of 𝒱(f); let V be their number. The nodal half-lines of f̃ at p ∈ 𝒱(f) leave B(p,4R) (Lemma 6). As in Proposition 8 (a), (b): *the set 𝒟(f) of nodal domains D of f̃ with 1 to 8 corners (for n odd: and without corners at two antipodal points) has at least 5V/9 − 2 elements.*
A domain D is *adjacent* to a point z if D ∩ B(z,ρ) ≠ ∅. For a contact z this means that D has a corner at z.
Let D ∈ 𝒟(f) have the sign σ, let P be the set of the contacts at which D has a corner, one point for each pair ±p, |P| <= 8, and S = {p ∈ P: σf(p) > 0} (there D is joined in f to the opposite sector). As in Lemma 2 (with R_1 instead of n^{0.8}, at most 8 points) there are h_p, p ∈ P, with h_p(p') = δ_{pp'}, ∇h_p(p') = 0, ‖h_p‖_{C^3} <= C and |h_p| <= C R_1^{−1/2} in C² at distance >= R_1/2 from ±p. Let S = {p_1,…,p_m}. For t = i−1+u, 1 <= i <= m, 0 <= u <= 1, put
f_t = f − 2Σ_{j<i} f(p_j)h_{p_j} − 2u f(p_i)h_{p_i}, f_D = f_m, f̂_t = f_t − Σ_{p∈±P} f_t(p)χ_p.
So all values σf_D(p), p ∈ P, are negative: *in f_D the domain is cut off at all its corners.* We have |f_t − f| <= Cs in C², and <= s' at distance >= R_1/2 from ±P.

**5.3. The domain along the path.** D is a nodal domain of f̂_0. The points of ±P are saddles with the value 0 of every f̂_t. Another critical zero q of f̂_t has d*(q,P) >= R_1 by (c2), so it is a critical zero of f_t and |f(q)|,|∇f(q)| <= s'. We call such a pair (t,q) an *event*. Almost surely the events are isolated (one pair ±q at a time) and nondegenerate. An event is *long* if f_t ∈ A_R(q), otherwise *short*. Let D_t be the nodal domain of f̂_t that contains the corners of D at P; it is defined up to the first long event at which D_t has a sector at q; let τ be the time of this event (τ = ∞ if there is none).
*Short events do no harm.* If two sectors at q of the sign −σ are joined in B(q,R), one of the two other sectors is enclosed there, and D_t gains or loses at time t a set I ⊂ B(q,R) (D_t itself is not contained in B(q,R): it has corners at distance >= R_1). If two sectors of the sign σ are joined in B(q,R), D_t stays connected. Between events D_t moves by an isotopy. As R_1 > 100R, the corners of D_t at P stay as they are.
*Other weak contacts.* Let z ∉ ±P be a weak contact of f_t for some t < τ. If (t',q') is an event, |f_t(q')|,|∇f_t(q')| <= 2s'; so by (c2) for z either q' lies in B(z,ρ), and then q' is the critical point z itself, moved a little, or d*(q',z) >= R_1. In the first case the event is long, because z ∈ L(f_t) and nothing else happens near z. In the second case a set I as above does not meet B(z,ρ). Hence for t' < τ, D_{t'} is adjacent to z either always or never. So if z is adjacent to D_t, then the corresponding critical point z_0 of f is adjacent to D. As z_0 is not in ±P, it is not a contact of f; so z_0 belongs to
 E(f) = {critical points with |f| <= 2s that are very weakly clean but not clean} ∪ {clean z ∈ L(f): s−s' <= |f(z)| <= s+s'}
(if z_0 is clean, then z_0 ∈ L(f) by (c2), (c3)). We call D *normal* if it is not adjacent to a point of E(f). At most four domains are adjacent to one point of E(f) (near a very weakly clean point the nodal set consists of two arcs, or of two arcs that cross); so at most 4#E(f) elements of 𝒟(f) are not normal. We have proved:

(N) *If D is normal and t < τ (or t = m, τ = ∞), then the weak contacts of f_t that are adjacent to D_t are, up to the sign, exactly the points of P.* (The points of P are weak contacts of f_t, since |f_t(p)| <= |f(p)|.)

**5.4. Long events are rare.** *Lemma 10. The mean number of normal D ∈ 𝒟(f) with τ < ∞ is at most C n^2 s'.*
*Proof.* Let D be normal, τ < ∞, τ = i−1+u, and let q be the point of the event, g = f_τ. So g(q) = 0, ∇g(q) = 0, g ∈ A_R(q). The pair (g,q) determines (P,S,i) up to 2^{13} choices: D_τ is one of the at most four nodal domains with a sector at q of the function g − Σ g(z)χ_z, summed over the weak contacts z of g (q is not one of them: otherwise it would be adjacent to D_t for t < τ close to τ and lie in ±P by (N)); by (N) P is the set of the weak contacts adjacent to D_τ, up to signs, and it has at most 8 points; then there are at most 2^8 sets S and 8 numbers i.
Now use the Kac–Rice formula for the points of P and for the pair (u,q), for fixed |P|, S, i. We pass from f to g: the values at p_j, j < i, change their signs, and v = f(p_i) is replaced by w = (1−2u)v. All points have mutual distances d* >= R_1/2, so the joint density of the values and gradients at P and q changes by a factor <= 2, and so do the determinants (they have modulus >= η²/8 at P). The speed at q is |∂_u f_t(q)| = 2|v h_{p_i}(q)| <= C|v| R_1^{−1/2}. For fixed w
 ∫_0^1 |v| (dv/dw) 1{|v| < s} du = ∫_0^1 |w| (1−2u)^{−2} 1{|1−2u| > |w|/s} du <= s.
So the mean number is <= C s R_1^{−1/2} ∫_S E[|det ∇²g(q)| 1{g ∈ A_R(q)}·2^{13} | g(q) = 0, ∇g(q) = 0] dq <= C n^2 s' π_4(R) <= C n^2 s'. ∎

**5.5. End of the proof of Theorem C.** Let D be normal and τ = ∞, g = f_D = f_m. All values σg(p), p ∈ P, are negative, so D_m, without the balls B(±P,ρ), is contained in one nodal domain D' of g, which is adjacent to the same weak contacts as D_m: by (N) exactly to those of P. So (g,D') determines P, and then there are at most 2^8 sets S.
*diam D' >= 2R.* Let p be a corner of D. The nodal half-lines of f̂_0 = f − f(p)χ_p + … that bound the corner leave B(p,4R). As in Proposition 8 (d), with (c4) in place of (3), D contains points y_1, y_2 with |y_1−p| <= ρ, |y_2−p| >= 3R−1, |y_2−p| <= 3R+1, |f̂_0(y_i)| >= 3 max_t|f̂_t−f̂_0|: at a point x ∈ D, |x−p| = 3R, with |f(x)| <= Ks we have |∇f(x)| >= b, and b^2/𝓁 >> s. So y_1, y_2 ∈ D_t for all t (they are farther than R from every event, and f̂_t(y_i) ≠ 0), hence y_1, y_2 ∈ D'.
*Counting.* The map (f,D) -> (g,D') changes the signs of at most 8 values at points with mutual distances >= R_1; by the Kac–Rice formula with marks, as in Lemma 4,
 E#{D ∈ 𝒟(f) normal, τ = ∞} <= 2·2^8·E#{nodal domains of f of diameter >= 2R}.
On the other hand, by 5.2, 5.3, Lemma 9 and Lemma 10 the left side is at least
 (5/9)E V − 2 − 4E#E(f) − C n^2 s' >= c n^2 s π_4(4R) − 2 − C n^2 (sθ^{20} + s') >= (c/2) n^2 s θ − 2,
because s' = C_0 s θ^3 and π_4(4R) >= θ. By Lemma 7 (d = 2R) E N_R >= c' n^2 θ^{101} − C. ∎


## 6. All alpha in (0,1): what is missing (no claim)

(1) *What the flip method needs.* Theorems B and C lose powers of R and of π_4. If on some level s there are, with probability close to 1, at least M contacts with mutual distances >= 4R, and the mean number of all contacts with arms >= R and |f| < s is at most c(Mn)^{1/2}, then flipping M of them changes the rest of the field by about s(M/n)^{1/2}, so at most cM other contacts, and Euler's formula should again give >= cM components (heuristic; the short contacts have to be handled). So growth for R = n^{1−α} needs only n^2π_4^{(n)}(R) → ∞ in a form with separated contacts.
(2) *What is known for even n.* π_4^{(n)}(R) >= c n^{−2} for all R <= cn (projective plane, Kac–Rice). This is one contact per sphere: exactly the borderline. Missing for small α: a factor n^{c} between the four-arm probabilities at the distances n^{1−α} and n, or: R^2π_4(R) >= R^{−ε} for every ε > 0. In critical percolation the exponent is 5/4 < 2, but every proof I know uses the RSW theorem (or the five-arm exponent 2, which rests on it).
(3) *The scenario to be excluded.* If the mean number of components of diameter >= n^{−α} stays bounded, then (sheet, items (4), (5)) circuits are rare on all scales between n^{−α} and 1, so both signs form tree-like sets ("trunks") on these scales. A trunk passes through at least n^{α} discs of radius n^{1−α} (wavelength 1). If n^2π_4(n^{1−α}) stays bounded too, a complete resampling of the field near a typical one of these discs cuts the trunk only with probability O(n^{−α}). So the trunks of both signs have to be very stable, as at a first order phase transition. I found no contradiction without RSW.
(4) *Attempts that failed, with the place of the gap.*
 – *Freezing.* If there are no contacts with arms >= l in a disc of radius L >> l during the path f cos t+f' sin t, the long lines can only drift by short toggles. For independent local noise a drift by >> l is impossible (resample only near the tip of a retracting finger: the finger is cut in the middle, a long contact); this would give π_4(l) >= c l^{−2}, as in percolation. For the plane wave the noise in a disc of radius m reaches the distance r with the size (m/r)^{1/2} along straight beams; for straight fingers the beams run along the finger, and the argument does not close.
 – *Twist.* Rotating the modes of order <= 2m about a point by 2π moves the field back to itself, but would twist all lines that leave the disc of radius m by one full turn; so there must be contacts with arms >= cm. The length of this path is about m^{3/2}r^{−1/2} at distance r, so one gets at best exponents about 3 (nearby contacts) or 6 (if they are as far as m^3); the outer ends of the lines are not controlled near |∇f| = 0. Not a proof.
 – *Three copies and Borsuk–Ulam, level shifts, the common zeros of f and f'* (`old/notes_S_1_to_15.md`): the same loss, the uncontrolled drift.
(5) *Consequence for the target.* I regard a proof for all α without new crossing estimates for the monochromatic wave as out of reach now. Proved are (up to the audits): α close to 1 (Theorem 5 of the other reader; also Theorems B and C), and power bounds from both sides in the whole range (Corollary A).
