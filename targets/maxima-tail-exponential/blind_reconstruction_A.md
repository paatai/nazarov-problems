Curated by Paata Ivanisvili

# Blind reconstruction A — target `maxima-tail-exponential` (problem N067, part (b))

22 December 2026. First version (verdicts and route only) saved 04:37 PT; final version with complete proofs 05:10 PT.

Read: only `blind_statements_A.md` (md5 a325c5b2716367d99668469131bbd891) and the rules. Level 1 (hypotheses and claims only).

| Claim | Verdict | Level |
|---|---|---|
| Theorem 1 (P⁰{M ≥ m} ≥ e^{−Cm}) | **VALID** | 1, complete proof (Sections 1–7) |
| Theorem 2 (e^{−Ca} ≤ P⁰{\|A(p)\| ≥ a} ≤ Ce^{−ca}) | **VALID** | 1, complete proof |
| Theorem 3 (deterministic function of cost Ca) | **VALID** | 1, complete proof (Sections 2–7) |

No correction to the statements. Facts 1–7 of the statements file are used as given.

**Notation.** C, c > 0 are absolute constants that may change. N_r(E) = {z : dist(z,E) ≤ r}. *Ascending flow* means Z′ = +∇U; a gradient curve starts at p if and only if the ascending flow leads to p. If U = −|z|²/2 + Re G with G holomorphic, then U_x = −x + Re G′, U_y = −y − Im G′. In a turned frame z = e^{iθ}ζ, ζ = ξ+iη, the same holds with e^{iθ}G′(e^{iθ}ζ) in the place of G′.

**Idea.** S is a thin neighbourhood of a planar binary tree with root p. Three points make the cost linear in a.
1. Along a long straight edge U = −y² − (tiny slope); the slope may be as small as (length)^{−2}, and long edges are rare.
2. At each vertex U drops by a fixed amount. The equation ΔU = −2 is invariant under U ↦ w²U(·/w), so this drop can be made as small as we like by thinning the tree by the factor w. A path from the root to a leaf has only O(log a) vertices.
3. So U ≤ c₀·(generations left) with small c₀, and Σ_k (length of generation k)·e^{2c₀(K−k)} ≤ Ca if consecutive lengths have a ratio ρ with 1/2 < ρ < 1/√2. The upper bound on ρ makes the tree embedded; the lower one makes the last generations dominate.

## 1. Theorem 3 ⟹ Theorem 2 ⟹ Theorem 1

**Lower bound in Theorem 2.** Take F, S_j, ε_j from Theorem 3 and let ℬ be the set of entire g with |g|e^{−|z|²/2} ≤ ε_j on S_j⁺ for all j; ℬ = −ℬ is closed. If f ∈ F+ℬ, then by (iv) there is a local maximum p, |p| ≤ C, with A(p) ⊃ S∖{p}, so |A(p)| ≥ a. With Q = {|z| ≤ C} the definition of P⁰ gives P⁰{|A(p)| ≥ a} ≥ (3π/|Q|) P{f ∈ F+ℬ}. By fact 5, P{f ∈ F+ℬ} ≥ e^{−Σ|a_k|²}P{f ∈ ℬ}, and Σ|a_k|² = π^{−1}∫|F|²e^{−|z|²} ≤ Ca by (i).

*P{f ∈ ℬ} ≥ e^{−Ca}.* Cover S_j⁺ by the q_j discs D(v,ϱ_j) of (ii). By fact 4, f(v+z)e^{−zv̄−|v|²/2} = Σ_kξ_k^{(v)}z^k/√k! with standard complex Gaussian ξ_k^{(v)}; all Re ξ_k^{(v)}, Im ξ_k^{(v)} together form a centred Gaussian family. Let ϱ = ϱ_j, ε = ε_j ≥ e^{−ϱ²}, N = ⌈e⁴ϱ²⌉. For every z we have |z|^ke^{−|z|²/2}/√k! ≤ 1; for |z| ≤ ϱ and k > N it is ≤ (eϱ²/k)^{k/2} ≤ e^{−3k/2}. So |f(v+z)|e^{−|v+z|²/2} ≤ ε on D(v,ϱ) if |ξ_k^{(v)}| ≤ ε/(2(N+1)) for k ≤ N and |ξ_k^{(v)}| ≤ e^{k/2} for k > N, because Σ_{k>N}e^{−k} ≤ 2e^{−N} ≤ ε/2. Replace each condition |ξ| ≤ c by |Re ξ|, |Im ξ| ≤ c/√2 and apply fact 6 (to finite subfamilies, then pass to the limit). A condition with k ≤ N has probability ≥ (cε/(N+1))² ≥ e^{−Cϱ²}, and there are N+1 ≤ Cϱ² of them; those with k > N have product ≥ c. So each disc costs at most a factor e^{−Cϱ⁴}, and P{f ∈ ℬ} ≥ exp(−CΣ_jq_jϱ_j⁴) ≥ e^{−Ca}. ∎

**Upper bound in Theorem 2.** By fact 3, |A(p)| ≥ a implies M(p) ≥ a/π; use fact 1.

**Theorem 1.** By fact 3, P⁰{M ≥ m} ≥ P⁰{|A(p)| ≥ πm} ≥ e^{−Cπm}. With fact 1 this gives the two-sided statement. ∎

It remains to prove Theorem 3.

## 2. The local model

Let λ(z) = log(1+e^z), holomorphic (principal branch) for |Im z| < π and for Re z < 0. It has these properties.

- (a) λ(z) = z + λ(−z) for |Im z| < π. For 0 < y < π, Im λ(x+iy) = arg(1+e^xe^{iy}) lies in (0,y) and increases with x. Re λ(z) = log|1+e^z| > 0 if |y| ≤ π/2.
- (b) |λ(z)| ≤ 2e^{x} for x ≤ −1.
- (c) For x > 0: |λ(−z)| ≤ −log(1−e^{−x}) =: β(x) and |Im λ(−z)| ≤ arcsin(e^{−x}).

Fix τ = 60 and put T(z) = 1/(z²+400), p(s) = 2λ(s−τ) − λ(s−2τ). By (a), p(s) = s − E(s) with **E(s) = −2λ(τ−s) + λ(2τ−s)**. By (b), |p(s)| ≤ 5e^{Re s−τ} for Re s ≤ τ−10. By the monotonicity in (a), Im p(s) ≥ Im λ(s−τ) ≥ 0 if 0 < Im s < π.

**Vertex functions.** The incoming edge lies on (−∞,0]; the outgoing edges are the rays e^{iθ}[0,∞), θ ∈ Θ. Types: *Y*, Θ = {π/3, −π/3}; *bend*, Θ = {π/6} or {−π/6}; *leaf*, Θ = ∅; *root*, Θ = {0} and no incoming edge. Put

P_V(z) = −λ(−z) + Σ_{θ∈Θ}e^{−iθ}p(e^{−iθ}z) − T(z) (Y, bend),  P_V(z) = z − T(z) (leaf),  P_V(z) = p(z) − T(z) (root),

and V = −|z|²/2 + Re∫P. Let T_V be the union of the edges (rays) of the type. The branch points of the λ-terms are at distance ≥ π sin(π/6) = 1.57 from T_V, and |z²+400| ≥ 280 on N₂(T_V); so P_V is holomorphic near N_{3/2}(T_V), and |T| ≤ 0.004 there. On the outgoing edge θ and on the incoming edge define the *slope functions*

R(ζ) = ζ − e^{iθ}P_V(e^{iθ}ζ) = E(ζ) + e^{iθ}λ(−e^{iθ}ζ) − Σ_{θ′≠θ}e^{i(θ−θ′)}p(e^{i(θ−θ′)}ζ) + e^{iθ}T(e^{iθ}ζ),
Q(z) = z − P_V(z) = λ(z) − Σ_θe^{−iθ}p(e^{−iθ}z) + T(z)

(root: R = E + T; leaf: Q = T). Then V_ξ = −Re R, V_η = −2η + Im R on the outgoing edge, and V_x = −Re Q, V_y = −2y + Im Q on the incoming one.

**Regions.** Tr = {x ≤ 2/5, |y| ≤ 1}; Ch_θ = {e^{iθ}ζ : ξ ≥ 0, |η| ≤ 3/4}.

**Lemma 1 (signs).**
1. In Tr (types Y, bend, leaf): V_x ≤ −¼(x²+400)^{−1}, and V_y·sgn y ≤ −|y| + 0.01.
2. On the side |η| = 3/4 of Ch_θ, outside the interior of Tr: V_η·sgn η ≤ −0.1. The start ξ = 0 of Ch_θ lies in the interior of Tr or (Y) of the other Ch_{θ′}.
3. In Ch_θ with ξ ≤ 50: V_x ≤ −0.1 or V_ξ ≤ −1. For ξ ≥ 50 and |η| ≤ 1: V_ξ ≤ −(1/10)(ξ²+400)^{−1} and V_η·sgn η ≤ −|η| + 0.01. On the axis η = 0, ξ > 0: V_ξ < 0.
4. Root: for |z| ≤ 1 the C²-distance of V to −|z|²/2 + const is ≤ 0.01. For ξ ≥ 0 and |η| ≤ 3/4, ξ ≤ 50: |∇V + z| ≤ 0.01. For ξ ≥ 50 item 3 holds.

*Proof.* "Small" denotes a quantity of modulus ≤ 0.005; it always consists of T (|T| ≤ 1/280) and of terms p(s) with Re s ≤ 50, |p(s)| ≤ 5e^{−10}. The case θ < 0 follows from θ > 0 by conjugation.

(1) Let x ≤ 2/5, |y| ≤ 1. V_x = −Re λ(z) − Re T(z) + Σ_θRe e^{−iθ}p(e^{−iθ}z). Here Re λ > 0 by (a). Next, |z²+400|² = |z|⁴ + 800(x²−y²) + 400² ≤ (x²+401)², so Re T ≥ (x²+399)/(x²+401)² ≥ ½(x²+400)^{−1}. Finally Re(e^{−iθ}z) ≤ min(x,0)/2 + 1.4, so the last sum is ≤ 50e^{−60}e^{−|x|/2}, which is much smaller than ¼(x²+400)^{−1}. For 0 < y ≤ 1: V_y = −2y + Im λ(z) + small ≤ −y + 0.01. For the leaf type V_x = −Re T, V_y = −2y + Im T, and the same bounds hold.

(2) Write D = Im(e^{iθ}λ(−z)) = A sin θ + B cos θ, A = log|1+e^{−z}|, B = arg(1+e^{−z}), z = e^{iθ}ζ. By E = ζ − p, V_η = −η − Im p(ζ) + D + small, and Im p(ζ) has the sign of η. So V_η·sgn η ≤ −3/4 + D·sgn η + 0.005 on |η| = 3/4, and we need D·sgn η ≤ 0.64. Note B ≤ 0 for 0 < y < π.
 - θ = π/3, η = 3/4: x = ξ/2 − 0.6496, y = 0.866ξ + 0.375. Outside the interior of Tr we have y ≥ 1 (x ≥ 2/5 forces ξ ≥ 2.09), so ξ ≥ 0.721, x ≥ −0.289. If y ≤ π: |1+e^{−z}|² = 1 + 2e^{−x}cos y + e^{−2x} is at most its value at x = −0.289, y = 1 (if cos y ≤ 0 it is ≤ 1+e^{0.578} < 2.79), so A ≤ 0.721 and D ≤ 0.866·0.721 ≤ 0.625. If y > π: ξ ≥ 3.19, x ≥ 0.94, |λ(−z)| ≤ β(0.94) ≤ 0.50.
 - θ = π/3, η = −3/4: x = ξ/2 + 0.6496, y = 0.866ξ − 0.375 ≥ −0.375. If y ≤ π/2: A ≥ 0 and |B| ≤ arcsin(e^{−0.649}) ≤ 0.551, so −D ≤ 0.276. If y > π/2: x ≥ 1.77 and |λ(−z)| ≤ 0.19.
 - θ = π/6, η = 3/4: x = 0.866ξ − 0.375, y = ξ/2 + 0.6496; again y ≥ 1, so ξ ≥ 0.70, x ≥ 0.23. If y ≤ π: D ≤ ½log(1+e^{−0.23}) ≤ 0.30. If y > π: x ≥ 3.9, |λ(−z)| ≤ 0.05.
 - θ = π/6, η = −3/4: x = 0.866ξ + 0.375, y = ξ/2 − 0.6496. If y ≤ 0: A, B ≥ 0, so D ≥ 0. If 0 < y ≤ π/2: x ≥ 1.49, A ≥ 0, −D ≤ 0.866·arcsin(e^{−1.49}) ≤ 0.20. If y > π/2: x ≥ 4.2.

 Start line: ξ = 0 gives x = −η sin θ, |y| ≤ 0.66. For θ = π/6, |x| ≤ 3/8. For θ = π/3 either x < 2/5 or η < −0.46, and then in the coordinates of the other child ξ′ = 0.866|η| > 0, |η′| = |η|/2 ≤ 3/8.

(3) *ξ ≤ 50, |y| ≤ π/2.* By (a), V_x = −x − Re λ(−z) + small = −log|1+e^z| + small; |1+e^z|² ≥ 1+e^{2x} and x ≥ −0.65, so V_x ≤ −0.12 + 0.005.
 *ξ ≤ 50, |y| > π/2* (then y > 0): V_ξ = −ξ − (A cos θ − B sin θ) + small. If y ≤ π, then −B sin θ ≥ 0, so V_ξ ≤ −ξ + (−A)₊cos θ + small.
 For θ = π/3: ξ ≥ 1.38; if y ≤ 2.2, then |1+e^{−z}| ≥ sin y gives −A ≤ 0.22 and V_ξ ≤ −1.2; if 2.2 ≤ y ≤ π, then ξ ≥ 2.1, x ≥ 0.4, −A ≤ β(0.4) ≤ 1.12 and V_ξ ≤ −1.5; if y > π, then ξ ≥ 3.19, |λ(−z)| ≤ 0.50.
 For θ = π/6: ξ ≥ 1.84, x ≥ 1.21, |λ(−z)| ≤ 0.36 and V_ξ ≤ −1.4.
 *Axis, 0 < ξ ≤ 50.* If y = ξ sin θ > π/2 use the last lines. If y ≤ π/2, then A ≥ 0 ≥ B and V_ξ ≤ −ξ − A cos θ + 0.005 < 0, since A ≥ 0.6 for ξ ≤ 0.1.
 *ξ ≥ 50, |η| ≤ 1.* With t = e^{τ−ξ} ≤ e^{10}: |1+e^{τ−ζ}|⁴ ≤ (1+t)⁴ < 1 + e^{τ}t + e^{2τ}t² ≤ |1+e^{2τ−ζ}|², i.e. Re E(ζ) > 0. Next, e^{iθ}T(e^{iθ}ζ) = (e^{iθ}ζ²+400e^{−iθ})^{−1} has real part ≥ (¼ξ²+200)(ξ²+401)^{−2} ≥ (1/5)(ξ²+400)^{−1}, because Re e^{iθ}ζ² ≥ ½(ξ²−1) − 2ξ ≥ ¼ξ². The remaining terms of R are ≤ 6e^{−ξ/2} ≤ 10^{−3}(ξ²+400)^{−1}. So V_ξ = −Re R ≤ −(1/10)(ξ²+400)^{−1}. For η > 0, Im E(ζ) = η − Im p(ζ) ≤ η, so V_η = −2η + Im R ≤ −η + 0.01.

(4) ∇V + z is the conjugate of P_V = p − T, which is ≤ 0.004 for ξ ≤ 50, and |P_V′| ≤ 0.001 for |z| ≤ 1. For ξ > 0 on the axis, V_ξ = −ξ + p(ξ) − T(ξ) < 0 if ξ ≤ 50. The part ξ ≥ 50 is as in (3), without the term λ(−·). ∎

(The signs of Lemma 1 were also checked numerically on fine grids; see Section 8.)

**Lemma 2 (decay).** R(ζ) is holomorphic and |R(ζ)| ≤ C|ζ|^{−2} for ξ ≥ 3τ, |η| ≤ 3/2 + (ξ−3τ)/20. Q(z) is holomorphic and |Q(z)| ≤ C|z|^{−2} for x ≤ −3τ, |y| ≤ 3/2 + (|x|−3τ)/20. For |ζ| ≥ 188, resp. |z| ≥ 188, they are ≤ 10^{−4} there.

*Proof.* For ξ > 2τ, E(ζ) is given by its formula and (b), and is ≤ 5e^{2τ−ξ}. The other λ- and p-terms are evaluated at points with real part ≤ −0.4|ζ| + 2 (resp. ≤ −0.4|z|+2), because 0.5 − 0.87/20 > 0.4; so they are ≤ Ce^{−0.4|ζ|}, and ≤ 10^{−30} for |ζ| ≥ 188. And |T| ≤ (|z|²−400)^{−1} ≤ 3·10^{−5}. ∎

Hence there is an absolute Δ₀ ≥ 1 with ∫_0^∞|Re R(ξ)|dξ + ∫_{−∞}^0|Re Q(x)|dx ≤ Δ₀ for all types.

**Edge functions.** Let e be an edge of length ℓ ≥ 10⁴ from a vertex v to a vertex v′, ζ = ξ+iη the coordinate with v = 0, v′ = ℓ. In the middle of e we use the potential V_e with slope function R_v(ζ) + Q_{v′}(ζ−ℓ):

∂_ξV_e = −Re[R_v(ζ)+Q_{v′}(ζ−ℓ)],  ∂_ηV_e = −2η + Im[R_v(ζ)+Q_{v′}(ζ−ℓ)].

This is again of the form −|z|²/2 + Re(holomorphic). A leaf end counts as a vertex; there Q_{v′} = T, and this term keeps a definite slope near the leaf end. By Lemma 1 (1),(3) and Lemma 2, for 50 ≤ ξ ≤ ℓ+2/5, |η| ≤ 1, d_e = min(|ξ|,|ξ−ℓ|):

(2.1) ∂_ξV ≤ −c(1+d_e)^{−2},  ∂_ηV·sgn η ≤ −|η| + 0.02,

for V = V_v, V_e, V_{v′} on the parts |ζ| ≤ d₁+10, d_e ≥ d₁−2, |ζ−ℓ| ≤ d₁+10 respectively, where **d₁ = 190**. (For V_v and V_{v′} this is Lemma 1. For V_e, Lemma 1 gives Re R_v(ζ) ≥ (1/10)(ξ²+400)^{−1} and Re Q_{v′}(ζ−ℓ) ≥ ¼((ξ−ℓ)²+400)^{−1}, and both functions are ≤ 10^{−4}.) For d_e ≥ d₁ and |η| ≤ 3/2+(d_e−d₁)/20, Lemma 2 gives

(2.2) V_e(ζ) ≤ V_e(ξ) − η²/2 + ½.

## 3. The tree and the potential on it

**Construction.** Let ρ = 3/5, ℓ_s ≥ 10⁴ (to be chosen), ℓ_* = 1000ℓ_s, K ≥ 0 an integer, L_k = ρ^{−(K−k)}ℓ_* (0 ≤ k ≤ K). A *macro-edge of generation k* is a segment of length L_k. If k < K, its end is a Y-vertex, from which two *short edges* of length ℓ_s leave in the directions ±π/3 relative to the macro-edge; each of them ends in a bend of angle ±π/6 (away from the axis), where a macro-edge of generation k+1 starts. So, in the frame in which the macro-edge is [0,L_k] on the x-axis, its two *children* start at (L_k+ℓ_s/2, ±(√3/2)ℓ_s) and have the directions ±π/2. If k = K, the end is a *leaf end*. T is the tree that starts at the root 0 with one macro-edge of generation 0 along the positive x-axis; it has 2^k macro-edges of generation k. The two short edges after a macro-edge of generation k also get generation k. 𝒱 is the set of all vertices, including the root and the leaf ends. For a macro-edge e, 𝒯(e) is the union of e and everything that follows it. For a point t of an edge e, d_e(t) is the distance from t to the two endpoints of e.

**Size of the subtrees.** For e of generation k, in its frame, 𝒯(e) ⊂ [0,X_k]×[−Y_k,Y_k] with X_K = L_K, Y_K = 0, Y_k = (√3/2)ℓ_s + X_{k+1}, X_k = L_k + ℓ_s/2 + Y_{k+1}. (The subtrees of the children start at x = L_k+ℓ_s/2 and extend by Y_{k+1} < L_k to both sides.) So X_k ≤ L_k + 1.37ℓ_s + X_{k+2} (X_{K+1} = X_{K+2} := 0), and with n = K−k, X_k ≤ L_k(1−ρ²)^{−1} + 1.37(n/2+1)ℓ_s ≤ 1.57L_k, because (n/2+1)ρ^n ≤ 1 and ℓ_s = 10^{−3}ℓ_* = 10^{−3}ρ^nL_k. Hence Y_k ≤ 0.95L_k and

(3.1) in the frame of a macro-edge of generation k, the points of 𝒯(e) of generation ≥ k+2 satisfy |y| ≥ L_{k+1} − Y_{k+2} ≥ (1−0.95ρ)L_{k+1} ≥ 0.43L_{k+1}; the subtree of the upper (lower) child lies in y ≥ (√3/2)ℓ_s (resp. y ≤ −(√3/2)ℓ_s); e and its short edges lie in |y| ≤ (√3/2)ℓ_s.

**Lemma 3 (distances).**
(G1) If t′ has generation k′ and t has generation k ≥ k′+2, then |t−t′| ≥ 0.4L_{k′+1}.
(G2) If t ∈ e and t″ ∈ T∖e, then |t−t″| ≥ 0.4d_e(t).
(G3) Different vertices have distance ≥ ℓ_s; edges without a common endpoint have distance ≥ ℓ_s/10.
(G4) If R ≤ ℓ_s/100, then T∩D(z,R) is empty, or it is D(z,R)∩I for a segment I, or D(z,R)∩(a star of rays). The angles between neighbouring rays of the star are 2π/3, 2π/3, 2π/3 (at a Y) or 5π/6, 7π/6 (at a bend).

*Proof.* For two points t, t″ let e* be the macro-edge of the largest generation i with t, t″ ∈ 𝒯(e*), and use its frame. By maximality t, t″ are not in the subtree of the same child.

(G1) i ≤ k′. If i = k′, then |y(t′)| ≤ ℓ_s and |y(t)| ≥ 0.43L_{k′+1}, where L_{k′+1} ≥ 1000ℓ_s. If i < k′, then t, t′ are in the subtrees of different children, so |t−t′| ≥ |y(t)| ≥ 0.43L_{i+1} ≥ 0.43L_{k′+1}.

(G2), *e a macro-edge of generation k.* Let t = (ξ,0) in its frame. If t″ ∈ 𝒯(e): the short edges after e and the child macro-edges lie in x ≥ L_k, distance ≥ L_k−ξ; everything after the child macro-edges has |y| ≥ 0.43L_{k+1} ≥ 0.25L_k ≥ 0.5d_e(t). If t″ ∉ 𝒯(e), then k ≥ 1 and i ≤ k−1; say t is on the upper side of e*. Then y(t″) ≤ (√3/2)ℓ_s. If i = k−1, then e is the upper child of e* and y(t) = (√3/2)ℓ_s+ξ, distance ≥ ξ. If i ≤ k−2, then y(t) ≥ 0.43L_{i+1} ≥ 0.43L_k and the distance is ≥ 0.4L_k ≥ 0.8d_e(t).

*e a short edge after a macro-edge e° of generation k;* d_e(t) ≤ ℓ_s/2. If t″ ∈ 𝒯(e°): if t″ is on e° or on the other short edge, the angle at the Y-vertex is 2π/3 > π/2, so |t−t″| is at least the distance from t to the Y-vertex; on the next macro-edge the angle at the bend is 5π/6, same argument; in the subtree of the other child |t−t″| ≥ (√3/2)ℓ_s; after the next macro-edge |t−t″| ≥ 0.43L_{k+1}−ℓ_s. If t″ ∉ 𝒯(e°), then i ≤ k−1, y(t″) ≤ (√3/2)ℓ_s, and y(t) ≥ (√3/2)ℓ_s+L_k (if i = k−1) or ≥ 0.43L_{i+1} (if i ≤ k−2); so

(3.2) |t−t″| ≥ 0.4L_k for t in the end junction (or the leaf end) of e° and t″ ∉ 𝒯(e°).

(G3) The three vertices of one junction have mutual distances ℓ_s, ℓ_s, √3ℓ_s. Two vertices from different junctions (leaf ends and the root count as junctions): let e° be the macro-edge of the larger generation k that ends in one of them (it exists, as only the root is not an end). The other vertex is the start of e°, and then the distance is ≥ L_k, or it is not in 𝒯(e°), and then (3.2) applies. If t ∈ e₁, t″ ∈ e₂ and |t−t″| < ℓ_s/10, then by (G2) both points are within ℓ_s/4 of endpoints of their edges; these endpoints have distance < ℓ_s, so they coincide.

(G4) By (G3) the edges that meet D(z,R) have pairwise a common endpoint. If there are at least two of them, all have the same common endpoint v, as T is a tree. Points t₁, t₂ of two of them in D(z,R) have distance ≤ 2R, so by (G2) they are within 5R of endpoints, which coincide by (G3) and hence are v. So |z−v| ≤ 6R, and all edges at v have length ≥ ℓ_s ≥ 100R. ∎

**Neighbourhoods of T.** For an edge e of length ℓ with coordinate ζ, let 𝒟_e = {dist(ζ,e) < 3/2} ∪ {d₁ ≤ ξ ≤ ℓ−d₁, |η| < W_e(ξ)}, W_e(ξ) = 3/2 + (d_e(ξ)−d₁)₊/20, and 𝒟 = ∪𝒟_e. If z ∈ 𝒟_e∩𝒟_{e′}, e ≠ e′, there are t ∈ e, t″ ∈ e′ with |t−t″| ≤ 3 + max(d_e(t),d_{e′}(t″))/10, so (G2) gives d_e(t), d_{e′}(t″) ≤ 10. By (G3), e, e′ have a common endpoint v and |z−v| ≤ 12.

**The potential.** At a vertex v use V_v (Section 2) in the frame of its incoming edge, on edges V_e. In global coordinates each is −|z|²/2 + Re G_v, −|z|²/2 + Re G_e, with G_v holomorphic near the closure of 𝒟∩D(v,d₁+10) and G_e holomorphic near the closure of 𝒟_e∩{d_e ≥ d₁−2} (Lemma 2; both domains are simply connected, being neighbourhoods {|η| < W(ξ)} of an edge or of a star); changing the origin changes G only by a polynomial of degree 1. As T is a tree, we can choose the additive constants one after the other such that G_v = G_e at the point of e at distance d₁ from v, for every v and every edge e at v. Near an endpoint v of e, G_v′−G_e′ is (up to a unimodular constant factor) the slope function of the other endpoint of e, evaluated at distance ≥ ℓ/2 from that endpoint. So by Lemma 2

(3.3) |G_v − G_e| ≤ Cℓ_s^{−2} on 𝒟_e∩{d₁−2 ≤ |z−v| ≤ d₁+12}.

Let V_* = V_v, G_* = G_v if |z−v| ≤ d₁ and V_* = V_e, G_* = G_e on the rest of 𝒟_e, and h = V_*|_T. Then h is continuous. By Lemma 1 h decreases along T away from the root, and by the definition of Δ₀ by at most Δ₀ on each edge. By symmetry h(t) depends only on the length of the path from 0 to t. So we may fix the last constant by h = 0 at all leaf ends. A path meets at most two edges per generation, hence for t, t₀ of generations k′, k₀

(3.4) h(t) − h(t₀) ≤ 2Δ₀(k₀−k′+1)₊,  0 ≤ h(t₀) ≤ 2Δ₀(K−k₀+1).

Let t(z) be a nearest point of T. Since ∇V_* is bounded on 𝒟∩N_{d₁+20}(𝒱), and by (2.2),

(3.5) |V_*(z) − h(t(z))| ≤ C on N_{1.2}(T);  V_* ≤ h(t(z)) + C on 𝒟∩N_{d₁+20}(𝒱);  V_* ≤ h(ξ) − η²/2 + ½ on 𝒟_e∩{d_e ≥ d₁}.

## 4. The entire function

**Lemma 4 (Hörmander's estimate in one variable).** Let φ ∈ C^∞(ℂ) be real, Δφ > 0, and κ ∈ C_c^∞(ℂ). There is u ∈ C^∞(ℂ) with ∂u/∂z̄ = κ and ∫|u|²e^{−φ} ≤ 4∫|κ|²(Δφ)^{−1}e^{−φ}.

*Proof.* For α ∈ C_c^∞ put δα = −e^φ∂_z(e^{−φ}α). Then ∫(∂_{z̄}β)ᾱe^{−φ} = ∫β\overline{δα}e^{−φ} for smooth β, and ∂_{z̄}δα − δ∂_{z̄}α = φ_{zz̄}α. So ∫|δα|²e^{−φ} = ∫|∂_{z̄}α|²e^{−φ} + ∫φ_{zz̄}|α|²e^{−φ} ≥ ¼∫Δφ|α|²e^{−φ}. By Cauchy–Schwarz |∫κᾱe^{−φ}|² ≤ I·∫|δα|²e^{−φ}, I = 4∫|κ|²(Δφ)^{−1}e^{−φ}. By the Riesz theorem there is u with ∫|u|²e^{−φ} ≤ I and ∫u\overline{δα}e^{−φ} = ∫κᾱe^{−φ} for all α, i.e. ∂_{z̄}u = κ as distributions; u is smooth because κ is. ∎

**Lemma 5 (screening).** For every δ ∈ (0,1) there are B, r₀ (depending on δ only) such that, if ℓ_s ≥ 100(r₀+10), there is a Lipschitz function g: ℂ → [0,B] with Δg ≥ −δ (as a distribution), g = 0 on N_{1.15}(T), g ≥ 1 on {dist(z,T) ≥ 1.3}.

*Proof.* Let A = 100, r₀ = (4A/δ)², B = Ar₀^{3/2}, R = r₀+10. Fix z₁ with dist(z₁,T) ≥ 1.3.

*Claim.* There are a unit vector n and a = z₁ − 0.15n such that the open sector 𝒲 with apex a, axis n and opening 2π/3 satisfies 𝒲∩D(a,r₀)∩N_{1.15}(T) = ∅.

A point of D(a,r₀)∩N_{1.15}(T) is within 1.15 of T∩D(z₁,R). Use (G4). If T∩D(z₁,R) is empty, any n works. Suppose T∩D(z₁,R) lies in a closed convex set I with dist(z₁,I) ≥ 1.3; let t₁ be the point of I nearest to z₁ and n the direction from t₁ to z₁. Then I lies in {⟨z−t₁,n⟩ ≤ 0}, N_{1.15}(I) in {⟨z−t₁,n⟩ ≤ 1.15}, and 𝒲 ⊂ {⟨z−a,n⟩ > 0} with ⟨a−t₁,n⟩ ≥ 1.15. This covers the case of a segment, and the case where z₁ lies in the sector of angle 7π/6 of a bend (I = the complementary convex sector, whose boundary is the star). In the remaining case z₁ lies in a convex sector Λ of opening β ∈ {2π/3, 5π/6} between two neighbouring rays of the star with vertex v. Then z₁ has distance ≥ 1.3 from both lines that contain the sides of Λ: this is clear for a side whose angle with z₁−v is ≤ π/2; if the angle φ₁ with one side is > π/2, then the angle with the other side is β−φ₁ ≤ π−φ₁ < π/2, so |z₁−v| sin φ₁ ≥ |z₁−v| sin(β−φ₁) ≥ 1.3. Let n be the direction of the bisector of Λ. Then a has distance ≥ 1.15 from both lines, and moving from a in a direction within π/3 ≤ β/2 of n does not decrease these distances (it strictly increases them in the open sector). So 𝒲 ⊂ Λ has distance > 1.15 from ∂Λ, hence from the star. This proves the claim.

For z ∈ 𝒲 write z−a = nω, |arg ω| < π/3, and let H = A Re ω^{3/2} on 𝒲, H = 0 off 𝒲. H is continuous, ≥ 0, harmonic where it is positive, so it is subharmonic. Let q = (H − (δ/4)|z−a|²)₊. Then q + (δ/4)|z−a|² = max(H, (δ/4)|z−a|²) is subharmonic, so Δq ≥ −δ. Further q = 0 for |z−a| ≥ r₀ (there H ≤ A|z−a|^{3/2} ≤ (δ/4)|z−a|²), 0 ≤ q ≤ B, q = 0 on N_{1.15}(T) by the claim, and q(z₁) ≥ A(0.15)^{3/2} − 1 ≥ 1. All these q = q_{z₁} have a common Lipschitz constant, so g = sup_{z₁}q_{z₁} is Lipschitz, and Δg ≥ −δ because q_{z₁}+(δ/4)|z|² is subharmonic for each z₁. ∎

**Choice of w.** Fix w ∈ (0,1] with e^{4w²Δ₀} ≤ 1.1. *From now on C may depend on w, but not on M, ℓ_s, K.*

**The first approximation.** Let χ ∈ C^∞, 0 ≤ χ ≤ 1, |∇χ| ≤ C, χ = 1 if dist(z,ℂ∖𝒟) ≥ 0.1, χ = 0 if dist(z,ℂ∖𝒟) ≤ 0.02. For v ∈ 𝒱 let ω_v be smooth, ω_v = 1 for |z−v| ≤ d₁, ω_v = 0 for |z−v| ≥ d₁+10, |∇ω_v| ≤ 1. Let F̃₀ = χ[ω_ve^{w²G_v} + (1−ω_v)e^{w²G_e}] on 𝒟_e∩{d₁ ≤ |z−v| ≤ d₁+10}, F̃₀ = χe^{w²G_*} elsewhere in 𝒟, F̃₀ = 0 off 𝒟. Then F̃₀ ∈ C_c^∞ and κ := ∂F̃₀/∂z̄ = κ′+κ″, where κ′ contains the derivative of χ and κ″ those of ω_v. Let d(z) = dist(z,𝒱). By (3.3), (3.5):

(4.1) on supp κ′: dist(z,T) ≥ 1.4. If d(z) ≤ d₁+20, then |κ′|e^{−w²|z|²/2} ≤ Ce^{w²h(t(z))}. If z ∈ 𝒟_e, d_e ≥ d₁, then |κ′|e^{−w²|z|²/2} ≤ Ce^{w²(h(ξ)−η²/2)} and |η| ≥ W_e(ξ) − 0.11.
(4.2) on supp κ″: |κ″|e^{−w²|z|²/2} ≤ Cℓ_s^{−2}e^{w²h(t(z))} and d(z) ≤ d₁+10.

**The weight.** Let |z|_* = (1+|z|²)^{1/2} − 1. It is 1-Lipschitz, |z|−1 ≤ |z|_* ≤ |z|, 0 ≤ Δ|z|_* ≤ 2. Let c₂ = w²/16, c₃ = w²/4, M ≥ 1, δ = w²/(8M), g as in Lemma 5 for this δ (so ℓ_s is large depending on M), and

ψ₀(z) = max_{t∈T}[w²h(t) − c₂|z−t|_*],  ψ = (ψ₀+Mg)∗μ,  φ = w²|z|² + 2ψ,

μ a smooth probability density supported in |z| ≤ 0.01. As a maximum of functions with Laplacian ≥ −2c₂, ψ₀ has Δψ₀ ≥ −2c₂ = −w²/8. So Δψ ≥ −w²/4 and Δφ ≥ 4w² − w²/2 ≥ 3w². ψ₀ is c₂-Lipschitz. We need two bounds.

(4.3) ψ(z) ≥ w²h(t) − c₂|z−t| − C for all t ∈ T, and ψ(z) ≥ M + w²h(t) − c₂|z−t| − C if dist(z,T) ≥ 1.31. (Clear.)
(4.4) If dist(z,T) ≤ 1.13, then ψ(z) ≤ w²h(t(z)) + C.

*Proof of (4.4).* There g∗μ = 0. Let t₀ = t(z) have generation k₀ and let t ∈ T have generation k′, j = k₀−k′. If j ≤ 1, then h(t) ≤ h(t₀)+4Δ₀ by (3.4). If j ≥ 2, then |t−t₀| ≥ 0.4L_{k′+1} ≥ 0.4ℓ_*ρ^{−(j−1)} ≥ 10⁶ρ^{−(j−1)} by (G1), and w²h(t) − c₂|z−t|_* − w²h(t₀) ≤ w²[2Δ₀(j+1) − (10⁶ρ^{−(j−1)} − 3)/16] ≤ C. ∎

**The correction.** Let {z_j} be a maximal ½-separated subset of supp κ, {χ_j} a smooth partition of unity on supp κ with supp χ_j ⊂ D(z_j,1), |∇χ_j| ≤ C, κ_j = χ_jκ, ‖κ_j‖² = ∫|κ_j|²e^{−φ}. Let t_j = t(z_j) if d(z_j) ≤ d₁+10, and t_j = (ξ(z_j),0) ∈ e if z_j ∈ 𝒟_e, d(z_j) > d₁+10. Put ε′ = e^{−M}+ℓ_s^{−2}. Then

(4.5) ‖κ_j‖ ≤ Cε′(1+d(z_j))^{−3},  e^{ψ₀(z_j)}‖κ_j‖ ≤ Ce^{w²h(t_j)}.

*Proof.* If D(z_j,1) meets supp κ only where d(z) ≤ d₁+20, then |κ|²e^{−φ} = |κ|²e^{−w²|z|²}e^{−2ψ} ≤ C(e^{−2M}+ℓ_s^{−4}) by (4.1)–(4.3) (for κ′ use g ≥ 1), and ψ₀(z_j) ≤ w²h(t_j)+C by (4.4) and the Lipschitz property. Otherwise κ = κ′ on D(z_j,1) and with t = (ξ,0), |κ′|²e^{−φ} ≤ Ce^{−2M}exp(−w²η²+2c₂|η|) ≤ Ce^{−2M}e^{−w²η²/2}; here |η| ≥ W_e(ξ)−0.11 and d(z_j) ≤ C(1+W_e(ξ)). This gives the first bound with any power of 1+d(z_j). Moreover ψ₀(z_j) ≤ ψ₀(t_j)+c₂|z_j−t_j| ≤ w²h(t_j)+C+c₂(W_e+1), and e^{c₂W_e−w²(W_e−0.11)²/4} ≤ C. ∎

φ_j = φ − 2c₃|z−z_j|_* satisfies Δφ_j ≥ 3w²−4c₃ = 2w². Lemma 4 gives u_j with ∂u_j/∂z̄ = κ_j and

(4.6) ∫|u_j|²e^{−φ+2c₃|z−z_j|_*} ≤ C‖κ_j‖².

Let u = Σ_ju_j (a finite sum) and **F̃ = F̃₀ − u**. F̃ is entire.

**Pointwise bound.** If dist(z₀,T) ≤ 1.1, then

(4.7) |u(z₀)|e^{−w²|z₀|²/2} ≤ Cε′(1+d(z₀))^{−3}e^{w²h(t(z₀))}.

*Proof.* Let D = D(z₀,0.03) and u^♯(z) = u(z)exp(−w²z̄₀(z−z₀) − w²|z₀|²/2). Then |u^♯(z)| = |u(z)|e^{−w²|z|²/2+w²|z−z₀|²/2} and |∂u^♯/∂z̄| = |κ(z)|e^{−w²|z|²/2+w²|z−z₀|²/2}. On D, κ = κ″. By the Cauchy–Pompeiu formula and the mean value property, |u^♯(z₀)| ≤ C(‖u^♯‖_{L²(D)} + sup_D|∂u^♯/∂z̄|). The second term is ≤ Cℓ_s^{−2}e^{w²h(t(z₀))}, and it is 0 unless d(z₀) ≤ d₁+11. For the first one, ψ ≤ w²h(t(z₀))+C on D by (4.4), so by (4.6), (4.5)
‖u^♯‖_{L²(D)} ≤ CΣ_je^{w²h(t(z₀))}(∫_D|u_j|²e^{−φ})^{1/2} ≤ Ce^{w²h(t(z₀))}Σ_je^{−c₃|z₀−z_j|}ε′(1+d(z_j))^{−3}.
Since 1+d(z₀) ≤ (1+d(z_j))(1+|z₀−z_j|) and the z_j are ½-separated, the sum is ≤ Cε′(1+d(z₀))^{−3}. ∎

**Norm bound.** There are C_M, C_M′ depending on w, M (and B) only, with

(4.8) ∫|F̃|²e^{−w²|z|²} ≤ C_M∫_Te^{2w²h(t)}|dt| ≤ C_M′ℓ_*2^K.

*Proof.* By (3.5), ∫|F̃₀|²e^{−w²|z|²} ≤ C∫_Te^{2w²h}|dt|. By Cauchy–Schwarz |u|² ≤ (Σ_je^{−c₂|z−z_j|})(Σ_j|u_j|²e^{c₂|z−z_j|}) ≤ CΣ_j|u_j|²e^{c₂|z−z_j|}, and e^{2ψ(z)} ≤ Ce^{2MB}e^{2ψ₀(z_j)+2c₂|z−z_j|}. As 3c₂ ≤ 2c₃, (4.6) and (4.5) give
∫|u|²e^{−w²|z|²} = ∫|u|²e^{2ψ}e^{−φ} ≤ C_MΣ_je^{2ψ₀(z_j)}‖κ_j‖² ≤ C_MΣ_je^{2w²h(t_j)} ≤ C_M∫_Te^{2w²h}|dt|;
in the last step we used that a unit segment of T contains at most C of the points t_j (supp κ′ lies in two thin layers |η| ∈ [W_e−0.11, W_e] where d_e ≥ d₁, and in N_{3/2}(T) otherwise). Finally, by (3.4) and the choice of w,
∫_Te^{2w²h}|dt| ≤ Σ_k2^k(L_k+2ℓ_s)e^{4w²Δ₀(K−k+1)} ≤ 2Σ_k2^kL_k(1.1)^{K−k+1}, and 2^kL_k = 2^Kℓ_*(2ρ)^{−(K−k)} = 2^Kℓ_*(1.2)^{−(K−k)}. The series Σ(1.1/1.2)^n converges. ∎

## 5. The set S and the perturbation

**The set.** For an edge e of length ℓ that does not end in a leaf, let 𝒮_e = {0 ≤ ξ ≤ ℓ+2/5, |η| ≤ r_e(ξ)} in the coordinate of e, where r_e is smooth and nondecreasing, r_e = 3/4 on [0,ℓ/3], r_e = 1 on [2ℓ/3,∞), 0 ≤ r_e′ ≤ 1/ℓ. For a leaf edge let 𝒮_e = {0 ≤ ξ ≤ ℓ, |η| ≤ 3/4}. Let D₀ = {|z| ≤ 3/4},

S̃ = D₀ ∪ ∪_e𝒮_e,  S̃_k = ∪{𝒮_e : e of generation k} (plus D₀ if k = 0),  S = wS̃,  S_k = wS̃_k,  0 ≤ k ≤ K.

These sets are compact, S̃ is connected, and S̃ ⊂ N_{1.08}(T) (points of the trunk with 0 ≤ x ≤ 2/5 have |z| ≤ (1.16)^{1/2}). Near a vertex v ≠ 0 which is not a leaf end, in D(v,ℓ_s/20), the set S̃ is Tr∪∪_θCh_θ of Section 2, by (G2), (G3).

**Parameters.** Let ε_k = c₅L_k^{−2} with a small c₅ ∈ (0,1). Let F(z) = F̃(z/w). *Let f be entire with |f−F|e^{−|z|²/2} ≤ ε_k on S_k⁺ for all k.* Put f̃(z) = f(wz), Ṽ(z) = w^{−2}log|f̃(z)| − |z|²/2; so U_f(wz) = w²Ṽ(z).

**Lemma 6.** There is C₅ (depending on w only) such that for z₀ ∈ S̃: f̃ has no zero in D(z₀,0.02), and at z₀

|∇(Ṽ−V_*)| + |D²(Ṽ−V_*)| ≤ C₅(ε′+c₅)(1+d(z₀))^{−2}, provided C₅(ε′+c₅) ≤ 1,

where V_* denotes the branch (V_v or V_e) used at z₀.

*Proof.* D(z₀,0.02) ⊂ N_{1.1}(T). Let G be the branch at z₀, V the corresponding potential; by (3.5), (3.3), V ≥ h(t(z₀)) − C ≥ −C on D(z₀,0.02). By (3.3) F̃₀ = e^{w²G}(1+O(ℓ_s^{−2})), and F̃₀ = e^{w²G} if d(z₀) > d₁+11. By (4.7) |u|e^{−w²|z|²/2} ≤ Cε′(1+d(z₀))^{−3}e^{w²V}. If z₀ ∈ S̃_k, then D(wz₀,0.02w) ⊂ S_k⁺, so |f̃−F̃|e^{−w²|z|²/2} ≤ c₅L_k^{−2} ≤ Cc₅(1+d(z₀))^{−2}e^{w²V}, as d(z₀) ≤ L_k+2. Since |e^{w²G}|e^{−w²|z|²/2} = e^{w²V}, together f̃ = e^{w²G}(1+ν) on D(z₀,0.02) with ν holomorphic, |ν| ≤ C(ε′+c₅)(1+d(z₀))^{−2}. If this is ≤ 1/2, then Ṽ−V = w^{−2}log|1+ν|, and Cauchy's estimates give the claim. ∎

**Margins.** By Lemma 1 and (2.1) there is an absolute c₆ > 0 such that, in the frames of Section 2:
 (m1) on D₀: |∇V_*+z| ≤ 0.01, |D²V_*+I| ≤ 0.01; the same first bound on the root edge for ξ ≤ 50;
 (m2) in 𝒮_e with 50 ≤ ξ: ∂_ξV_* ≤ −c₆(1+d_e)^{−2} and ∂_ηV_*·sgn η ≤ −|η|+0.02;
 (m3) in 𝒮_e with ξ ≤ 50, e not the root edge: ∂_xV_* ≤ −0.1 or ∂_ξV_* ≤ −1, x being the coordinate along the incoming edge of the start v of e;
 (m4) on |η| = 3/4, ξ ≤ 50, outside the interior of Tr: ∂_ηV_*·sgn η ≤ −0.1.
Here d_e = min(ξ,|ξ−ℓ|). By (G2), d(z) ≥ 0.4d_e − 2 on 𝒮_e, so (1+d(z))^{−2} ≤ C(1+d_e)^{−2}. Hence, if C₅(ε′+c₅) ≤ c₇ with a suitable c₇ > 0 depending on w only, all inequalities (m1)–(m4) remain true for Ṽ with 0.02 instead of 0.01, c₆/2 instead of c₆, 0.03 instead of 0.02 and 0.09, 0.9, 0.09 instead of 0.1, 1, 0.1.

**Order of the choices.** τ = 60, d₁ = 190, Δ₀, w; then C₅, c₇ (depending on w only); then M and a lower bound for ℓ_s such that C₅(e^{−M}+ℓ_s^{−2}) ≤ c₇/2, and c₅ = min(1/2, c₇/(2C₅)); then δ = w²/(8M), r₀, B from Lemma 5; then ℓ_s ≥ max(10⁴, 100(r₀+10)) and as required before; ℓ_* = 1000ℓ_s. All these are absolute constants. Only K depends on a.

**Lemma 7.** (1) f̃ has no zeros in S̃. (2) Ṽ has exactly one critical point p̃ in S̃; |p̃| ≤ 0.1, and p̃ is a nondegenerate local maximum. (3) S̃ is forward invariant under Z′ = ∇Ṽ(Z). (4) Every solution of Z′ = ∇Ṽ(Z) that starts in S̃ converges to p̃ as time → +∞.

*Proof.* (1) is in Lemma 6. (2) On D₀, D²Ṽ is negative definite and D₀ is convex, so there is at most one critical point in D₀; it exists, because ∇Ṽ·z < 0 for 0.1 ≤ |z| ≤ 3/4; it is in |z| ≤ 0.1. In the rest of the root edge with ξ ≤ 50 we have |∇Ṽ+z| ≤ 0.02 and |z| > 3/4. Everywhere else (m2) or (m3) shows ∇Ṽ ≠ 0.

(3) *Claim:* each z₀ ∈ ∂S̃ lies in a piece 𝒫 ∈ {D₀, 𝒮_e} such that ∇Ṽ(z₀) points strictly into {g ≤ 0} for each of the defining inequalities g ≤ 0 of 𝒫 that is an equality at z₀.
 – If |z₀| = 3/4, take D₀ (m1). (|z₀| < 3/4 is impossible.)
 – Let z₀ ∈ 𝒮_e with ξ ≥ 50 for some e; take 𝒮_e. If |η| = r_e(ξ) ≥ 3/4, the derivative of |η|−r_e(ξ) along ∇Ṽ is ∂_ηṼ·sgn η − r_e′∂_ξṼ ≤ −0.7+0.1 < 0, since r_e′ ≤ 1/ℓ_s, and |∂_ξṼ| ≤ 2 where r_e′ ≠ 0 (Lemma 2). If ξ is maximal, then ∂_ξṼ < 0 by (m2).
 – Otherwise z₀ lies in some 𝒮_e with ξ < 50, and z₀ is not in the strip of the edge e⁻ that comes into the start v of e (there the coordinate would be ≥ ℓ_{e⁻}−60 ≥ 50). If v = 0: ξ > 0, because |z₀| > 3/4, and |η| = 3/4, where ∂_ηṼ·sgn η ≤ −3/4+0.02 (m1). If v ≠ 0: z₀ ∉ Tr, because Tr is the end of the strip of e⁻. By the last statement of Lemma 1 (2) the segment ξ = 0, |η| ≤ 3/4 lies in the interior of S̃, so ξ > 0, |η| = 3/4, and (m4) applies.
 This proves the claim. Now let Z(0) ∈ S̃ and suppose that Z leaves S̃. Let s₁ be the last time with Z([0,s₁]) ⊂ S̃. Then z₀ = Z(s₁) ∈ ∂S̃, and with the piece 𝒫 of the claim Z(s) ∈ 𝒫 for s ∈ [s₁,s₁+η₀], some η₀ > 0: a contradiction.

(4) By (3) and compactness the solution exists for all positive times and stays in S̃. Ṽ is smooth near S̃ and is a strict Lyapunov function; so all limit points are critical points of Ṽ in S̃, i.e. equal to p̃. ∎

## 6. Conclusion of the proof of Theorem 3

Let a ≥ 1 and let K ≥ 0 be the smallest integer with (3/2)w²ℓ_*2^K ≥ a. Then 2^K ≤ max(1, 2a/((3/2)w²ℓ_*)) ≤ Ca. The sets are S_0,…,S_K, the numbers ε_0,…,ε_K.

**(i)** π^{−1}∫|F|²e^{−|z|²} = (w²/π)∫|F̃|²e^{−w²|z|²} ≤ C2^K ≤ Ca by (4.8).

**(ii)** Let ϱ_k = C₆(1+log L_k)^{1/2} with an absolute C₆ ≥ 1 such that ϱ_k² ≥ log(1/ε_k) = 2log L_k + log(1/c₅). S_k⁺ is contained in the 3-neighbourhood of w·(edges of generation k), which has 2^k connected pieces of length ≤ 2L_k. If C₆ ≥ 6 it is covered by q_k ≤ C2^kL_k discs of radius ϱ_k. So, with 2^kL_k = 2^Kℓ_*(1.2)^{−(K−k)} and L_k = ρ^{−(K−k)}ℓ_*,

Σ_kq_kϱ_k⁴ ≤ C2^Kℓ_*Σ_{n≥0}(1.2)^{−n}(1+log ℓ_*+n log(5/3))² ≤ C2^K ≤ Ca.

**(iii)** The strips 𝒮_e of the 2^K leaf edges are disjoint by (G3) and have area (3/2)ℓ_*. So |S| ≥ w²2^K(3/2)ℓ_* ≥ a. S is connected.

**(iv)** By Lemma 7 and U_f(wz) = w²Ṽ(z): f has no zeros in S; U_f has exactly one critical point p = wp̃ in S, it is a nondegenerate local maximum, |p| ≤ 0.1; and the ascending flow of U_f leads from every point of S to p, i.e. the gradient curve through every point of S∖{p} starts at p. **Theorem 3 is proved**, and with Section 1 also Theorems 2 and 1. ∎

## 7. Consequence for N067, part (b)

**Yes: Theorem 1 answers part (b) as it is posed ("determine the order of decay").** With fact 1, cm − C ≤ −log P⁰{M ≥ m} ≤ Cm, i.e. −log P⁰{M > m} ≍ m; the factor log m in the earlier lower bound e^{−Cm log m} is removed. The answer is on the logarithmic scale: the existence and the value of lim m^{−1}log P⁰{M > m} are not obtained. The same order holds for the area: −log P⁰{|A(p)| ≥ a} ≍ a. In this construction the ascending set contains a tree-like set of thin strips of total area ≥ a and diameter ≍ a^{log(5/3)/log 2} = a^{0.74}; nothing is claimed about the typical shape of large ascending sets.

## 8. Numerical checks (not part of the proofs), sources, disclosures

- `code_blind_A/check_local.py` (output `check_local.txt`): all inequalities of Lemma 1 with the stated constants, Lemma 2 on the wide domains, and (2.1) on edges of length 10⁴ for all pairs of vertex types, on fine grids. All hold; the smallest reserves are 0.31 (item 2, |η| = 3/4, θ = ±π/3: value −0.41 against the required −0.1) and 0.31 (item 3).
- `code_blind_A/check_tree.py` (output `check_tree.txt`): Lemma 3 and the size bounds X_k ≤ 1.57L_k, Y_k ≤ 0.95L_k for K ≤ 11 (8189 edges). Observed minima: 0.64 in (G1) and 0.53 in (G2) against the claimed 0.4; ℓ_s in (G3) against ℓ_s/10. Also Δ₀ ≈ 3600, so w ≈ 0.0026: the constants are absolute but poor. Nothing was optimized.
- `code_blind_A/check_sector.py` (output `check_sector.txt`): the claim in the proof of Lemma 5 for 4000 points z₁ at each type of star; the minimum of the distance is 1.15, as claimed.
- Places where a mistake is easy, for the reader who checks this proof: (α) near a leaf end the slope must be bounded below by an absolute constant, because the lateral error there is only O(e^{−M}); this is why a leaf end is a vertex type with the slope function T. (β) The correction u is small near T only because of the function g of Lemma 5; without it u would be of the size of F̃₀, since the strips are thin compared with 1/w. (γ) The constants in (4.4) and (4.7) must not depend on M and ℓ_s; this uses (G1) and w²Δ₀ ≤ 1. (δ) h may not depend on the branch of T; this holds by the reflection symmetry.
- Imported results: facts 1–6 of the statements file (fact 5 = shift inequality, fact 6 = Šidák's inequality), the Riesz representation theorem, the Cauchy–Pompeiu formula, and the fact that a locally bounded, continuous supremum of subharmonic functions is subharmonic. Hörmander's estimate is proved in Lemma 4. No other theorem is quoted.
- No literature search was made for this task. No file of the target folder other than the statements file was opened.
