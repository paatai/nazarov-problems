Curated by Paata Ivanisvili

# N104: from the dimension-free dilation inequality (1.1) to the sharp one (1.3), duality

Target dilation-averages, constructor. Started 30 December 2026, 05:22 Pacific; complete text 05:55 Pacific. **Version 2**, corrected by the integrator after both checks; the audited version 1 (md5 88ed4c2abc6c8136e8000c13b06beb65) is `constructor_A_v1_audited.md`; the list of corrections is Section 12. No theorem and no proof was changed. All statements marked "proved" have complete proofs below; quoted theorems are named in the table. The theorems are numbered as in the note of the coordinator (Theorem 3 comes before Theorem 2).

## 0. Claims

(1.1): |A| ≥ |A_δ|^δ|K|^{1−δ}, K a convex body; (1.2): μ(A) ≥ μ(A_δ)^δ, μ a log-concave probability measure on K; (1.3): |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}.

| | claim | status |
|---|---|---|
| Theorem 1 | K ⊂ R^n convex, C ⊂ K compact, w any finite measure on K: sup{w(K∖A) : C ⊂ A_δ} = min over measures m on the segments [x,y], x ∈ C, y ∈ K, of δ|m|+(w−λ_m)_+(K∖C); the minimum is attained. So every true bound w(K∖A) ≤ c for all these A is an average of the definition of A_δ over segments that start in C, plus the trivial bound C ⊂ A | proved |
| Theorem 3 | every bound w(K∖A) ≤ c for all A with C ⊂ A_δ, with a fixed measure w and a fixed number c, follows from such an average, however it is proved. This covers every application of (1.1) or (1.2) through one Borel map, with added points and with core points that depend on A, if the lower bound for the measure of the core does not depend on A. An application with several maps gives a bound q(K∖A) ≤ β with a set function q that is not additive; for each single A it follows from an average, which depends on A | proved (from Theorem 1) |
| Theorem 2 | conversely (1.1) for planar discs of large radius returns every average λ_m(K∖A) ≤ δ|m|; the maps depend on m only; for finite m with the rate O(kδ^{−2}R^{−1/2}) | proved |
| Theorem 4 | an average that gives (1.3) for (K,C) exists, with a direct proof in which no set A occurs; the same for all κ-concave measures, −∞ < κ ≤ 1/2, so also for (1.2) | proved; quoted: Fradelizi–Guédon (extreme points), Choquet, Borell |
| Theorem 5 | (1.3) for all convex bodies in all dimensions follows from (1.1) for discs in the plane | proved (Theorems 2 and 4) |
| Corollary 6, Proposition 7 | for bounds of this kind (1.1) for discs, (1.2) for all log-concave measures and the definition of the core have the same strength; one application of (1.2) is an average of core conditions, each of which is an average of the definition | proved |

**Answer to the question of N104, in one sentence.** One can go from (1.1) to (1.3), even with (1.1) for planar discs only, by applying (1.1) to sets that are built from A with maps that depend only on K, on a compact part C of A_δ and on δ; but in this derivation (1.1) gives only averages of the definition of A_δ over segments that start in C, and it can be replaced by the definition; every bound of this kind, however it is proved, follows from such an average and from C ⊂ A; the exponent 1/n comes from a fact about the pair (K,C).

## 1. Setting

0 < δ < 1 is fixed. K ⊂ R^n is a compact convex set with interior points, C ⊂ K is compact and not empty. |·| is Lebesgue measure (or the length of a vector or segment). For a Borel set A ⊂ K the core is A_δ = {x ∈ A : |Δ∖A| ≤ δ|Δ| for all segments Δ ⊂ K with x ∈ Δ}. Let S = C×K. For J = (x,y) ∈ S let μ_J be the law of x+t(y−x), t uniform in [0,1]; this is the uniform probability measure on the segment [x,y] (a point mass if x = y). Let
𝒜(C) = {A ⊂ K Borel : C ⊂ A_δ}.
A segment which contains x is the union of two segments with the end point x (remark in [NSV02]). Hence
(1) A ∈ 𝒜(C) if and only if C ⊂ A and μ_J(K∖A) ≤ δ for all J ∈ S.
(For x = y the last condition says x ∈ A.) *This is the definition of the core; it is all that is known about A.* Measures are finite, positive and Borel. For a measure m on S let |m| be its total mass and λ_m = ∫μ_J dm(J), i.e. λ_m(E) = ∫μ_J(E)dm(J). For a measure w on K let
Λ_w(m) = δ|m| + (w−λ_m)_+(K∖C),
where σ_+ is the positive part of a signed measure σ. The inequality λ_m(K∖A) ≤ δ|m|, A ∈ 𝒜(C), is an *average of the definition* over segments that start in C; the inequality σ_+(K∖A) ≤ σ_+(K∖C) is the *trivial bound* C ⊂ A ⊂ K.
(An open bounded convex K may be replaced by its closure and A by the union of A and ∂K: for x ∈ C ⊂ K, y ∈ ∂K the condition for [x,y] follows from those for [x,y'], y' ∈ [x,y).)

## 2. Every true linear bound is an average of the definition

**Theorem 1.** For every measure w on K
sup{w(K∖A) : A ∈ 𝒜(C)} = min{Λ_w(m) : m a measure on S}.
The minimum is attained by some m with |m| ≤ w(K)/δ. The supremum does not change if one admits only those A ∈ 𝒜(C) which are intersections of K with a finite union of open balls.
So for c ≥ 0 the following are equivalent: (i) w(K∖A) ≤ c for all A ∈ 𝒜(C); (ii) there is a measure m on S with δ|m|+(w−λ_m)_+(K∖C) ≤ c.

*Step 1: sup ≤ min.* Let A ∈ 𝒜(C), G = K∖A. Then G ⊂ K∖C, and by (1)
(2) w(G) ≤ λ_m(G)+(w−λ_m)_+(G) ≤ δ|m|+(w−λ_m)_+(K∖C).

*Step 2: duality for continuous functions.* Let 𝒞 be the convex set of all continuous g: K → [0,1] whose support is a compact subset of K∖C, and
v = sup{w(g) : g ∈ 𝒞, μ_J(g) ≤ δ for all J ∈ S}, w(g) = ∫g dw.
We claim v = min_mΛ_w(m). Let B = w(K)/δ and let 𝓜 be the set of all measures m on S with |m| ≤ B; S is a compact metric space, so 𝓜 is convex and weak* compact. For g ∈ 𝒞 the function J ↦ μ_J(g) = ∫_0^1g(x+t(y−x))dt is continuous on S. Therefore
L(g,m) = w(g)+δ|m|−∫μ_J(g)dm(J) = δ|m|+∫g d(w−λ_m)
is affine and weak* continuous in m ∈ 𝓜, and affine in g ∈ 𝒞. By the minimax theorem of Kneser and Fan
min_{m∈𝓜}sup_{g∈𝒞}L(g,m) = sup_{g∈𝒞}min_{m∈𝓜}L(g,m).
On the left side sup_{g∈𝒞}∫g d(w−λ_m) = (w−λ_m)_+(K∖C), because finite measures are regular and K∖C is relatively open. So the left side is min_𝓜Λ_w. On the right side min_{𝓜}L(g,m) = w(g)−B·max(0,max_Jμ_J(g)−δ). If τ = max_Jμ_J(g)−δ > 0, then g' = δg/(δ+τ) ∈ 𝒞 satisfies μ_J(g') ≤ δ for all J, and w(g') = w(g)−w(g)τ/(δ+τ) ≥ w(g)−w(K)τ/δ = w(g)−Bτ. So the right side is v. Finally Λ_w(m) ≥ δ|m| > w(K) ≥ w(K∖C) = Λ_w(0) if |m| > B; so the minimum over 𝓜 is the minimum over all m.

*Step 3: from functions to sets.* Let g ∈ 𝒞 with μ_J(g) ≤ δ for all J ∈ S, and 0 < ε < 1/4. We construct A ∈ 𝒜(C), the intersection of K with a finite union of open balls, such that w(K∖A) ≥ (1−2ε)w(g)−ε. With Step 2 this gives sup{w(K∖A)} ≥ v = minΛ_w, and Theorem 1 is proved.
We may assume g ≠ 0. Let 4d > 0 be the distance of the support of g from C. Choose finitely many points of C such that the balls of radius d around them cover C, and let U_0 be the union of the open balls of radius 2d around them. Then g = 0 on K∩U_0, and U_0 contains all points at a distance < d from C.
Extend g to a continuous function R^n → [0,1] with compact support, and let q = max((1−2ε)g, εδ/2), a continuous function with values in [εδ/2,1]. For 0 < r < d/8 let N be a Poisson process on the ball Q of all points at a distance ≤ 1 from a fixed ball that contains K (we take r ≤ 1), with the intensity |B_r|^{−1}ln(1/q(z))dz, |B_r| the volume of a ball of radius r. Let U be the union of the open balls B(p,r), p ∈ N, and A = K∩(U_0∪U). Then C ⊂ A, and for z ∈ K
(3) P(z ∉ U) = exp(−|B_r|^{−1}∫_{B(z,r)}ln(1/q)) = q(z)+o(1), uniformly in z ∈ K, as r → 0.

*All segments at once.* We show that with a probability that tends to 1 as r → 0
(4) μ_J(K∖A) ≤ δ for all J ∈ S.
If |x−y| < d, then [x,y] ⊂ U_0∩K ⊂ A. Let 𝒥 be the set of all J = (x,y) ∈ S with |x−y| ≥ d, and X_J = μ_J(K∖U) ≥ μ_J(K∖A).
(α) *Mean.* By (3) E X_J = μ_J(q)+o(1) ≤ (1−2ε)δ+εδ/2+o(1), uniformly in J.
(β) *One segment.* Cut [x,y] into consecutive pieces of length 2r, the last one possibly shorter, and let Y_i be the contribution of the i-th piece to X_J; 0 ≤ Y_i ≤ 2r/|x−y|. Y_i depends only on the points of N at a distance < r from the piece. So the Y_i with odd i are independent, and those with even i too. Their number is at most |x−y|/(4r)+1 for each parity, and by Hoeffding's inequality (|x−y| ≥ d ≥ 8r)
P(X_J−E X_J ≥ 2τ) ≤ 2exp(−τ²d/r) for τ > 0.
(γ) *Two segments.* Let J, J' ∈ 𝒥 with end points at distances ≤ s ≤ r, z_t = x+t(y−x), z'_t = x'+t(y'−x'); then |z_t−z'_t| ≤ s. If z_t ∈ B(p,r) and z'_t ∉ B(p,r), then (r−s)² ≤ |z_t−p|² < r². As |z_t−p|² is a quadratic polynomial in t with the leading coefficient |x−y|² ≥ d², the set of these t has measure ≤ 2(2rs)^{1/2}/d. The same holds with J and J' exchanged. So |X_J−X_{J'}| ≤ 4#(N)(2rs)^{1/2}/d. With a probability that tends to 1, #(N) ≤ C_1r^{−n}, where C_1 (like C_2, C_3 below) does not depend on r and s. With s = r^{2n+1} we get |X_J−X_{J'}| ≤ C_2r.
(δ) *All segments.* There is a finite set 𝒥_0 ⊂ 𝒥 with at most C_3s^{−2n} elements such that every J ∈ 𝒥 has a neighbour J' ∈ 𝒥_0 as in (γ). By (β) with τ = εδ/4 the probability that X_{J'} ≥ E X_{J'}+εδ/2 for some J' ∈ 𝒥_0 is at most 2C_3r^{−2n(2n+1)}exp(−ε²δ²d/(16r)) → 0. Otherwise X_J ≤ (1−2ε)δ+εδ/2+εδ/2+o(1) = (1−ε)δ+o(1) ≤ δ for all J ∈ 𝒥 and small r. This is (4).

*The measure w.* By (3) and since g = 0 on U_0∩K, E w(K∖A) ≥ ∫_{supp g}P(z ∉ U)dw ≥ (1−2ε)w(g)−o(1). As 0 ≤ w(K∖A) ≤ w(K), the event (4) has a point with w(K∖A) ≥ (1−2ε)w(g)−o(1) ≥ (1−2ε)w(g)−ε for small r. For such a point A ∈ 𝒜(C) by (1), and A is the intersection of K with a finite union of open balls. ∎

**Remarks.** 1. *Two points in which the statement differs from the first version of the idea.* (a) The positive part is taken on K∖C and not on K. For K = [0,1], C = [0,s], w = dx the best value is δ(1−s) (m = (1−s)·[the segment from s to 1]); with (w−λ_m)_+(K) one would only get δ, because the function g = δ on K satisfies all conditions μ_J(g) ≤ δ. That A contains C is used as a separate fact. (b) For n ≥ 2 the measure m cannot be replaced by measures with finite support: then λ_m is carried by finitely many segments and (w−λ_m)_+(K∖C) = w(K∖C) for w = volume.
2. w may be singular. This is used in Section 3 for images of segments.
3. The minimizing m need not be unique. An example with an explicit m is in Section 5.
4. The supremum need not be attained. For K = [0,1], C = {0,1}, w = dx it is δ (take g = δ away from C, and for m the segment [0,1]); but |K∖A| = δ would force |(K∖A)∩[0,h]| = δh for all h, and no Borel set has this property.

## 3. Applications of (1.1) and (1.2) give only such averages

*Applications.* Let K' ⊂ R^N be convex (any N ≥ 1), μ' a log-concave probability measure on K' (for (1.1): normalized volume), δ' ∈ (0,1), T: D → K a Borel map on a Borel set D ⊂ K' (no other condition on T), and M' ⊂ K'∖D a Borel set. For A ⊂ K let
(5) A' = K'∖(M'∪T^{−1}(K∖A)).
So A' consists of T^{−1}(A) and of all points outside of D∪M' (added points). Let ν = T_*(μ'|_D), a measure on K. The left side of (1.2) for A', μ'(K'∖A') ≤ 1−μ'(A'_{δ'})^{δ'}, is μ'(M')+ν(K∖A).

**Theorem 3.** (a) Let ν be a measure on K and β a number such that
(6) ν(K∖A) ≤ β for all A ∈ 𝒜(C)
(or only for those A ∈ 𝒜(C) that are intersections of K with finite unions of open balls). Then there is a measure m on S with δ|m|+(ν−λ_m)_+(K∖C) ≤ β. So (6) is the sum of an average of the definition over segments that start in C and of the trivial bound, see (2).
(b) (a) covers every application of (1.2) in which a lower bound for the core is known for all A: if μ'(A'_{δ'}) ≥ γ for all A ∈ 𝒜(C), then (6) holds with β = 1−γ^{δ'}−μ'(M'). In particular this is so if one Borel set C' ⊂ K' lies in A'_{δ'} for all A ∈ 𝒜(C), γ = μ'(C'). The core points may depend on A, as long as the number γ does not.
(c) *Several copies of A.* Let T_i: D_i → K be finitely or countably many Borel maps, D_i ⊂ K', M' ⊂ K' Borel, q(G) = μ'(∪_iT_i^{−1}(G)∖M') for G ⊂ K, and A' = K'∖(M'∪∪_iT_i^{−1}(K∖A)). If μ'(A'_{δ'}) ≥ γ for all A ∈ 𝒜(C), then (1.2) says q(K∖A) ≤ β = 1−γ^{δ'}−μ'(M') for all A ∈ 𝒜(C). For every single A_1 ∈ 𝒜(C) this inequality is an average as in (a): there is a measure ν_1 on K, which depends on A_1, with ν_1(K∖A_1) = q(K∖A_1) and ν_1(K∖A) ≤ β for all A ∈ 𝒜(C).
(d) *Arbitrary combinations.* If by any argument, with any number of applications of (1.1), (1.2), limits, choices that depend on A, one arrives at a bound w(K∖A) ≤ c for all A ∈ 𝒜(C), then this bound is an average as in (a).

*Proof.* (a) and (d) are Theorem 1. (b) By (1.2) μ'(M')+ν(K∖A) ≤ 1−γ^{δ'}. (c) The first statement is (1.2). Given A_1 let G_1 = K∖A_1, and for z ∈ ∪_iT_i^{−1}(G_1)∖M' let i(z) be the smallest i with z ∈ D_i, T_i(z) ∈ G_1. The map Σ(z) = T_{i(z)}(z) is Borel. Let ν_1 be the image of μ', restricted to ∪_iT_i^{−1}(G_1)∖M', under Σ. Then ν_1 is carried by G_1 and has the mass q(G_1), so ν_1(K∖A_1) = q(K∖A_1). For A ∈ 𝒜(C) and Σ(z) ∈ K∖A we have z ∈ ∪_iT_i^{−1}(K∖A)∖M'; so ν_1(K∖A) ≤ q(K∖A) ≤ β. ∎

**What Theorem 3 says and what it does not say.** It is a statement about results: a bound for all A with C ⊂ A_δ that has been obtained from (1.1) or (1.2), in whatever way, can also be obtained by averaging the definition of A_δ over segments that start in C and adding the trivial bound. So at the level of such bounds (1.1) and (1.2) contribute nothing that the definition does not give by averages. It does not say that a proof which uses (1.1) must look like this, and it does not exclude proofs through (1.1); the next section shows that (1.1) does return every average, and Section 6 that (1.3) follows.

## 4. Planar discs return every average

For ρ > 0 let D_ρ = {z ∈ R² : |z| ≤ ρ}.

**Theorem 2.** (a) Let J_i = (x_i,y_i) ∈ S, p_i > 0, 1 ≤ i ≤ k, Σp_i = 1. Divide the unit circle into half-open arcs L_1,…,L_k of the lengths 2πp_i. For R > 0 define T_R: D_{R+1}∖D_R → K by T_R(z) = x_i+(|z|−R)(y_i−x_i) for z/|z| ∈ L_i, and for A ∈ 𝒜(C) let
A'_R = D_R∪T_R^{−1}(A) = D_{R+1}∖T_R^{−1}(K∖A).
Then (1.1), applied to the planar convex body D_{R+1} and the set A'_R with the same δ, gives
(7) Σ_ip_iμ_{J_i}(K∖A) ≤ δ·(1+ε_R), ε_R = O(kδ^{−2}R^{−1/2}) → 0 (R → ∞), for R ≥ c_0k²δ^{−4} with an absolute constant c_0,
where ε_R depends only on k, δ, R. In the limit this is the average of the definition over the segments J_i with the weights p_i.
(b) Let m ≠ 0 be a measure on S. There are discs D_{R_k+1} and maps T_k as in (a), which depend only on m and δ, such that for every A ∈ 𝒜(C) the inequality λ_m(K∖A) ≤ δ|m| is obtained in the limit k → ∞ from (1.1) for these discs and maps. (If λ_m(K∖A) is approximated from inside, (1.1) is applied to T_k^{−1}(Ã)∪D_{R_k}, where K∖Ã is a closed neighbourhood of a compact part of K∖A, with a parameter that tends to δ.)

*Proof of (a).* *Core points.* Let z ∈ D_R, e ∈ D_{R+1}, |e| > R. Let e_0 be the last point of [z,e] in D_R, s = |z−e_0|, t = |e−e_0| > 0, e(τ) = e_0+τu (0 ≤ τ ≤ t) with the unit vector u = (e−e_0)/t, and ρ(τ) = |e(τ)|−R. The function ρ is convex, ρ(0) = 0, 0 < ρ ≤ 1 on (0,t]; so it is strictly increasing. Let sinθ = ⟨u,e_0⟩/R; it is ≥ 0. From |e_0+tu| ≤ R+1 and |e_0−su| = |z| we get
(8) t²+2Rt sinθ ≤ 2R+1, 2Rs sinθ = s²+R²−|z|² ≥ R(R−|z|).
(i) *If |z| ≤ R−3/δ, then t ≤ δs.* By (8) s sinθ ≥ (R−|z|)/2 ≥ 3/(2δ), so sinθ > 0, and t sinθ ≤ 1+1/(2R) ≤ 3/2 (R ≥ 1). Divide. Hence |[z,e]∖A'_R| ≤ t ≤ δ|z−e|.
(ii) *If the directions of all e(τ), 0 < τ ≤ t, lie in the same arc L_i, then |[z,e]∖A'_R| ≤ δt ≤ δ|z−e|.* Let E = {r ∈ (0,1] : x_i+r(y_i−x_i) ∈ K∖A}. By (1), applied to the segments from x_i to x_i+h(y_i−x_i) ∈ K, we have |E∩(0,h]| ≤ δh for 0 < h ≤ 1. (If x_i = y_i, then E = ∅.) The inverse function τ(ρ) of ρ(τ) is concave and increasing on [0,ρ(t)], so its derivative τ' is nonincreasing, the sets {τ' > h} are intervals with the left end point 0, and
|[z,e]∖A'_R| = ∫_Eτ'(r)dr = ∫_0^∞|E∩{τ' > h}|dh ≤ δ∫_0^∞|{τ' > h}|dh = δt.

*The exceptional points.* Let z ∈ D_R and suppose that |[z,e]∖A'_R| > δ|z−e| for some e ∈ D_{R+1}. By (i) |z| > R−3/δ, by (ii) the directions of e(τ), 0 < τ ≤ t, which form an interval of the circle, do not lie in one arc; so {e(τ) : 0 < τ ≤ t} meets the ray through one of the k end points α_j of the arcs, in a point P with R ≤ |P| ≤ R+1. Moreover t > δ|z−e| = δ(s+t), and t² ≤ 2R+1 by (8). So |z−P| ≤ s+t < ℓ := δ^{−1}(2R+1)^{1/2}. If R is so large that ℓ ≤ R/2 and R > 3/δ, the angle ψ between z and α_j satisfies ψ < π/2 and |z|sinψ ≤ |z−P| < ℓ, so ψ ≤ πℓ/(2|z|). In polar coordinates the area of all such points z is at most
b_R = k∫_{R−3/δ}^R2·(πℓ/(2ϱ))ϱ dϱ = 3πkδ^{−2}(2R+1)^{1/2}.
All other points of D_R are in the core (A'_R)_δ: a segment that contains z is the union of two segments with the end point z. So one set of core points serves for all A ∈ 𝒜(C) at the same time: C'_R = {z ∈ D_R : |z| ≤ R−3/δ, or the angle between z and every α_j is larger than πℓ/(2|z|)}.

*Conclusion.* By (1.1) |D_{R+1}∖A'_R| ≤ |D_{R+1}|(1−(1−X)^δ) with X = 1−(πR²−b_R)/(π(R+1)²) = (2R+1+b_R/π)/(R+1)². For large R we have X < 1, and 1−(1−X)^δ ≤ δX/(1−X). On the other side, with E_i = {r ∈ (0,1] : x_i+r(y_i−x_i) ∈ K∖A},
|D_{R+1}∖A'_R| = Σ_i2πp_i∫_{E_i}(R+r)dr ≥ 2πRΣ_ip_iμ_{J_i}(K∖A).
(If x_i = y_i, then μ_{J_i}(K∖A) = 0.) Together
Σ_ip_iμ_{J_i}(K∖A) ≤ ((R+1)²/(2R))·δX/(1−X) = δ·(2R+1+b_R/π)/(2R(1−X)),
and this is δ(1+O(kδ^{−2}R^{−1/2})). ∎

*Proof of (b).* We may assume |m| = 1. Choose probability measures m_k = Σ_ip_{k,i}δ_{J_{k,i}} with at most k atoms and m_k → m weakly, and R_k with kR_k^{−1/2} → 0; let T_k be the map of (a) for m_k and R_k. Let A ∈ 𝒜(C) and 0 < ε < 1−δ. By regularity there is a compact set F ⊂ K∖A with λ_m(F) ≥ λ_m(K∖A)−ε. Let F_r be the set of all points of K at a distance ≤ r from F. *For small r we have F_r∩C = ∅ and μ_J(F_r) ≤ δ+ε for all J ∈ S.* Otherwise there are r_j → 0 and J_j = (x_j,y_j) → J = (x,y) ∈ S with μ_{J_j}(F_{r_j}) > δ+ε. If x_j+t(y_j−x_j) ∈ F_{r_j} for infinitely many j, then x+t(y−x) ∈ F. By Fatou's lemma μ_J(F) ≥ limsup μ_{J_j}(F_{r_j}) ≥ δ+ε, which contradicts μ_J(F) ≤ μ_J(K∖A) ≤ δ. So à = K∖F_r satisfies (1) with δ+ε in place of δ, and (a) with this parameter gives λ_{m_k}(F_r) ≤ (δ+ε)(1+o(1)) as k → ∞. As J ↦ μ_J(φ) is continuous for continuous φ, λ_{m_k} → λ_m weakly, and the relative interior of F_r contains F. So λ_m(K∖A)−ε ≤ λ_m(F) ≤ liminf λ_{m_k}(F_r) ≤ δ+ε. Let ε → 0. ∎

**Remarks.** 5. In (a) the boundary of the disc has to be curved: it makes t ≤ (2R+1)^{1/2}, so that a segment stays in one arc unless it leaves D_R near an end point of an arc. On an interval (the disc of dimension one) there is room for two segments J_i only, one at each end.
6. For n ≥ 2 and w = volume no single finite family of segments gives (1.3) for all A ∈ 𝒜(C) (Remark 1(b)); this is why (b) needs a limit k → ∞. The maps T_k do not depend on A.
7. In dimension n the insertion of a ball at the apex of a cone (Remark 6.1 of the paper on segments) is the case in which the J_i are radial segments.

## 5. A certificate for (1.3) that does not use (1.3)

Let Ψ(w) = min_mΛ_w(m) for measures w on K. By Step 2 of the proof of Theorem 1
(9) Ψ(w) = sup{w(g) : g ∈ 𝒞, μ_J(g) ≤ δ for all J ∈ S}.
For κ ≤ 1 and 0 < r ≤ 1 let Φ_κ(r) = (δr^κ+1−δ)^{1/κ}, Φ_0(r) = r^δ. A probability measure w on R^n is κ-concave if w(τE+(1−τ)F) ≥ (τw(E)^κ+(1−τ)w(F)^κ)^{1/κ} for Borel sets E, F of positive measure and τ ∈ (0,1). The normalized volume on K ⊂ R^n is 1/n-concave (Brunn–Minkowski); log-concave measures are the case κ = 0.

**Theorem 4.** Let −∞ < κ ≤ 1/2, or n = 1 and κ = 1. Let w be a κ-concave probability measure on K with w(C) > 0. Then there is a measure m on S with
(10) δ|m|+(w−λ_m)_+(K∖C) ≤ 1−Φ_κ(w(C)).
The proof does not use (1.1), (1.2), (1.3) or (1.5). No set A occurs in it. ((1.5) is the inequality μ(A) ≥ Φ_κ(μ(A_δ)) for κ-concave μ, [BN07, Theorem 1.1].)

*Step 1: one needle.* Let ν be a probability measure on a segment [a,b] ⊂ K, a ≠ b, with a density ψ with respect to length that is monotone on [a,b], and suppose that ν is κ-concave and Z = ν(C) > 0. We write down a certificate for ν. Let [a,b] be parametrized by u ∈ [0,l], u = |· −a|, and let ψ be nonincreasing in u; otherwise exchange a and b. Let N(u) = ν((u,l]), F = C∩[a,b] (a compact subset of [0,l]), and b_0 = min F.
(α) Let (a',b') be a component of [0,l]∖F, or (a',l] the last one, with a' ∈ F. As ψ is nonincreasing, on this interval ψ = ∫1_{(a',h)}dη(h) with a measure η. So the restriction of ν to it is ∫(h−a')μ_{[a',h]}dη(h), a mixture of uniform measures on segments that start at a' ∈ C. Let the part of m on these segments be (h−a')dη(h). Its mass is the mass of ν on the interval.
(β) If b_0 > 0, let m have in addition the mass b_0ψ(δb_0) at the segment from b_0 ∈ C to 0 (the point a). Its contribution to λ_m has the constant density ψ(δb_0) on [0,b_0], and
δb_0ψ(δb_0)+∫_0^{b_0}(ψ(u)−ψ(δb_0))_+du = δb_0ψ(δb_0)+ν([0,δb_0])−δb_0ψ(δb_0) = 1−N(δb_0).
Outside of C all of ν is treated. The parts in (α) have together the mass N(b_0)−Z. With Y = N(b_0) ≥ Z we get
Λ_ν(m) ≤ 1−N(δb_0)+δ(Y−Z).
As ν is κ-concave, N(δb_0) = N(δb_0+(1−δ)·0) ≥ Φ_κ(N(b_0)) = Φ_κ(Y) (N(0) = 1). The function r ↦ Φ_κ(r)−δr is nondecreasing on (0,1]: its derivative is δ[(δ+(1−δ)r^{−κ})^{(1−κ)/κ}−1] ≥ 0, for κ = 0 it is δ(r^{δ−1}−1) ≥ 0. So Φ_κ(Y)−δY ≥ Φ_κ(Z)−δZ, and
(11) Ψ(ν) ≤ Λ_ν(m) ≤ 1−Φ_κ(Z).
(If b_0 = 0, then Y = 1, and Λ_ν(m) ≤ δ(1−Z) ≤ 1−Φ_κ(Z) by the same monotonicity.)

*Step 2: decomposition of w into needles with the same share of C.* If w(C) = 1, take m = 0. Let w(C) < 1. If n = 1 and κ = 1, then w is not a point mass; so it is the uniform measure on a segment, and Step 1 applies to ν = w. Let κ ≤ 1/2, z = w(C) ∈ (0,1), f = 1_C−z, and let 𝒫 be the set of all κ-concave probability measures ν on K with ∫f dν ≥ 0, i.e. ν(C) ≥ z. The set of κ-concave probability measures on the compact set K is weak* compact ([Bor74, Theorem 2.2], as in [FG04]; a proof is at the end of this section), and ν ↦ ν(C) is upper semicontinuous because C is closed. So 𝒫 is weak* compact. Let 𝒬 be its closed convex hull, a compact convex set in the (metrizable) weak* topology. As w ∈ 𝒫 ⊂ 𝒬, by Choquet's theorem w = ∫ν dP(ν) with a probability measure P that is carried by the extreme points of 𝒬. By Milman's theorem these belong to 𝒫, and they are extreme points of conv 𝒫. By the theorem of Fradelizi and Guédon [FG04, Theorem 1] every extreme point ν of conv 𝒫 is either a point mass at a point p with f(p) ≥ 0, i.e. p ∈ C, or a measure on a segment [a,b], a ≠ b, whose density ψ has the property that ψ^{κ/(1−κ)} is affine (log ψ if κ = 0) and which satisfies ∫f dν = 0, i.e. ν(C) = z. In the first case Ψ(ν) = 0. In the second case ψ is monotone, and Step 1 gives Ψ(ν) ≤ 1−Φ_κ(z). For every g that is admitted in (9)
w(g) = ∫ν(g)dP(ν) ≤ ∫Ψ(ν)dP(ν) ≤ 1−Φ_κ(z).
So Ψ(w) ≤ 1−Φ_κ(z), and the minimum in the definition of Ψ is attained by Theorem 1. ∎

(One can also see m directly: m is the mixture of the explicit measures of Step 1 with the weight P. The argument with (9) only avoids the choice of a measurable family.)

**Example (homothetic pair).** Let Γ be a convex cone with the vertex 0, K = {x ∈ Γ : |x| ≤ 1}, C = {x ∈ Γ : |x| ≤ σ}, 0 < σ < 1, w = volume (not normalized), u = 1−δ+δσ. Every ray from 0 is a needle, with density r^{n−1}; C lies at the end of small density. The certificate is m = ∫(1−σ)u^{n−1}δ_{(σω,ω)}dω over the unit vectors ω ∈ Γ: λ_m has the density u^{n−1} with respect to dr dω on σ ≤ r ≤ 1, and
δ|m|+(w−λ_m)_+(K∖C) = ∫(δ(1−σ)u^{n−1}+∫_u^1(r^{n−1}−u^{n−1})dr)dω = ∫∫_u^1r^{n−1}dr dω = |{x ∈ K : |x| ≥ u}|.
This is (1.3) for this pair, with equality for A = {x ∈ K : |x| < u}.

*Compactness (used in Step 2).* Let ν_j → ν weak*, ν_j κ-concave on K, κ > −∞, E, F compact with ν(E), ν(F) > 0, τ ∈ (0,1), H = τE+(1−τ)F. Let E_ε, F_ε be the open ε-neighbourhoods and H_ε the closed one. Then τE_ε+(1−τ)F_ε ⊂ H_ε and
ν(H_ε) ≥ limsup ν_j(H_ε) ≥ liminf (τν_j(E_ε)^κ+(1−τ)ν_j(F_ε)^κ)^{1/κ} ≥ (τν(E)^κ+(1−τ)ν(F)^κ)^{1/κ},
because liminf ν_j(E_ε) ≥ ν(E) and the mean is increasing and continuous. Let ε → 0; for Borel sets use inner regularity. So the set is weak* closed, and hence compact.

## 6. (1.3) from (1.1) for planar discs

**Theorem 5.** Suppose that (1.1) holds for discs in the plane, for all Borel subsets and all parameters in (0,1). Then (1.3) holds for all n ≥ 1, all convex bodies K ⊂ R^n, all δ ∈ (0,1) and all Borel sets A ⊂ K with |A_δ| > 0.

*Proof.* The set A∖A_δ is the projection of the Borel set {(x,y) ∈ A×K : |[x,y]∖A| > δ|x−y|}; so A_δ is universally measurable. Let C ⊂ A_δ be compact with |C| > 0, and let w be the normalized volume on K. *Step 1.* Theorem 4 with κ = 1/n gives a measure m on C×K. It depends on K, C, δ only. *Step 2.* Theorem 2(b) gives discs and maps T_k that depend only on m and δ, and (1.1) for these discs gives λ_m(K∖A) ≤ δ|m|. *Step 3.* C ⊂ A. By (2) and (10)
|K∖A|/|K| = w(K∖A) ≤ λ_m(K∖A)+(w−λ_m)_+(K∖C) ≤ δ|m|+(w−λ_m)_+(K∖C) ≤ 1−Φ_{1/n}(|C|/|K|).
This is |A|^{1/n} ≥ δ|C|^{1/n}+(1−δ)|K|^{1/n}. Let |C| → |A_δ|. ∎

**Which part is (1.1), which part is geometry.** (1.1) is used in Step 2 only. There it can be replaced by the definition of the core: λ_m(K∖A) ≤ δ|m| follows at once from (1). The exponent 1/n comes from Step 1, i.e. from the 1/n-concavity of volume (Brunn–Minkowski) and the decomposition into needles; this is the known way to (1.3) by localization [LS93, KLS95, BN07, Fra09], written as a statement about the pair (K,C) without A. By Theorem 1 this is not special to our proof: every bound w(K∖A) ≤ c for all A with C ⊂ A_δ, however it is proved, follows from an average of the definition and the trivial bound.

**Corollary 6.** Let ν be a measure on K and β a number. The following are equivalent.
(i) ν(K∖A) ≤ β for all A ∈ 𝒜(C).
(ii) There is a measure m on S with δ|m|+(ν−λ_m)_+(K∖C) ≤ β.
(iii) There are a measure m on S and a number β_0 with β_0+(ν−λ_m)_+(K∖C) ≤ β such that λ_m(K∖A) ≤ β_0 is obtained for all A ∈ 𝒜(C) from (1.1) for planar discs in the way of Theorem 2(b).
*Proof.* (i) ⟹ (ii): Theorem 1. (ii) ⟹ (iii): Theorem 2(b), β_0 = δ|m| (for m = 0 take β_0 = 0; then nothing is to be proved). (iii) ⟹ (i): (2). ∎
So for bounds of this kind the inequality (1.1) for planar discs, the inequality (1.2) for all log-concave measures in all dimensions, and the definition of the core on segments have the same strength.

**Proposition 7** (one application of (1.2), seen from inside). Let K' ⊂ R^N be a convex body, μ' a log-concave probability measure on K', 0 < δ' < 1, T: D → K a Borel map on a Borel set D ⊂ K', A' = K'∖T^{−1}(K∖A), and let C' ⊂ K' be compact, μ'(C') > 0, C' ⊂ A'_{δ'} for all A ∈ 𝒜(C).
(a) There is a measure m' on C'×K' with δ'|m'|+(μ'−λ_{m'})_+(K'∖C') ≤ 1−μ'(C')^{δ'}. So the inequality (1.2) for A' and the core points C' is the average over m' of the core conditions μ_{J'}(K'∖A') ≤ δ', plus the trivial bound C' ⊂ A'.
(b) For every J' = (x',y') ∈ C'×K' there is a measure m_{J'} on S with |m_{J'}| ≤ δ'/δ and δ|m_{J'}|+(T_*(μ_{J'}|_D)−λ_{m_{J'}})_+(K∖C) ≤ δ'. So the core condition for a certified core point x' is, for each y', itself an average of the definition of 𝒜(C) over segments that start in C, plus the trivial bound C ⊂ A.
*Proof.* (a) is Theorem 4 for (K',C',μ',δ') and κ = 0. (b) For A ∈ 𝒜(C) we have T_*(μ_{J'}|_D)(K∖A) = μ_{J'}(K'∖A') ≤ δ', because x' ∈ A'_{δ'}. Theorem 1 with w = T_*(μ_{J'}|_D), which may be singular, gives m_{J'}. ∎
In the proof of Theorem 2, case (ii), one sees such a measure m_{J'}: the image of a segment from a core point is there a mixture of uniform measures on [x_i,x_i+h(y_i−x_i)].

## 7. Remarks

1. *What Theorem 3 excludes and what it leaves.* It concerns every bound ν(K∖A) ≤ β, with a fixed number β, for all A with C ⊂ A_δ. The inequality (1.3) consists of such bounds: one for each compact C ⊂ A_δ. So it covers the result of every derivation of (1.3) for a given pair (K,C), also of those with maps that are not affine, with core points that depend on A, with several copies of A, with choices made after A and with limits. It is a statement about the bounds and not about the ways to prove them; it says nothing about the length or the naturalness of a proof.
2. *Relation to Theorems A and B of the sheet.* They say which single applications of (1.2) through affine maps can be sharp for the pair of the example in Section 5. Theorem 3 does not need affine maps, but it is a statement of another kind: it does not say that an application is not sharp, it says that it is an average. In the example the certificate is carried by radial segments. Theorem A(a) (one interval for each direction) and the insertion of a ball (Remark 6.1 of the paper on segments) are two ways to obtain this average from (1.1).
3. *Why there is no analogue of the Brunn–Minkowski step.* For fixed C the information "C ⊂ A_δ" is a family of linear conditions on 1_{K∖A}, and by Theorem 1 the linear bounds that follow from it are exactly the averages of these conditions, completed by 0 ≤ 1_{K∖A} ≤ 1_{K∖C}. A free scaling parameter as in the passage between the two forms of the Brunn–Minkowski inequality exists (the radius R in Theorem 2), but it only removes the difference between 1−(1−X)^δ and δX.

## 8. Literature

The duality in Section 2 is linear programming duality in the form of the minimax theorem of Kneser (1952) and Fan (1953); the new point, as far as we know, is its use for the operation A ↦ A_δ and the step from functions to sets. The decomposition in Section 5 is localization: Lovász–Simonovits [LS93], Kannan–Lovász–Simonovits [KLS95], in the form of Fradelizi and Guédon [FG04, Theorem 1] (−∞ ≤ s ≤ 1/2, f upper semicontinuous); needle decompositions with ∫f = 0 on every needle are also in Klartag [Kla17]. The sharp inequality is due to Bobkov–Nazarov [BN07] and Fradelizi [Fra09]; Theorem 4 is the dual form of the proof of [Fra09, Theorem 1] for s ≤ 1/2: there, too, the theorem of [FG04] reduces to measures with monotone density on segments, the gaps are treated by an integration by parts, and the first gap by s-concavity; [BN07, Sections 4 and 5] treats general densities on an interval with one exceptional gap and a decreasing rearrangement. New is that the estimate is written as a measure m that does not depend on A. A search for words (dual, certificate, linear programming) in the texts of [NSV02], [BN07], [Fra09], of Fradelizi–Guédon, Adv. Math. 204 (2006), of Tsuji's paper arXiv:2104.04705 and of the survey on the localization method arXiv:2512.10848 (December 2025) gave no dual form of the dilation inequality and no derivation of (1.3) from (1.1). This was not a systematic search.
[BN07] S. G. Bobkov, F. L. Nazarov, Zap. Nauchn. Sem. POMI 351 (2007), 54–78. [FG04] M. Fradelizi, O. Guédon, Discrete Comput. Geom. 31 (2004), 327–335. [Fra09] M. Fradelizi, Electron. J. Probab. 14 (2009), 2068–2090. [Kla17] B. Klartag, Mem. AMS 249 (2017), no. 1180. [KLS95] R. Kannan, L. Lovász, M. Simonovits, Discrete Comput. Geom. 13 (1995), 541–559. [LS93] L. Lovász, M. Simonovits, Random Struct. Algorithms 4 (1993), 359–412. [NSV02] F. Nazarov, M. Sodin, A. Volberg, Algebra i Analiz 14 (2002), no. 2, 214–234; arXiv:math/0108212. H. Kneser, C. R. Acad. Sci. Paris 234 (1952), 2418–2420. K. Fan, Proc. Nat. Acad. Sci. USA 39 (1953), 42–47. [Bor74] C. Borell, Convex measures on locally convex spaces, Ark. Mat. 12 (1974), 239–252, Theorem 2.2 (weak* compactness of κ-concave measures; quoted from [FG04]).

## 9. Tests (numerical, not used in the proofs)

`code/lp_line.py`: on a line, K = [0,1] with the density l^{n−1}, 40 random cases: the linear programming value in (9) equals the explicit certificate of Theorem 4 up to 2·10^{−15} and is at most 1−Φ_{1/n}. `code/lp_plane.py`: K = unit square with 12×12 and 20×20 cells, 14 cases: the value is at most 1−Φ_{1/2}(|C|), for the homothetic pair 0.5900 against 0.5904. `code/discs.py`: discs with R = 50 to 50000 and five arcs: start points in D_R that violate the core condition occur only in the exceptional set of Theorem 2, near the ends of the arcs.

## 10. A possible wording for the sheet

"Can one go in the opposite direction? In a formal sense, yes. Let C be a compact part of A_δ. There are a measure m on the segments from C to K and maps from large planar discs to K, which depend only on K, C and δ, such that (1.1) for these discs, applied to preimages of A (slightly changed, see Theorem 2(b)) with a disc added, gives in the limit λ_m(K∖A) ≤ δ|m|; together with C ⊂ A and (10) this is |K∖A| ≤ |K|−(δ|C|^{1/n}+(1−δ)|K|^{1/n})^n, and for C → A_δ it is (1.3), in all dimensions (Theorem 5). But (1.1) can be left out of this proof: the inequality λ_m(K∖A) ≤ δ|m| is also an immediate consequence of the definition of A_δ, and the exponent comes from (10), a statement about the pair (K,C) which is proved with the Brunn–Minkowski inequality and needles. This is not special to our proof: every bound |K∖A| ≤ c that holds for all A with C ⊂ A_δ follows from one average of the definition over segments that start in C and from C ⊂ A (Theorem 1). So (1.1) is never needed for a bound of this kind. This is a statement about the bounds, not about the possible ways to prove them."

## 11. Changes with respect to the note of the coordinator

(1) Theorem 1: K∖C instead of K in the positive part; general measures m instead of finitely supported ones (for n ≥ 2 necessary); then no ε is needed and the minimum is attained; w may be singular. (2) Theorem 1, sets instead of functions: a union of small balls with Poisson centres instead of a mosaic of cubes, because the length of a segment in a ball depends on the segment in a Hölder continuous way (for cubes it does not, if the segment is parallel to a face). (3) Theorem 2: the exceptional points lie in a layer of depth 3/δ; neighbourhoods of the ends of the arcs of diameter R^{1/2} alone would have an area of the order R, the order of the shell. General m by weak approximation. (4) Theorem 3 needs no push-forward of certificates: it is Theorem 1 for the image measure; the push-forward is Proposition 7. Several copies of A are treated by a Borel selection. (5) Theorem 4: needles by extreme points, explicit certificate on each needle.

## 12. Corrections of version 2 (after the hostile audit and the blind reconstruction)

F1: table of Section 0, line on Theorem 3. F2: the answer in Section 0, the wording in Section 10, one sentence each in Sections 6 and 7. F3: credit to Fradelizi in Section 8. F4: reference for the compactness, with a proof (end of Section 5). C1: Step 2 of Theorem 1. C2: (1.5) is defined. C3: m = 0 in Corollary 6. C4: order of the cases in Step 2 of Theorem 4. C5: Remark 4 (the supremum need not be attained). C6: one set of core points for all A in Theorem 2(a). C7: R ≥ c_0k²δ^{−4}. The remarks in Section 4 are renumbered (5 to 7).
A second proof of Step 3 of Theorem 1, without probability, is in the hostile audit, D1 (checked by the integrator; it gives Borel sets A instead of finite unions of balls).
