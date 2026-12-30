Curated by Paata Ivanisvili

# N027: the constant C(Q) for every given Q > 1 (constructor A)

**Status: 29 December 2026, 22:01 PT.** Everything here is PROVED by hand; not yet checked by a second reader. [A] = `targets/a1-weak-type-exact/constructor_A.md`, [R] = `constructor_A_recursion.md` in the same folder.

## 1. Results

Let d ≥ 1 (the source: d = 1), Q > 1, and let U(a,b,s), 1 ≤ s ≤ Q, be the reduced Bellman function of [A], (1.1): z = (a,b), x = (b−a)/2, y = −(a+b)/2,

V(z,w,m) = sup{ E[ω1_{ψ≥0}]−E[|φ|ω] : Eφ = x, ψ₀ = y, Eω = w, min ω = m } = mU(z,w/m), m ≤ w ≤ Qm.

The constant is C(Q) = inf{c > 0 : U(c,c,Q) = 0} ([A], (1.2)); U(c,c,Q) > 0 for 0 ≤ c < C(Q).

**Theorem 1 (nondegeneracy at the free boundary).** For every Q > 1 and 0 ≤ c ≤ C = C(Q)

U(c,c,Q) ≥ 2^{−d}·Q·(1−(c/C)^{1/2})².  (1)

For d = 1 this gives U(c,c,Q) ≥ (Q/(8C²))(C−c)².

**Corollary 2 (upper bounds from any value).** If 0 < c ≤ C(Q) and U(c,c,Q) ≤ η < 2^{−d}Q, then

c ≤ C(Q) ≤ c/(1−(2^dη/Q)^{1/2})².  (2)

**Corollary 3 (C(Q) by a recursion, with a proved error).** Let W_K^{(K)} be the last function of the recursion with K steps on the sheet, Theorem 5(b) (= [R], Theorem 10(b)), 0 ≤ U(·,Q)−W_K^{(K)} ≤ Q(Q−1)/K, and let C_K be its first zero on the diagonal (sheet, Theorem 5(c)). For every Q > 1 and every K > 2^d(Q−1)

**C_K ≤ C(Q) ≤ C_K/(1−(2^d(Q−1)/K)^{1/2})²**, that is, 0 ≤ 1−(C_K/C(Q))^{1/2} ≤ (2^d(Q−1)/K)^{1/2}.  (3)

So for d = 1 the upper bound is C_K/(1−(2(Q−1)/K)^{1/2})²; both bounds tend to C(Q), and their quotient is 1+O(K^{−1/2}) with explicit constants.

**Corollary 4 (dependence on Q).** For 1 < Q < Q′: C(Q) ≤ C(Q′) ≤ C(Q)/(1−(2^d(Q′−Q)/Q′)^{1/2})² if 2^d(Q′−Q) < Q′. In particular C is continuous.

The proof of Theorem 1 does not use the recursion. The idea: a scaled copy A·U(ν(z−p),s), p = (c₁,c₁), of the function itself satisfies the same main inequality, and it is a barrier in the quadrant {a,b > c₁} if U is small on the diagonal at a point c₀ < c₁.

## 2. Facts that are used

(F1) *(Main inequality.)* Let N = 2^d, λ = 1/N, let z_1, …, z_N lie on one admissible line (direction da·db ≤ 0 for |ε_J| ≤ 1, da·db = 0 for ±1), z = λΣz_i, w = λΣw_i ≤ Qm, m = min m_i, m_i ≤ w_i ≤ Qm_i. Then V(z,w,m) ≥ λΣV(z_i,w_i,m_i).
(F2) *(Least supersolution.)* If F(z,w,m), m ≤ w ≤ Qm, satisfies the main inequality for all splittings of the class and F(z,m,m) ≥ m(1_{y≥0}−|x|), then V ≤ F. (Go down the tree.)
(F3) U(z,s) = s−|x| if min(a,b) ≤ 0; U(z,s) ≥ −|x| always. U is concave in a and in b. U(z,s)/s does not decrease in s.
(F4) D(c) := U(c,c,Q) does not increase in c, D ≥ 0, and D(c) = 0 for c ≥ C(Q).

(F1), (F3): [A], Lemma 1. (F4): lowering y makes {ψ ≥ 0} smaller; D ≥ 0 by (F3).

## 3. Proof of Theorem 1

Write g = U(·,Q), C = C(Q). For c = 0 and c = C the claim (1) is clear, since U(0,0,Q) = Q. Let 0 < c₀ < c₁ < C, δ = D(c₀) > 0, θ = 1−c₀/c₁ ∈ (0,1).

**Step 1: g(a,b) ≤ D(min(a,b)) for a,b ≥ 0.** By symmetry let 0 ≤ a₀ < b₀ and γ = g(a₀,b₀)−D(a₀). Suppose γ > 0. Let 0 < τ < 1, a′ = (1−τ)a₀+τb₀. By concavity on the line a = a₀, g(a₀,a′) ≥ D(a₀)+τγ; by symmetry g(a′,a₀) ≥ D(a₀)+τγ. By concavity on the line b = b₀ and D(b₀) ≥ 0, g(a′,b₀) ≥ (1−τ)(D(a₀)+γ). By concavity on the line a = a′ between b = a₀ and b = b₀,

D(a′) ≥ (1−τ)(D(a₀)+τγ)+τ(1−τ)(D(a₀)+γ) = (1−τ²)D(a₀)+2τ(1−τ)γ.

As D(a′) ≤ D(a₀), we get 2(1−τ)γ ≤ τD(a₀) for all τ, and τ → 0 gives γ ≤ 0, a contradiction.

**Step 2: scaling of φ and ψ.** *Let min(a,b) ≥ c₁. Then for all w, m*

V(z,w,m) ≤ (w/Q)δ−θm|x|,  (4)

*and for every splitting of (z,w,m) as in (F1)*

λΣV(z_i,w_i,m_i) ≤ (w/Q)δ−θm·λΣ|x_i|.  (5)

Take admissible data that start at (z,w,m), with gain A′ = E[ω1_{ψ≥0}] and cost B′ = E[|φ|ω]. Multiply φ and ψ by t = c₀/min(a,b), 0 < t ≤ c₀/c₁. The set {ψ ≥ 0} and the gain do not change, the cost becomes tB′, and the data start at (tz,w,m), where min(ta,tb) = c₀. By (F3) and Step 1

A′−tB′ ≤ V(tz,w,m) = mU(tz,w/m) ≤ (w/Q)g(tz) ≤ (w/Q)δ.

So A′−B′ ≤ (w/Q)δ−(1−t)B′ ≤ (w/Q)δ−θB′. Since ω ≥ m, B′ ≥ m|x|; take the supremum over the data: (4). If the first step of the data is the given splitting, then B′ ≥ λΣm_i|x_i| ≥ m·λΣ|x_i|; the supremum over all continuations gives (5).

**Step 3: the barrier.** Let A = Nδ/Q, ν = θ/A, p = (c₁,c₁), ℛ = {a > c₁, b > c₁} and

L(z,w,m) = A·V(ν(z−p),w,m).

L satisfies the main inequality, because the map z ↦ ν(z−p) keeps mean values and admissible lines, and the inequality is linear in V. By (F3) L(z,m,m) ≥ −Aνm|x| = −θm|x| ≥ −m|x|. On the boundary of ℛ, e.g. z = (c₁,b), b ≥ c₁, the point ν(z−p) has a first coordinate 0, so by (F3) L = A(w−νm|x|) = Aw−θm|x|, and by (4)

L ≥ V on the boundary of ℛ.  (6)

**Step 4: splittings that leave ℛ.** *Let z ∈ ℛ and let at least one z_i in a splitting of (z,w,m) be outside the closure of ℛ. Then*

λΣV(z_i,w_i,m_i) ≤ L(z,w,m).  (7)

By symmetry let z = (a,b), a ≤ b. Put d₀ = a−c₁ > 0, y = b−a ≥ 0 (so x = y/2), s = w/m.
*(a) λΣ|x_i| ≥ e := max(y/2, λd₀−(½−λ)y).* The mean value of the x_i is y/2, so the sum is ≥ y/2. Let z_j be outside and let x_− be the mean of the other x_i; then λΣ|x_i| ≥ λ|x_j|+(1−λ)|x_−| and λx_j+(1−λ)x_− = y/2. If the first coordinate of z_j is < c₁, then the second one is ≥ b (admissible line), so x_j ≥ ½(b−c₁) = ½(d₀+y) and λ|x_j|+(1−λ)|x_−| ≥ λx_j−(1−λ)x_− = 2λx_j−y/2 ≥ λd₀−(½−λ)y. If the second coordinate of z_j is < c₁, then the first one is ≥ a, so x_j ≤ −d₀/2 and λ|x_j|+(1−λ)|x_−| ≥ −λx_j+(1−λ)x_− = y/2−2λx_j ≥ y/2+λd₀.
*(b) Two lower bounds for U.* For 0 ≤ α ≤ β, β > 0,

U(α,β,s) ≥ (1−α/β)(s−β/2), and U(α,β,s) ≥ s(1−α/(2s))(1−β/(2s)) if β ≤ 2s.  (8)

The first one is concavity in α between 0, where U = s−β/2, and β, where U ≥ 0. For the second one: U(2s,0,s) = s−s = 0 and U(2s,2s,s) ≥ 0, so U(2s,β,s) ≥ 0 by concavity in β; now use concavity in α between 0 and 2s.
*(c)* Let ξ = νd₀/s, υ = νy/s, S = ξ+υ > 0. As ν(z−p) = s(ξ,S), (8) gives L(z,w,m) ≥ Aw·Λ, where

Λ = max{ υ/S−υ/2, (1−ξ/2)(1−S/2) } if S ≤ 2, Λ = υ/S−υ/2 if S > 2.

By (5) and (a), and since δ/Q = λA and θ = νA, the left side of (7) is ≤ λAw−νAm·e = Aw[λ−max(υ/2, λξ−(½−λ)υ)]. So we need

Λ ≥ λ−max(υ/2, λξ−(½−λ)υ).  (9)

If υ ≥ λS, then υ/S−υ/2 ≥ λ−υ/2. If υ < λS, put κ = λS−υ > 0; then λξ−(½−λ)υ = κ+υ/2, and we need Λ ≥ λ−κ−υ/2. For S ≥ 1: υ/S−υ/2 = λ−κ/S−υ/2 ≥ λ−κ−υ/2. For S < 1: (1−ξ/2)(1−S/2) = 1−S+υ/2+ξS/4, and λ−κ−υ/2 = λ(1−S)+υ/2; the difference is (1−λ)(1−S)+ξS/4 ≥ 0. This proves (9) and (7).

**Step 5: a supersolution.** Let F = min(V,L) for z ∈ ℛ and F = V for all other z. We check (F2).
*Obstacle.* V(z,m,m) ≥ m(1_{y≥0}−|x|); for z ∈ ℛ we have y < 0, and L(z,m,m) ≥ −m|x| by Step 3.
*Main inequality.* If F(z,w,m) = V(z,w,m), then F(z,w,m) ≥ λΣV(z_i,w_i,m_i) ≥ λΣF(z_i,w_i,m_i). Otherwise z ∈ ℛ and F(z,w,m) = L(z,w,m). If all z_i are in the closure of ℛ, then F(z_i,·) ≤ L(z_i,·) (on the boundary by (6)), and the main inequality for L gives F(z,w,m) ≥ λΣL(z_i,w_i,m_i) ≥ λΣF(z_i,w_i,m_i). If some z_i is outside the closure of ℛ, use (7) and F ≤ V.
So V ≤ F ≤ L for z ∈ ℛ. For w = Qm this is g(z) ≤ A·g(ν(z−p)), z ∈ ℛ. At a = b = c₁+C/ν the right side is A·D(C) = 0. Hence D(c₁+C/ν) = 0 and C ≤ c₁+C/ν, that is

C−c₁ ≤ AC/θ = 2^d(δ/Q)·C·c₁/(c₁−c₀).  (10)

**Step 6: the choice of c₁.** By (10) 2^dδ/Q ≥ (C−c₁)(c₁−c₀)/(Cc₁) = 1+c₀/C−c₁/C−c₀/c₁. Take c₁ = (Cc₀)^{1/2} ∈ (c₀,C): the right side is (1−(c₀/C)^{1/2})². This is (1). For d = 1, 1−(c/C)^{1/2} = (1−c/C)/(1+(c/C)^{1/2}) ≥ (1−c/C)/2 gives the second bound. ∎

## 4. Proofs of the corollaries

**Corollary 2.** By (1), 2^{−d}Q(1−(c/C)^{1/2})² ≤ η, so (c/C)^{1/2} ≥ 1−(2^dη/Q)^{1/2} > 0. (For c > C(Q) the upper bound in (2) is trivial, so only the lower bound needs c ≤ C(Q); that is the case, for example, if U(c,c,Q) > 0.)

**Corollary 3.** Let U_K = W_K^{(K)}, U_K ≤ U(·,Q) ≤ U_K+η, η = Q(Q−1)/K, and C_K = inf{c ≥ 0 : U_K(c,c) ≤ 0}. Since U_K(C,C) ≤ D(C) = 0, we have C_K ≤ C. D is continuous (g is concave in a and in b), and D ≤ U_K+η ≤ η at points c ≥ C_K arbitrarily close to C_K; so D(C_K) ≤ η < Q = D(0), hence C_K > 0. Corollary 2 with c = C_K and η/Q = (Q−1)/K gives (3).

*Number of steps.* [R], Theorem 10(b), is written with K+⌈Q−1⌉ steps, the sheet with K steps. K steps are enough: in 3.2 of [R], with h = 1/K, c = Q(Q−1)h, put k(p) = K (so p_{k(p)} = 0) for p < (Q−1)h. Then (ii) on the diagonal needs c ≥ p(Q−1), which holds; and (iii) is new only for p < q < (Q−1)h, where both sides contain the same function W^h_K, and it is the concavity of W^h_K. Everything else is unchanged.

**The same with a finite table (d = 1, ε_J = ±1).** The scheme of [R], Theorem 15 (K ≥ 10Q), has finitely many values: a lattice of mesh K^{−2} in (a,b) and finitely many slopes. The values are lower bounds of U with error at most η = (2Q²+5)/K. Let C^#_K be the largest lattice point c such that the values at (c′,c′,Q) are > 0 for all lattice points 0 ≤ c′ ≤ c ([R], Corollary 17(b)). Then C^#_K < C(Q), and at c = C^#_K+K^{−2} the value is ≤ 0, so U(c,c,Q) ≤ η. By Corollary 2, for K > 2(2Q²+5)/Q,

C^#_K ≤ C(Q) ≤ (C^#_K+K^{−2})/(1−(2(2Q²+5)/(QK))^{1/2})².  (11)

*So for every given Q > 1 and every ε > 0 finitely many arithmetic operations, whose number is bounded explicitly, give an interval of length < ε that contains C(Q).*

**Corollary 4.** C(Q) ≤ C(Q′) since the class of weights grows. By [R], Theorem 18(b), U_{Q′}(z,Q′) ≤ U_Q(z,Q)+Q′−Q. At z = (c,c), c = C(Q), this is ≤ Q′−Q. Use Corollary 2 for Q′ with η = Q′−Q. Continuity: let Q′ ↓ Q or Q ↑ Q′. ∎

## 5. Numerical test (NUMERICAL, not used in the proofs)

`code_A/check_theorem1.py`, log `code_A/check_theorem1_output.txt`: grid solutions for d = 1, ε_J = ±1, mesh 0.015, Q = 2 (C ≈ 4.56) and Q = 1.2 (C ≈ 2.47). For random c₀, c₁, z, s and random splittings on coordinate lines: (4), (5), (7) and V ≤ L in ℛ hold, with positive smallest margins (3·10⁻⁴ to 2·10⁻²) if U is computed with all levels. With every 4th level (which makes U too large) one of 43695 values in (4) is −8·10⁻⁴; with all levels it is +3·10⁻³. The test covers only the part of the grid with a,b ≤ 6; outside it the grid is not uniform.

| c/C (Q = 2) | 0.5 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|
| U(c,c,Q) on the grid | 0.554 | 0.128 | 0.0434 | 0.0157 |
| lower bound (1) | 0.086 | 0.011 | 0.0026 | 0.00064 |

So the power 2 in (1) is probably not the best one; the constant is not sharp.

## 6. What is not proved

1. No equation for C(Q): (3) and (11) are converging bounds, not a formula. The rate K^{−1/2} comes from the power 2 in (1) and is probably not the true one.
2. No certified decimal value of C(2): the recursion was run only in floating-point arithmetic, and the lattice of [R], Theorem 15, is far too large for a real computation. Corollary 2 turns any rigorous upper bound of one value U(c,c,Q) into an upper bound of C(Q); for this a certified function on a coarse grid is enough.
3. Corollary 3 depends on [R], Theorem 10(b), and (11) on [R], Theorem 15. Theorem 1 and Corollary 2 depend only on (F1)–(F4). Theorem 1 replaces [R], Theorem 16 (constant 1/(16M), M = 1+3·2^d, proof by Theorem 10(a)).

## 7. Text for the sheet

`SHEET_TEXT_A.tex`: a theorem (label `t:const`), a short comment and an outline of the proof in the notation of the sheet, to be placed after Theorem 5 (`t:slope`). Compiled in a copy of the sheet without warnings. Two sentences of the sheet have to be changed then: (i) after Theorem 5, "In (c) no rate of convergence is proved, and the recursion from above gives no upper bound for C^{(d)}(Q)"; (ii) in "What remains open", item (1), "no rate is proved for them, and we have no upper bounds that converge to C(Q)". The new sentences are at the end of the file as comments.
