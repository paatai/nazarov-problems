Curated by Paata Ivanisvili

# Blind reconstruction, level 1: multipliers and signs for two-sided level sets (Theorems 5, 6, 7)

Task received 22 December 2026, 00:59 PT. Version 1: 22 December 2026, 01:32 PT; final version: 02:01 PT.

Read: `blind_statements_A_twosided.md`, `blind_statements_A.md` (statements only; Theorems 1–3 and Corollary 4 are not used below) and the rules. Nothing else in the folder was opened or listed, the git history was not used, the repository was not searched. Code: `code_blind_A_twosided/`.

## 0. Verdicts

| claim | verdict | proof | what is imported |
|---|---|---|---|
| Theorem 5 | **VALID** | Sections 2–6 | nothing except "midpoint concave and locally bounded ⟹ concave" |
| Theorem 6 | **VALID** | Section 7 | almost everywhere convergence of dyadic martingale transforms (needed already for the definition of T_ε^Iφ), Fatou, dominated convergence |
| Theorem 7 | **VALID** | Section 8 | nothing further |

Corrections: none that changes a claim. Two remarks on the text of the statements.

* In Theorem 5(a) the word "hence" is not fully justified: "for every J there is J′" gives only [w̃]_{A_1(I)} ≤ [w]_{A_1(I)}. Equality is true, because in the construction every J′ also occurs for some J (property (w3) below).
* The finiteness of C^{(2)}_{[−1,1]}(Q) and the theory of viscosity solutions are not needed. All steps are elementary.

## 1. The idea

Fix the weight w and a number C > 0 (Lagrange multiplier for the budget ∫|φ|w). For every dyadic J let U_J(x_1,x_2) be the largest value of ⟨w̃(1{|ψ̃| ≥ 1}−C|φ̃|)⟩ over signs, over φ̃ with mean x_1, ψ̃ = x_2+T_ε̃φ̃, and over all "lazy copies" w̃ of w|_J. This is a function of two variables. With signs the point (x_1,x_2) moves parallel to (1,1) or (1,−1); with |ε| ≤ 1 it moves in the cone |dx_2| ≤ |dx_1|. Theorem 5 follows if the sign functions U_J already satisfy all inequalities for moves in the cone (for the function itself, and for the pair of its children).

A sufficient condition would be convexity of x_2 ↦ U_J(x_1,x_2) on the square |x_1|+|x_2| ≤ 1. In the computations it holds when w is constant on J, but it is **not** inherited by the parent (Section 9), so this route fails. The property that is inherited, and that suffices, is weaker:

> no strictly concave quadratic function touches U_J from above.

Equivalently, U_J satisfies the maximum principle against affine functions. Section 4 proves that the property passes from the children to the parent, Section 5 that it implies the inequalities for the cone.

## 2. Reduction to functions of two variables

**Notation.** For a dyadic interval L with halves L′ (left) and L″ (right), (g,h_L)h_L = Δ_Lg equals ⟨g⟩_{L′}−⟨g⟩_L on L′ and the negative of this number on L″. All data are transported between dyadic intervals by affine maps, so I use [0,1) as the standard interval. For functions a, b on [0,1) let (a|b)(t) = a(2t) for t < ½ and b(2t−1) for t ≥ ½.

w > 0 is a fixed step function on I; for J ∈ 𝒟(I) put M_J = ⟨w⟩_J, c_J = min_J w. J is *terminal* if w is constant on J. The *height* of J is the least k ≥ 0 such that w is constant on every dyadic subinterval of J of length 2^{−k}|J|. Both halves of a non-terminal J have smaller height, and

M_J = ½(M_{J_+}+M_{J_−}), c_J = min(c_{J_+},c_{J_−}).  (2.1)

**Lazy copies.** Define families 𝒲_n(J), n = 0, 1, 2, …, of step functions on [0,1).

* J terminal: 𝒲_n(J) contains only the constant function M_J.
* J not terminal: 𝒲_0(J) = ∅; 𝒲_{n+1}(J) consists of 𝒲_n(J), of all (a|b) with a, b ∈ 𝒲_n(J) ("stay"), and of all (a|b), (b|a) with a ∈ 𝒲_n(J_+), b ∈ 𝒲_n(J_−) ("split").

𝒲(J) = ∪_n 𝒲_n(J). For w̃ ∈ 𝒲(J):

* (w1) w̃ has the same distribution on [0,1) as w has on J (normalized measures);
* (w2) for every dyadic L ⊂ [0,1) there is a dyadic J′ ⊂ J with ⟨w̃⟩_L = M_{J′} and min_L w̃ = c_{J′};
* (w3) for every dyadic J′ ⊂ J there is a dyadic L ⊂ [0,1) with ⟨w̃⟩_L = M_{J′} and min_L w̃ = c_{J′};
* (w4) the copy of w|_J on [0,1) belongs to 𝒲(J).

Proof. (w1): induction on n. If two functions have the distribution of w|_J, so has (a|b); if a, b have the distributions of w|_{J_+}, w|_{J_−}, then (a|b) and (b|a) have the distribution of w|_J. (w2): I show that w̃|_L, transported to [0,1), lies in 𝒲(J′) for some J′ ⊂ J; then (w1) gives the claim. It is enough to treat the halves of [0,1) and to iterate. If J is terminal, the halves of a constant are the same constant. If not, w̃ is of the form (a|b) with a and b in 𝒲(J), 𝒲(J_+) or 𝒲(J_−). (w3): induction on n, for all J at once. If J is terminal or J′ = J, take L = [0,1). Otherwise J′ ⊂ J_+ or J′ ⊂ J_−, and w̃ = (a|b) with a, b ∈ 𝒲_n(J) (use the induction hypothesis for a) or with one entry in 𝒲_n(J_+) and the other in 𝒲_n(J_−) (use it for the entry whose node contains J′). (w4): induction on the height, by splits. ∎

By (w2) and (w3), sup_L ⟨w̃⟩_L/min_L w̃ = sup_{J′⊂J} M_{J′}/c_{J′}; for J = I the A_1 constants of w̃ and w are equal.

**Value functions.** Let 𝓔 = {−1,1} or 𝓔 = [−1,1]. A *strategy over J with start x = (x_1,x_2) ∈ ℝ²* consists of w̃ ∈ 𝒲(J), a step function φ̃ on [0,1) with ⟨φ̃⟩ = x_1 and numbers ε̃_L ∈ 𝓔; put ψ̃ = x_2+T_ε̃φ̃. For C > 0 its payoff is

P = ⟨w̃·(1{|ψ̃| ≥ 1}−C|φ̃|)⟩_{[0,1)}.

U_J(x) and V_J(x) denote the suprema of P over all strategies over J with start x for 𝓔 = {−1,1} and 𝓔 = [−1,1]. Clearly U_J ≤ V_J.

**Proposition 2.1.** U_J = V_J for every step function w > 0, every J ∈ 𝒟(I) and every C > 0.

This is proved in Sections 3–6.

**Proposition 2.1 implies Theorem 5.** Let w, φ, ε, y_0, ψ be as in Theorem 5, x = (⟨φ⟩_I,y_0), a_0 = ⟨|φ|w⟩_I, b_0 = |I|^{−1}w{|ψ| ≥ 1}. Let 𝒜 ⊂ [0,∞)×[0,M_I] be the set of all pairs (a,b) = (⟨|φ̃|w̃⟩, ⟨w̃1{|ψ̃| ≥ 1}⟩) of sign strategies over I with start x. By (w1)–(w3) it is enough to show: for every δ > 0 there is (a,b) ∈ 𝒜 with a < a_0+δ and b > b_0−δ. (Then transport the strategy to I; (c) is obtained with |I|δ in place of δ.)

Suppose that this fails for some δ > 0. If two sign strategies with start x have the data (w_1,φ_1), (w_2,φ_2), then ((w_1|w_2),(φ_1|φ_2)) with the inherited signs and any sign on [0,1) is again a sign strategy over I with start x, because Δ_{[0,1)}(φ_1|φ_2) = 0; its pair is the midpoint of the two pairs. Hence the closure of 𝒜 is convex. It does not meet the open convex set {a < a_0+δ, b > b_0−δ}. Separation gives (μ,ν) ≠ (0,0) with μ, ν ≥ 0 and

νb−μa ≤ ν(b_0−δ)−μ(a_0+δ) for all (a,b) ∈ 𝒜.  (2.2)

(The linear form νb−μa is bounded below on the open quadrant, so μ, ν ≥ 0, and its infimum there is the right side.)

* ν = 0: then a ≥ a_0+δ on 𝒜. But w̃ = w and φ̃ = x_1|L|^{−1}1_L (normalized length), L a dyadic interval on which w = c_I, give a = c_I|x_1| ≤ ⟨|φ|w⟩_I = a_0. Contradiction.
* ν = 1, μ > 0: take C = μ. By (2.2), U_I(x) ≤ b_0−Ca_0−δ(1+C). But (w,φ,ε) is a strategy for V_I with payoff b_0−Ca_0, so U_I(x) < V_I(x), a contradiction.
* ν = 1, μ = 0: b ≤ b_0−δ on 𝒜. Take C > 0 with Ca_0 < δ. Then U_I(x) ≤ b_0−δ < b_0−Ca_0 ≤ V_I(x), a contradiction. ∎

## 3. Elementary properties of the value functions

**Lemma 3.1.** Let F_J = U_J, 𝓔 = {−1,1}, or F_J = V_J, 𝓔 = [−1,1]. Let y = d(1,ε), d ∈ ℝ, ε ∈ 𝓔.
(i) F_J(x) ≥ ½(F_J(x+y)+F_J(x−y)).
(ii) If J is not terminal, F_J(x) ≥ ½(F_{J_+}(x+y)+F_{J_−}(x−y)).
(iii) Let g: ℝ² → ℝ satisfy g(x) ≥ ½(g(x+y)+g(x−y)) for all such y, and suppose
 – if J is terminal: g(x) ≥ H_J(x) := M_J(1{|x_2| ≥ 1}−C|x_1|);
 – if J is not terminal: g(x) ≥ ½(F_{J_+}(x+y)+F_{J_−}(x−y)) for all such y.
Then g ≥ F_J.

Proof. Let a strategy with start x have w̃ = (a|b), φ̃ = (φ_1|φ_2), and put d = ⟨φ_1⟩−x_1 = −(⟨φ_2⟩−x_1), ε = ε̃_{[0,1)}. On the left half ψ̃ = x_2+εd+(transform of φ_1), on the right half ψ̃ = x_2−εd+(transform of φ_2). Hence the payoff is the arithmetic mean of the payoffs of the two strategies on the halves, with starts x+d(1,ε) and x−d(1,ε).  (3.1)
(i), (ii): put nearly optimal strategies on the halves; (a|b) ∈ 𝒲(J) in both cases (the families 𝒲_n increase with n). (iii), J terminal: let φ̃ be constant on the intervals of generation n; induction on n. For n = 0 the payoff is H_J(x) ≤ g(x); the step is (3.1). (iii), J not terminal: I show by induction on n that the payoff of a strategy with w̃ ∈ 𝒲_n(J) and start x is ≤ g(x). For n = 0 there is nothing to prove. If w̃ = (a|b) with a, b ∈ 𝒲_n(J), use (3.1), the induction hypothesis and the first property of g. If w̃ is a split, use (3.1) and the second property (with y replaced by −y if the order is (b|a)). ∎

Put ◊ = {x: |x_1|+|x_2| < 1} (open square), and for f = U_J write M = M_J, c = c_J.

**Lemma 3.2.** The function f = U_J has the following properties.
(A) f is concave on every line parallel to (1,1) or to (1,−1).
(B) f(x_1,x_2) = f(−x_1,x_2) = f(x_1,−x_2).
(C) −Cc|x_1| ≤ f(x) ≤ M−Cc|x_1| for all x, and f(x) = M−Cc|x_1| for x ∉ ◊.
(D) |f(x+s(1,1))−f(x)| ≤ Cc|s| and |f(x+s(1,−1))−f(x)| ≤ Cc|s|; hence |f(x+y)−f(x)| ≤ Cc·max(|y_1|,|y_2|).
(E) If J is not terminal, S_J(x) := sup{½(U_{J_+}(x+y)+U_{J_−}(x−y)): y ∈ ℝ(1,1)∪ℝ(1,−1)} is attained for every x, S_J is continuous and S_J ≤ U_J.

Proof. (C), upper bound: ⟨w̃⟩ = M and ⟨|φ̃|w̃⟩ ≥ c⟨|φ̃|⟩ ≥ c|x_1|. For the rest of (C) take w̃ = the copy of w|_J, nested dyadic intervals [0,1) = L_0 ⊃ L_1 ⊃ … ⊃ L_n, |L_k| = 2^{−k}, with w̃ = c on L_n (n large), and φ̃ = 2^nx_11_{L_n}. Choose ϑ = ±1 with |x_2+ϑx_1| = |x_1|+|x_2| and ε̃_{L_k} = −ϑ for k < n. Since ⟨φ̃⟩_{L_k} = 2^kx_1, Δ_{L_i}φ̃ = 2^ix_1 on L_{i+1} and −2^ix_1 on L_i∖L_{i+1}. So on L_k∖L_{k+1}, k < n,

ψ̃ = x_2−ϑx_1(1+2+…+2^{k−1})+ϑx_12^k = x_2+ϑx_1,

that is |ψ̃| = |x_1|+|x_2| outside L_n. The cost is Cc|x_1|. The payoff is ≥ −Cc|x_1| always, and ≥ M−2^{−n}c−Cc|x_1| if x ∉ ◊. Let n → ∞.
(A): Lemma 3.1(i) is midpoint concavity on these lines; f is locally bounded by (C).
(B): replace (φ̃,ε̃) by (−φ̃,−ε̃), which does not change ψ̃; replace ε̃ by −ε̃ and x_2 by −x_2, which changes the sign of ψ̃.
(D): s ↦ f(x+s(1,±1)) is concave on ℝ and ≥ −Cc|x_1+s|. The slopes of a concave function decrease; comparing with far away points on the right and on the left one gets that all slopes lie in [−Cc,Cc]. Every y is p(1,1)+q(1,−1) with |p|+|q| = max(|y_1|,|y_2|).
(E): by (C) and (D) the expression under the supremum is continuous in y and tends to −∞ as |y| → ∞; the functions of x are equi-Lipschitz. S_J ≤ U_J is Lemma 3.1(ii). ∎

I use the coordinates u = x_1+x_2, v = x_1−x_2. A move parallel to (1,1) changes u and keeps v, a move parallel to (1,−1) changes v and keeps u; |z|² = ½(u²+v²); ◊ = {|u| < 1, |v| < 1}.

## 4. No strict touching from above

**Definition.** Let g be continuous on an open set Ω ⊂ ℝ². A *strict touching* of g in Ω is a system z* ∈ Ω, ℓ affine, ε > 0, r > 0 with B̄(z*,r) ⊂ Ω and

g(z*) = ℓ(z*), g(z) ≤ ℓ(z)−ε|z−z*|² for |z−z*| ≤ r.  (4.1)

**Lemma 4.1 (maximum principle).** Let g have no strict touching in Ω, K ⊂ Ω compact, ℓ_0 affine, g ≤ ℓ_0 on ∂K. Then g ≤ ℓ_0 on K.

Proof. Let μ = max_K(g−ℓ_0) > 0 and choose ε > 0 with ε·max_K|z|² < μ. The function G = g−ℓ_0+ε|z|² has max_K G ≥ μ and G < μ on ∂K, so its maximum is attained at an interior point z* of K. For z ∈ K, |z|²−|z*|² = |z−z*|²+2z*·(z−z*) and therefore g(z) ≤ ℓ(z)−ε|z−z*|² with the affine function ℓ(z) = g(z*)+ℓ_0(z)−ℓ_0(z*)−2εz*·(z−z*). This is a strict touching. ∎

**Lemma 4.2.** Let Ω_0 = ℝ²∖{(0,x_2): |x_2| ≥ 1}. For every J ∈ 𝒟(I) the function U_J has no strict touching in Ω_0.

Proof. Induction on the height of J. Let f = U_J and suppose that (4.1) holds for g = f with some z* ∈ Ω_0.

*Case 1: z* ∉ ◊.* Then z*_1 ≠ 0. By (C) there is a segment {z*+se: |s| ≤ s_0}, e ≠ 0, on which f = M−Cc|x_1| and x_1 has constant sign, so that f is affine there: if |z*_1|+|z*_2| > 1, any direction e; if |z*_1|+|z*_2| = 1 and z*_2 ≠ 0, the direction of the side of ◊; if z* = (±1,0), the direction (1,1), since |±1+s|+|s| ≥ 1. The affine function f−ℓ of s vanishes at s = 0 and is ≤ −εs²|e|² for small |s|. This is impossible.

*Case 2: z* ∈ ◊, and either J is terminal and f(z*) > H_J(z*), or J is not terminal and f(z*) > S_J(z*).* Let H = H_J or H = S_J. H is continuous near z* (H_J = −CM_J|x_1| on ◊). Choose r′ ∈ (0,r) with B(z*,r′) ⊂ ◊ and ℓ−½εr′² ≥ H on B(z*,r′). Let

g = min(f, ℓ−½εr′²) on B(z*,r′), g = f elsewhere.

If z ∈ B(z*,r′) and |z−z*|² > ½r′², then f(z) ≤ ℓ(z)−ε|z−z*|² < ℓ(z)−½εr′², so g = f near z. Hence every point has a neighbourhood in which g = f or g is the minimum of f and an affine function; so g is locally concave, hence concave, on all lines parallel to (1,±1). Moreover g ≥ H everywhere (Lemma 3.2(E); f ≥ H_J is trivial). By Lemma 3.1(iii) for 𝓔 = {−1,1}, g ≥ f. But g(z*) = ℓ(z*)−½εr′² < f(z*). Contradiction.

*Case 3: z* ∈ ◊, J terminal, f(z*) = H_J(z*) = −Cc|z*_1|.* By (C), f(z*+s(0,1)) ≥ −Cc|z*_1| = f(z*) = ℓ(z*) for all s. By (4.1), f(z*+s(0,1)) ≤ ℓ(z*)+λs−εs² for |s| ≤ r, λ the slope of ℓ. So λs ≥ εs² for all |s| ≤ r, which is false for s ≠ 0 with λs ≤ 0.

*Case 4: z* ∈ ◊, J not terminal, f(z*) = S_J(z*).* Write f_± = U_{J_±}. By (E) the supremum S_J(z*) is attained; by the reflection x_2 → −x_2, which preserves f, f_±, ◊ and Ω_0, we may assume that it is attained for some y ∈ ℝ(1,1). In the coordinates (u,v) let z* = (u*,v*) and z*±y = (p_±,v*), ½(p_++p_−) = u*. Put f̄ = f−ℓ, f̄_± = f_±−ℓ. For all real u_+, u_−, v and z = (½(u_++u_−),v) we have S_J(z) ≥ ½(f_+(u_+,v)+f_−(u_−,v)), hence, if |z−z*| ≤ r,

½(f̄_+(u_+,v)+f̄_−(u_−,v)) ≤ f̄(z) ≤ −ε|z−z*|² = −½ε[(½(u_++u_−)−u*)²+(v−v*)²],  (4.2)

and the left side is 0 for (u_+,u_−,v) = (p_+,p_−,v*).

*The line v = v\*.* The function E(u_+,u_−) = f̄_+(u_+,v*)+f̄_−(u_−,v*) is concave on ℝ² by (A), and by (4.2) it has a local maximum, with value 0, at (p_+,p_−). So this maximum is global; therefore f̄_+(·,v*) has its maximum, μ_+, at p_+, and f̄_−(·,v*) has its maximum, μ_−, at p_−; μ_++μ_− = 0. The maximum points are unique: if f̄_+(u,v*) = μ_+ for some u ≠ p_+, then by concavity E(·,p_−) = 0 on the whole segment between p_+ and u, which contradicts (4.2) close to p_+. The same holds for f̄_−.

*Nearby lines.* Since |v*| < 1 and |v| = |x_2| ≥ 1 on the set ℝ²∖Ω_0, we can choose κ ∈ (0,r) such that R_± = [p_±−κ,p_±+κ]×[v*−κ,v*+κ] ⊂ Ω_0. If (u_±,v) ∈ R_±, then |z−z*|² ≤ κ² for the midpoint z, so (4.2) applies. By uniqueness there is θ > 0 such that f̄_+ < μ_+−3θ at the two points (p_+±κ,v*) and f̄_− < μ_−−3θ at the two points (p_−±κ,v*). Put

g_±(v) = max{f̄_±(u,v): |u−p_±| ≤ κ}.

These functions are continuous and g_±(v*) = μ_±. So there is σ ∈ (0,κ] such that for |v−v*| ≤ σ the values of f̄_± on the two lateral sides |u−p_±| = κ are < μ_±−2θ, and g_±(v) > μ_±−θ.

*g_± is convex on [v\*−σ,v\*+σ].* Let v_1 < v_2 be in this interval and let λ be the affine function of v with λ(v_i) = g_±(v_i), i = 1, 2; so λ > μ_±−θ on [v_1,v_2]. On the boundary of the rectangle K = [p_±−κ,p_±+κ]×[v_1,v_2] ⊂ Ω_0 we have f̄_± ≤ λ(v): on the sides v = v_i by the definition of g_±, on the lateral sides because f̄_± < μ_±−2θ < λ. The function f_± = U_{J_±} has no strict touching in Ω_0 by the induction hypothesis, so f̄_± = f_±−ℓ has none, and Lemma 4.1 gives f̄_± ≤ λ on K. Thus g_± ≤ λ on [v_1,v_2].

*Contradiction.* h = g_++g_− is convex on [v*−σ,v*+σ] and h(v*) = 0. But for 0 < |v−v*| ≤ σ, (4.2) at the points where the maxima g_±(v) are attained gives h(v) ≤ −ε(v−v*)² < 0. Hence h(v*) = 0 > ½(h(v*+σ)+h(v*−σ)), which contradicts the convexity. ∎

## 5. The inequalities for the cone

Let K_0 = {d(1,ε): d ∈ ℝ, |ε| ≤ 1} = {y: |y_2| ≤ |y_1|} = {y: u(y)v(y) ≥ 0}, since u(y)v(y) = y_1²−y_2².

**Lemma 5.1.** Let f = U_J and let (f_1,f_2) = (U_J,U_J) or, for non-terminal J, (f_1,f_2) = (U_{J_+},U_{J_−}). Then

f(x) ≥ ½(f_1(x+y)+f_2(x−y)) for all x ∈ ℝ², y ∈ K_0.  (5.1)

Let M_i, c_i be the numbers M, c of the node of f_i. In both cases M = ½(M_1+M_2) and c = min(c_1,c_2). If u(y)v(y) = 0, then (5.1) is Lemma 3.1(i), (ii) for signs; I call this the *axis inequality*.

**Step 1: (5.1) holds if one of the points x, x+y, x−y is not in ◊.**

*(1a) x ∉ ◊.* By (C), ½(f_1(x+y)+f_2(x−y)) ≤ M−½C(c_1|x_1+y_1|+c_2|x_1−y_1|) ≤ M−½Cc(|x_1+y_1|+|x_1−y_1|) ≤ M−Cc|x_1| = f(x).

*(1b) x ∈ ◊ and Z = x+y ∉ ◊* (the case x−y ∉ ◊ is the same after exchanging f_1, f_2 and y, −y). The reflections x_1 → −x_1 and x_2 → −x_2 preserve K_0, ◊ and all functions, so we may assume Z_1, Z_2 ≥ 0; then u(Z) = |Z_1|+|Z_2| ≥ 1. Put

t = ½(1−u(x)) ∈ (0,1), β = x_1+t = ½(1+v(x)) ∈ (0,1), k = u(y) = u(Z)−u(x) ≥ 2t, l = v(y) ≥ 0, δ = y_1−t = ½(k+l)−t ≥ 0,

W = x−y, Z′ = x+t(1,1) = (β,1−β), W′ = x−t(1,1).

Here l ≥ 0 because k > 0 and kl ≥ 0. We have Z_1 = β+δ > 0, so f_1(Z) = M_1−Cc_1(β+δ); and Z′ ∉ ◊, f_1(Z′) = M_1−Cc_1β.

*Case c_1 ≥ c_2.* W′−W = (δ,y_2−t), and |y_2−t| ≤ δ: y_2−t ≤ y_1−t because l ≥ 0, and y_2−t ≥ −(y_1−t) because k ≥ 2t. By (D) for f_2, f_2(W) ≤ f_2(W′)+Cc_2δ. Hence, by the axis inequality for the move t(1,1),

½(f_1(Z)+f_2(W)) ≤ ½(f_1(Z′)+f_2(W′))−½C(c_1−c_2)δ ≤ f(x).

*Case c_1 < c_2, k = 2t.* Now c = c_1, l = 2δ, y = t(1,1)+δ(1,−1), W = W′−δ(1,−1). Let s = min(δ,β) and x′ = x−s(1,−1). By (D), f(x) ≥ f(x′)−Cc_1s. The point x′+t(1,1) = (β−s,1−β+s) has β−s ≥ 0 and u = 1, so it is not in ◊ and f_1 = M_1−Cc_1(β−s) there. The axis inequality at x′ gives

f(x) ≥ −Cc_1s+½(M_1−Cc_1(β−s)+f_2(W′−s(1,−1))) = ½(M_1−Cc_1(β+s)+f_2(W′−s(1,−1))).

If δ ≤ β, then s = δ and the right side is ½(f_1(Z)+f_2(W)). If δ > β, then s = β. The points W′−β(1,−1) and W = W′−δ(1,−1) have v = v(x)−2β = −1 and v = v(x)−2δ < −1, so they are not in ◊; their first coordinates are x_1−t−β = −2t < 0 and −2t−(δ−β) < 0. By (C), f_2(W) = f_2(W′−β(1,−1))−Cc_2(δ−β) ≤ f_2(W′−β(1,−1)). Since β+s = 2β ≤ β+δ, the right side is again ≥ ½(f_1(Z)+f_2(W)).

*Case c_1 < c_2, k > 2t.* Let p = ½k−t > 0, x′ = x−½p(1,1), y′ = y−½p(1,1). Then x′−y′ = W, and Z° = x′+y′ = Z−p(1,1) has u(Z°) = u(x)+k−2p = 1 and first coordinate β+δ−p = β+½l > 0; so Z° ∉ ◊ and f_1(Z°) = f_1(Z)+Cc_1p. Also u(y′) = k−p = ½k+t > 0 and v(y′) = l ≥ 0, so y′ ∈ K_0. The inequality (5.1) holds for (x′,y′): if x′ ∉ ◊ by (1a); if x′ ∈ ◊ by the preceding case, whose only assumptions on Z were u(Z) = 1 and y ∈ K_0. By (D),

f(x) ≥ f(x′)−½Cc_1p ≥ ½(f_1(Z)+Cc_1p+f_2(W))−½Cc_1p = ½(f_1(Z)+f_2(W)).

This proves Step 1.

**Step 2: all points in ◊.** Points are written z_i = (u_i,v_i). On the compact set

𝒟 = {(z_1,z_2): z_1, z_2 ∈ closure of ◊, (u_1−u_2)(v_1−v_2) ≥ 0}

consider the continuous function Ψ(z_1,z_2) = ½(f_1(z_1)+f_2(z_2))−f(½(z_1+z_2)). Suppose that η = max_𝒟Ψ > 0 and let N = {Ψ = η}. By Step 1 and the axis inequality Ψ ≤ 0 if z_1 ∉ ◊ or z_2 ∉ ◊ or (u_1−u_2)(v_1−v_2) = 0. So N is a compact subset of the open set 𝒟° = {z_1, z_2 ∈ ◊, (u_1−u_2)(v_1−v_2) > 0}.

*Choice of the point.* Let (z_1*,z_2*) ∈ N be a point with the largest v_1 among all points of N. Write z_i* = (p_i,q_i), and let (û,v̂) be the midpoint. By (A), f is concave in u on the line v = v̂; let λ be the slope of a supporting line at û: f(u,v̂) ≤ f(û,v̂)+λ(u−û) for all u. Put A_i(u,v) = f_i(u,v)−λu and γ_i = A_i(z_i*), γ = γ_1+γ_2. For (z_1,z_2) ∈ 𝒟 with v_1+v_2 = 2v̂,

2Ψ(z_1,z_2) ≥ A_1(z_1)+A_2(z_2)−2f(û,v̂)+2λû, with equality at (z_1*,z_2*).

Hence, for (z_1,z_2) ∈ 𝒟 with v_1+v_2 = 2v̂:

A_1(z_1)+A_2(z_2) ≤ γ, and equality implies (z_1,z_2) ∈ N.  (5.2)

*The lines v = q_i.* Let Λ_i = {u ∈ ℝ: A_i(u,q_i) ≥ γ_i}. By (A) this is a closed interval, and p_i ∈ Λ_i. Let Z be the set of all (u_1,u_2) ∈ Λ_1×Λ_2 with ((u_1,q_1),(u_2,q_2)) ∈ N. Z is closed and contains (p_1,p_2). It is open in Λ_1×Λ_2: if (u_1,u_2) ∈ Z, then all nearby points of Λ_1×Λ_2 give pairs in 𝒟° with v_1+v_2 = 2v̂ and A_1+A_2 ≥ γ, so (5.2) puts them in N. As Λ_1×Λ_2 is connected, Z = Λ_1×Λ_2. Consequently Λ_1×Λ_2 is compact, and A_i(·,q_i) = γ_i on Λ_i (each value is ≥ γ_i and the sums are ≤ γ). Write Λ_i = [a_i,b_i].

*Nearby lines.* The compact set of all pairs ((u_1,q_1),(u_2,q_2)), u_i ∈ Λ_i, lies in 𝒟°. So there is κ > 0 with R_1×R_2 ⊂ 𝒟°, where R_i = [a_i−κ,b_i+κ]×[q_i−κ,q_i+κ]. Since a_i−κ, b_i+κ ∉ Λ_i, there is θ > 0 with A_i < γ_i−3θ at the points (a_i−κ,q_i), (b_i+κ,q_i). Put g_i(v) = max{A_i(u,v): a_i−κ ≤ u ≤ b_i+κ}; g_i is continuous and g_i(q_i) = γ_i. Choose σ ∈ (0,κ] such that for |v−q_i| ≤ σ we have A_i < γ_i−2θ at (a_i−κ,v), (b_i+κ,v), and g_i(v) > γ_i−θ. Then g_i is convex on [q_i−σ,q_i+σ]; the proof is the same as for g_± in Lemma 4.2, Case 4 (f_i has no strict touching in Ω_0 ⊃ ◊ by Lemma 4.2, and A_i differs from f_i by an affine function).

*Contradiction.* h(τ) = g_1(q_1+τ)+g_2(q_2−τ) is convex on [−σ,σ], h(0) = γ, and h ≤ γ by (5.2), because (q_1+τ)+(q_2−τ) = 2v̂ and R_1×R_2 ⊂ 𝒟. A convex function with an interior maximum is constant, so h(σ) = γ. Hence there are u_1, u_2 with A_1(u_1,q_1+σ)+A_2(u_2,q_2−σ) = γ, and by (5.2) the pair ((u_1,q_1+σ),(u_2,q_2−σ)) belongs to N. Its coordinate v_1 = q_1+σ is larger than q_1. This contradicts the choice of (z_1*,z_2*). So η ≤ 0, and (5.1) is proved. ∎

## 6. End of the proof of Proposition 2.1 and of Theorem 5

I prove V_J ≤ U_J by induction on the height of J. Let g = U_J. By Lemma 5.1 with (f_1,f_2) = (U_J,U_J), g satisfies the first assumption of Lemma 3.1(iii) for 𝓔 = [−1,1]. If J is terminal, g ≥ H_J (constant φ̃). If J is not terminal, then V_{J_±} = U_{J_±} by the induction hypothesis, and Lemma 5.1 with (f_1,f_2) = (U_{J_+},U_{J_−}) is the second assumption. So V_J ≤ g = U_J by Lemma 3.1(iii). With U_J ≤ V_J this proves Proposition 2.1, and Theorem 5 follows by Section 2. ∎

## 7. Theorem 6

**Definition of the transforms.** Let [w]_{A_1(I)} ≤ Q and φ ∈ L¹(I,w). Then w ≥ ⟨w⟩_I/Q > 0 almost everywhere, so φ ∈ L¹(I). T_ε^Iφ is the almost everywhere limit of the partial sums over the generations < n. The limit exists by D. L. Burkholder, Martingale transforms, Ann. Math. Statist. 37 (1966), 1494–1504, Theorem 1 (checked in the source): *if g_n = Σ_{k≤n}v_kd_k is a transform of an L¹-bounded martingale f_n = Σ_{k≤n}d_k, v_k real and 𝒜_{k−1}-measurable, then g converges almost everywhere on the set where sup_k|v_k| < ∞.* Here f_{n+1} = E_nφ on I with normalized Lebesgue measure, sup_n‖f_n‖_1 ≤ ⟨|φ|⟩_I, v_1 = 0, and v_{n+2} = Σε_J1_J over the J of generation n is constant on the intervals of generation n.

**7.1. C^{(2)}_{[−1,1]}(Q) = C^{(2)}_{{−1,1}}(Q).** "≥" is trivial. Let C_1 = C^{(2)}_{{−1,1}}(Q) < ∞ (otherwise there is nothing to prove).

*Step functions.* Let w, φ be step functions, [w]_{A_1(I)} ≤ Q, ε_J ∈ [−1,1]. By homogeneity λ = 1. Theorem 5 with y_0 = 0 gives, for every δ > 0, [w̃]_{A_1(I)} = [w]_{A_1(I)} ≤ Q and

w{|T_ε^Iφ| ≥ 1} ≤ w̃{|T_ε̃^Iφ̃| ≥ 1}+δ ≤ C_1∫_I|φ̃|w̃+δ ≤ C_1(∫_I|φ|w+δ|I|)+δ.

Let δ → 0.

*General w and φ.* Let E_n be the conditional expectation on the dyadic intervals of I of generation n. Then w_n = E_nw is a step function and [w_n]_{A_1(I)} ≤ Q: for J of generation ≤ n, ⟨w_n⟩_J = ⟨w⟩_J and min_Jw_n ≥ ess inf_J w; for smaller J, w_n is constant. Let φ_n = E_nφ; T_ε^Iφ_n is the n-th partial sum of T_ε^Iφ, so T_ε^Iφ_n → T_ε^Iφ almost everywhere. Moreover w_n → w almost everywhere, w_n ≤ Qw almost everywhere, and

∫|φ_n|w_n ≤ ∫(E_n|φ|)w_n = ∫|φ|w_n → ∫|φ|w

by dominated convergence (majorant Q|φ|w). For 0 < λ′ < λ, 1{|T_ε^Iφ| ≥ λ} ≤ liminf 1{|T_ε^Iφ_n| ≥ λ′} almost everywhere, so by Fatou's lemma and the case of step functions

w{|T_ε^Iφ| ≥ λ} ≤ liminf_n w_n{|T_ε^Iφ_n| ≥ λ′} ≤ (C_1/λ′)∫_I|φ|w.

Let λ′ ↑ λ. ∎

**7.2. The line.** For each 𝓔, let N_𝓔(Q) be the supremum of ‖T_ε‖_{L¹(ℝ,w)→L^{1,∞}(ℝ,w)} over [w]_{A_1} ≤ Q and ε_J ∈ 𝓔. I show N_𝓔(Q) = C^{(2)}_𝓔(Q); together with 7.1 this is the second part of Theorem 6. Note that sup_λ λw{|g| > λ} = sup_λ λw{|g| ≥ λ}.

*Large intervals.* Let φ ∈ L¹(ℝ,w), A = ∫_ℝ|φ|w. If J is dyadic with parent Ĵ and sibling J^s, then w(J^s) ≥ |J| ess inf_Ĵ w ≥ |J|⟨w⟩_Ĵ/Q = w(Ĵ)/(2Q), hence w(J) ≤ ρw(Ĵ), ρ = 1−1/(2Q) < 1. Also ⟨|φ|⟩_J ≤ A/(|J| ess inf_J w) ≤ QA/w(J). So for every dyadic J_0

Σ_{J⊋J_0}⟨|φ|⟩_J ≤ (QA/w(J_0))(ρ+ρ²+…) = QAρ/((1−ρ)w(J_0)).  (7.1)

In particular the sum over J ⊋ J_0 in the definition of T_εφ converges absolutely on J_0, and T_εφ is defined almost everywhere.

*N_𝓔 ≤ C^{(2)}_𝓔.* Assume C^{(2)}_𝓔(Q) < ∞. Let ℝ_± be one of the half-lines [0,∞), (−∞,0), and let I_0 ⊂ I_1 ⊂ … be dyadic intervals with union ℝ_±, I_{n+1} the parent of I_n. On I_n, T_εφ = T_ε^{I_n}(φ|_{I_n})+t_n with |t_n| ≤ Σ_{J⊋I_n}⟨|φ|⟩_J → 0 by (7.1), because w(I_n) ≥ ρ^{−n}w(I_0) → ∞. As [w]_{A_1(I_n)} ≤ Q, for sup|t_n| < λ

w({|T_εφ| ≥ λ}∩I_n) ≤ w{x ∈ I_n: |T_ε^{I_n}φ| ≥ λ−sup|t_n|} ≤ C^{(2)}_𝓔(Q)(λ−sup|t_n|)^{−1}∫_{I_n}|φ|w.

Let n → ∞ and add the two half-lines.

*N_𝓔 ≥ C^{(2)}_𝓔.* Let w, φ, ε, λ be admissible data on I. Extend w to ℝ periodically with period |I|. For dyadic J with |J| ≤ |I| the quotient ⟨w⟩_J/ess inf_J w is one of the quotients on I, for larger J it is ⟨w⟩_I/ess inf_I w. So [w]_{A_1} = [w]_{A_1(I)} ≤ Q. Extend φ by 0. For the k-th ancestor J of I, (φ,h_J)h_J = 2^{−k}⟨φ⟩_I on I. Put ε_J = 1 for k = 1, ε_J = −1 for k ≥ 2, and any sign for the other new intervals. Since ½−Σ_{k≥2}2^{−k} = 0, T_εφ = T_ε^Iφ on I. Hence λw{x ∈ ℝ: |T_εφ| ≥ λ} ≥ λw{x ∈ I: |T_ε^Iφ| ≥ λ} with the same norm ∫_ℝ|φ|w = ∫_I|φ|w. ∎

## 8. Theorem 7

Let 𝐁_𝓔 = 𝐁^{(2)}_𝓔. 𝐁_{{−1,1}} ≤ 𝐁_{[−1,1]} is trivial. Fix x_1, x_2, x_4, x_5 with 0 < x_5 ≤ x_4 ≤ Qx_5, and put τ_0 = |x_1|x_5, b(τ) = 𝐁_{{−1,1}}(x_1,x_2,τ,x_4,x_5) for τ > τ_0.

*b is a well defined, continuous, non-decreasing function on (τ_0,∞).* The set of data is not empty: take w = x_5 on I_−, w = 2x_4−x_5 on I_+ (the A_1 constant is x_4/x_5 ≤ Q); let φ = 0 on I_+ and let φ on I_− be a step function with mean 2x_1 and mean of |φ| equal to 2τ/x_5 ≥ 2|x_1|; then ⟨|φ|w⟩_I = τ. Clearly 0 ≤ b ≤ x_4. If two sets of data for τ_1 and τ_2 are put on the two halves of I, the result is a set of data for ½(τ_1+τ_2): ⟨w⟩_I = x_4, min w = x_5, the quotient for J = I is x_4/x_5 ≤ Q, the smaller J are covered by the data on the halves, and (φ,h_I) = 0. So b is midpoint concave, and being bounded it is concave, hence continuous. A concave function that is bounded below on (τ_0,∞) is non-decreasing.

*The inequality.* Let w, φ, ε_J ∈ [−1,1] be data for x = (x_1,…,x_5), x_3 > τ_0, with value R = |I|^{−1}w{|ψ| ≥ 1}. By Theorem 5 with y_0 = x_2 there are, for δ > 0, sign data w̃, φ̃ with [w̃]_{A_1(I)} ≤ Q, ⟨w̃⟩_I = x_4, min w̃ = x_5, ⟨φ̃⟩_I = x_1, τ̃ = ⟨|φ̃|w̃⟩_I ≤ x_3+δ and value ≥ R−δ/|I|. Always τ̃ ≥ τ_0. If τ̃ = τ_0, change φ̃ on one dyadic interval L on which w̃, φ̃, ψ̃ are constant and w̃(L) ≤ δ: if a is the value of φ̃ on L, add ρ on L_+ and −ρ on L_−, where ρ > |a|. The mean stays x_1, the value decreases by at most δ/|I|, and ⟨|φ̃|w̃⟩_I increases by w̃(L)(ρ−|a|)/|I| (as ½(|a+ρ|+|a−ρ|) = ρ), a positive number that is ≤ δ if ρ is close to |a|. So in all cases there are sign data with τ_0 < τ̃ ≤ x_3+2δ and value ≥ R−2δ/|I|, that is, R−2δ/|I| ≤ b(τ̃) ≤ b(x_3+2δ). Let δ → 0: R ≤ b(x_3). ∎

## 9. Special cases and numerical checks

**Q = 1 (constant weight).** Let w = 1, C = 2 and g(x) = x_2²−x_1² in ◊, g(x) = 1−2|x_1| outside ◊. On the line v = const, |v| < 1, linear interpolation between the values 1−2|x_1| at u = ±1 gives U_J ≥ −uv = x_2²−x_1² in ◊ by (A), (C). On the other hand g is continuous; it is concave along every direction (1,ε), |ε| ≤ 1: inside ◊ because ε²−1 ≤ 0, outside because −2|x_1| is concave, and at a point of the side x_1+x_2 = 1, x_1, x_2 ≥ 0, the slope changes from 2εx_2−2x_1 ≥ −2 to −2 (the other sides by symmetry). Also g ≥ 1{|x_2| ≥ 1}−2|x_1|. By Lemma 3.1(iii) V_J ≤ g, so U_J = V_J = g. As g(x_1,0) ≤ 0, the inequality with the constant 2 holds for all step functions φ and |ε_J| ≤ 1, hence for all φ (approximation as in 7.1); and U_J(0,0) ≥ 1−C/2 > 0 for C < 2 by the same interpolation, so no smaller constant is possible, even for signs. Thus C^{(2)}_𝓔(1) = 2 for both 𝓔: the classical constant. This agrees with Theorem 6 and shows that the definitions are not degenerate.

**Trivial ranges.** If |x_1|+|y_0| ≥ 1, Theorem 5 is the explicit construction in Lemma 3.2(C). If all ε_J = 0 and |y_0| < 1, the right side of (c) is −δ and there is nothing to prove.

**The change of the weight cannot be omitted.**

**Proposition 9.1.** Theorem 5 becomes false if one requires w̃ = w. For w = 1 on the left half and w = 2 on the right half of I, x = (¼,−5/12) and C = 5, the payoff of every sign strategy with w̃ = w is ≤ −3/4, but there are data (w,φ,ε) with ⟨φ⟩_I = ¼, y_0 = −5/12, ε_J ∈ [−1,1] and payoff arbitrarily close to −107/144 = −3/4+1/144.

(If (b) and (c) hold for sign data with w̃ = w, then their payoff is at least the payoff of (w,φ,ε) minus (1+C)δ. For small δ this contradicts the gap 1/144.)

Proof. *Constant weight 1, C > 2.* Put s = 1−2/C and define g in the coordinates (u,v) by g = 1−(C/2)|u+v| outside ◊ and in ◊ by

* g = (1−C/2)(u+v)−uv for u, v ≥ 0;
* g = (u+v)/(1+v)−(C/2)(u+v) for −s ≤ v ≤ 0, u ≥ −v;
* g = (1−C/2−Cv/2)(1−C/2+Cu/2) for v ≤ −s, u ≥ s;

and by the symmetries (u,v) → (v,u), (−v,−u), (−u,−v) (reflections of x_2, of x_1, of both). *Claim: U_J ≤ g, with equality outside ◊, and U_J ≥ g in the second region.* The equality outside ◊ is Lemma 3.2(C). In the second region, at fixed v, g is the linear interpolation between the values 0 at u = −v (where x_1 = 0, so U_J ≥ 0) and 1−(C/2)(1+v) at u = 1; so U_J ≥ g by (A). For U_J ≤ g it is enough, by Lemma 3.1(iii) and the symmetries, that g ≥ H_J and that u ↦ g(u,v) is concave for −1 < v ≤ 0 (for |v| ≥ 1 it is 1−(C/2)|u+v|). g ≥ H_J: in the three regions g+(C/2)(u+v) is u(1−v)+v ≥ 0, (u+v)/(1+v) ≥ 0, and in the third region g ≥ 0. Concavity: for u ∈ [−1,0], g = −(1−C/2)(u+v)−uv is linear with slope C/2−1−v ≤ C/2, and C/2 is the slope for u < −1. For u ∈ [0,min(s,−v)], g = 1−(1+v)/(1−u)+(C/2)(u+v) is concave with slope −(1+v)/(1−u)²+C/2, which is C/2−1−v at u = 0. If v ≥ −s, then for u ∈ [−v,1] g is linear with slope 1/(1+v)−C/2; at u = −v the slope changes from C/2−1/(1+v) ≥ 0 to 1/(1+v)−C/2 ≤ 0, because 1+v ≥ 2/C. If v ≤ −s, then for u ∈ [s,1] g is linear with slope (C/2)(1−(C/2)(1+v)), which is also the slope from the left at u = s. For u > 1 the slope is −C/2, which is not larger than the slopes 1/(1+v)−C/2 and (C/2)(1−(C/2)(1+v)) ≥ 0 before u = 1. The values match at all junctions. This proves the claim.

*The example.* C = 5, s = 3/5. For the constant weights 1 and 2 the value functions are U and 2U, U ≤ g. x has the coordinates u = −1/6, v = 2/3. A sign strategy with w̃ = w starts with a split, so its payoff is at most the maximum over k, l ∈ ℝ of

A(k) = ½g(u+k,v)+g(u−k,v), B(l) = ½g(u,v+l)+g(u,v−l).

Both functions are concave. B(½) = ½·(−3/2)+0 = −3/4. At l = ½ the one-sided slopes of B are −5/4+13/10 = 1/20 from the left and −5/4−13/10 from the right, so max B = −3/4. For A: on the line v = 2/3, g = −1−(13/6)u′ for u′ ∈ [0,1], g = −2/3−1/(3(1+u′))−(5/2)u′ for u′ ∈ [−3/5,0] and g = −1/4−(5/12)u′ for u′ ∈ [−1,−3/5]. Hence A(1/3) = ½·(−49/36)−1/12 = −55/72, A′(1/3) = −13/12−4/3+5/2 = 1/12, and A′ = −13/12+5/12 < 0 just after k = 13/30. By concavity max A ≤ −55/72+(1/12)(13/30−1/3) = −34/45 < −3/4.
For the multiplier −3/5 take the split x±y, y = (5/24,−1/8): x+y has u = −1/12, v = 1, x_1 = 11/24, it is not in ◊ and U = 1−55/24 = −31/24; x−y has u = −1/4, v = 1/3, by symmetry it belongs to the second region with (u,v) replaced by (1/3,−1/4), and U ≥ g = 1/9−5/24 = −7/72. Continue with nearly optimal sign strategies on the two halves. The payoff is arbitrarily close to a number ≥ ½(−31/24)−7/72 = −107/144. ∎

**Numerical checks** (`code_blind_A_twosided/check_twosided.py`, `grid.c`; outputs for two seeds in `output_seed1.txt`, `output_seed2.txt`). They are not used in the proofs.

1. Closed form for the constant weight, C ≤ 2 (1−C/2+(C/2)(x_2²−x_1²) in ◊): error 10^{−15}.
2. Inequality (5.1) on 60 random weight trees of height ≤ 4 for each seed, for all lattice moves of the cone, points outside ◊ included: the largest value of right side minus left side is 7·10^{−15} for (f_1,f_2) = (U_J,U_J) and 0 for the children.
3. Independent value iteration with sign moves and with all moves of the cone: the two functions agree exactly on the lattice, and they agree with the envelope computation up to 10^{−11}.
4. No strict touching: for lattice points z* the largest t for which f ≤ ℓ−t|z−z*|² near z*, ℓ(z*) = f(z*), is possible for some affine ℓ (a linear program) was ≤ 0 in all cases.
5. Convexity of x_2 ↦ U_J on ◊ fails. For w with the values 1, 1, 1, 2 on the four quarters and C = 4, U_J exceeds its convex envelope on a line x_1 = const by 6.3·10^{−3}, for the lattice sizes 40, 80, 160, 320; on random trees the defect was up to 7·10^{−2}. For constant weights the defect is 0.
6. Theorem 5 from the definitions: for 180 sets of data with multipliers in [−1,1] (five weights, four values of C, for each seed) explicit functions w̃, φ̃ and signs with 2^{14} cells were built and evaluated through the Haar expansion. Distribution, the set of all pairs (⟨w̃⟩_J, min_J w̃) and the mean of φ̃ agree exactly, and the payoff of the signs was larger than that of the multipliers in all cases, also when the latter was within 0.04 of the optimum.
7. The numbers in Proposition 9.1, in exact arithmetic.

## 10. Literature (searched after version 1 of the proofs was saved, 22 December 2026, 01:48–01:50 PT)

No search result came from a copy of this repository.

* *Without weights* the coincidence of the classes ε_J = ±1 and |ε_J| ≤ 1 for the weak type (1,1) estimate is known: F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg, On weak weighted estimates of the martingale transform and a dyadic shift, Anal. PDE 11 (2018), 2089–2109, in the version arXiv:1612.03958, Section 2.6 and Corollary 2.7 (Section 2 is the case w = 1); A. Reznikov, A. Volberg, The weak type estimates of two different martingale transforms coincide, in: Analysis of Operators on Function Spaces, Trends in Mathematics, Birkhäuser 2019, 259–274 (abstract: "unweighted weak type estimate"; the full text was not available to me). Both proofs use the explicit Bellman function. The first paper stresses that the coincidence is "absolutely not evident", because L^{1,∞} is not a normed space; for the weighted problem (its Section 3) it works with |ε_J| ≤ 1 and does not state a coincidence.
* *With A_1 weights* I found only bounds for the size of the constant: A. K. Lerner, S. Ombrosi, C. Pérez (Math. Res. Lett. 16 (2009), 149–156), A. Osękowski (Weighted inequalities for martingale transforms and stochastic integrals, multipliers in [−1,1]), the lower bounds in arXiv:1612.03958 and arXiv:1711.10578. I found no statement equivalent to Theorems 5, 6 or 7. So they appear to be new; this is the result of a short search, not a proof of novelty.
* The two-dimensional picture (moves parallel to the axes u, v) is that of the zigzag martingales of D. L. Burkholder, Ann. Probab. 12 (1984), 647–702. Continuous functions without strict touching are the "subaffine" functions of F. R. Harvey and H. B. Lawson, Dirichlet duality and the nonlinear Dirichlet problem, arXiv:0710.3991; Lemma 4.1 is their maximum principle, proved here directly. Neither paper is used as a black box.
