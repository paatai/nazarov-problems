Curated by Paata Ivanisvili

# N027: hostile audit 1 of constructor_A.md (md5 0c3d8e5800be88e3bac03ccf0780caea)

Part of auditor 1: Section 1 (setting, Lemmas 1, 2, reduction (1.2)), Theorem 1, Theorem 3, Theorem 4, Theorem 5 (= Corollary 5 with 8.9, Steps 1–4, Lemmas 3 and 6), Theorem 6 (= Proposition 6). Started 7:47 PM PT, 29 December 2026.

## 1. Verdict

| claim | verdict |
|---|---|
| Section 1, Lemma 1, Lemma 2, (1.2) | VALID |
| Theorem 1 (a)–(d) | VALID |
| Theorem 3 (0) existence, uniqueness, boundedness of r | VALID |
| Theorem 3 (a) formula for U\* (all multipliers) | VALID |
| Theorem 3 (b) C\*(Q) = lim r | VALID |
| Theorem 3 (c) foliation | VALID WITH FIX (one missing line, issue 1) |
| Theorem 4 (a), (b), (c) | VALID |
| Theorem 5: limit d → ∞, strict inequalities for every Q > 1 and every d | VALID |
| Theorem 6: formula for U, description of W_p, inequality (2.4) for g | VALID |
| Theorem 6, last claim "g is the least function with …" | **FALSE AS STATED**, VALID WITH FIX (one condition is missing, issue 2) |

No fatal error. Theorem 6 is not used elsewhere in the text, so issue 2 has no consequences for the other theorems.

## 2. Step table

| step | what I checked | result |
|---|---|---|
| Lemma 1(a) | one multiplier serves all children (Δa, Δb proportional, \|da+db\| ≤ \|da−db\|); A₁ at the new root; groups of 2^dλ_i children | correct |
| Lemma 1(b) | averages over cubes J ⊃ E are c−(c−1)\|E\|/\|J\| ≤ s; E\|φ\|ω = \|x\| exactly; ψ = y+\|x\| off E | correct |
| Lemma 1(c), (d) | midpoint concavity with λ = ½ ∈ 2^{−d}ℕ; monotonicity in m; raising the mean of ω from the leaves upwards (children interpolate between their mean and Q·min) | correct |
| Lemma 1(e), (1.2) | duality in x₃; x₁ = 0 is worst (U even and concave in x at fixed y); (s/Q)U(z,Q) bound; C is attained as a zero | correct |
| Lemma 2 | "U ≤ sḠ" ⇒ V non-increasing in m; children with w_i > Q, also several, minima m_i > 1; Jensen in the strip; converse with λ = ε/W, z₂ → z, w₂ → s′−ε ∈ (1,Q) | correct; (iii) for s = 1 also follows by concavity |
| 4.1 | U₁ is continuous, concave on admissible segments (all interfaces a = 0, b = 2, a = b > 2), obstacle, lower bound | correct |
| 4.2, 4.3 | K₀b ≤ 2; U₁(K₀z)+K₀F = β; line P₀P₁, 1−β = ab/a₁²; range of s; case F+y ≥ 0 | correct |
| 4.4 | v concave on {a ≤ b}; children with min > 1 lie on the diagonal; leaves | correct |
| 4.5 | (4.4); strictness at s = Q by splitting only the weight; the transform U⁰ near K₁; the infimum in K is attained or equals s > Qβ | correct |
| 5.1 | F(m,b) = ∫₀^m dm′/(b−r(m′)) is ∞ at b = r(m)+ because r is Lipschitz; (5.1); r Lipschitz at 1 (slope 2/κ); 1+κu₀ > u₀; bound 8Q² with the numbers m_j | correct |
| 5.2 | (5.2)–(5.4), S(0,b), (I1), (I2) with both starting points, (I3) with Fubini | correct |
| 5.3 | (W1) all slopes, also b ≥ c\*; (W2) both cases; (W3); (W4) all cases a < 2, 2 ≤ a < c\*, a ≥ c\*, b′ ≤ 0, b′ > c\* | correct |
| 5.4 | (i)–(iii) of Lemma 2 for coordinate directions | correct |
| 5.5 | (L1)–(L3), the Claim (both cases), the induction over N parts | correct (own derivation in Section 3) |
| 5.6 | all p, s = 1, s = Q; convexity of b ↦ g(b,b) and S_b ≥ 0; \|ε\| ≤ 1; (b) | correct |
| 5.6(c) | stationary point in t is a minimum | one line missing (issue 1) |
| 5.7 | derivative in t at 0+: (Q−s−(Q−1)(1−β))/Q | correct |
| Section 6, (6.1), comparison | change of variable u = 1−m/Q; the comparison passes from [κ^j,1] to [κ^{j+1},1], for super- and subfunctions | correct |
| Theorem 4(a) | (Q−1)/κ = Q; ∫₀^κϱ = 2Q log Q; formula for I(u), Σκ^n/(n−1/a) ≤ a, (6.3) | correct |
| Theorem 4(b) | Σκ^n/(n(an−1)) ≤ 3/a for a ≥ 2 (the worst case a = 2 gives 4 log 2 = 2.77); order of constants M, ε → C₁…C₅ → Q; C₅ independent of C₁; y ≤ Λ/a ≤ 1; ∫θ = (1−ε)(1−e^{−M}) | correct |
| Theorem 4(c) | equation at u = κ²; the three parts of the integral for u < v₁; R̄(0+) = (1+η)(1+v₁/κ) | correct |
| Corollary 5, monotone in d, limit | pairs of children; (iii) of Lemma 2 for U^∞ with λ = 2^{−j}, first d → ∞, then j → ∞; list of the properties used in 5.5, 5.6 | correct (also used: U^∞ does not decrease in s; true by Lemma 1(d) for every d) |
| Lemma 3 | monotonicity of Ū(z,s)/s; several children with w_i > Q (take the largest p_j); 0 ≤ q ≤ 1 | correct |
| Lemma 6 | the least function H̃_t exists (the family contains H_t and is closed under infima, and all members are ≥ h̃); (i), (ii); (8.12) for e(ζ) = 0; obstacle; t = Q | correct |
| 8.9 Step 1 | h_aa, h_bb ≤ −c\|a−b\| needs b₀ > 2 (k_b > 0 ⟺ r_b > 0); the bump at the diagonal is admissible because XY is concave for dX·dY ≤ 0; long jumps: strict concavity; short jumps: t\*(a₀,·) has its minimum only at r_{a₀} < a₀ | correct; order of constants: supp e, ρ₁ → c(ρ₁), c → ε |
| 8.9 Step 2 | second derivatives for b → ∞; h(ζ₊) ≤ (1−1/c\*)a₊ (also for b₊ < 2 and b₊ ≤ 0) | correct; order a₀, χ → B → ε |
| 8.9 Step 3 | uniform in t with a(t) ≥ min z+ϵ (the diagonal condition of Lemma 6(i) holds with margin A(a₀+ϵ)−A(b)) | correct |
| 8.9 Step 4 | (8.12a); g̃ and X are concave because the minimum equals g^{(d)}, W^{(d)} in a whole strip; (8.12b) in both cases; (α) with the compactness constant c₁, (β) | correct; order a₁, ϵ → c, c₁ → σ |
| Proposition 6 | U(z,·) has slopes in [0,1] and is continuous on [1,Q]; W_p; exchange of sup_D and min_p; minimum at p = g(P₊)/Q | correct; last claim false as stated (issue 2) |

## 3. The three points that decide the validity (own derivation)

**3.1. Jumps over w = Qm (Theorem 3, upper bound).** Let U be the function (2.3), G = U(·,Q)/Q = 1−t(·)/Q. A child with w_i > Q (m = 1) has, by monotonicity in m, at most the value w_iG(z_i). Replace w_i by Q: its value changes by exactly (w_i−Q)G(z_i). So the full inequality with jumps of any size and any number of such children is equivalent to concavity in the strip 1 ≤ s ≤ Q plus "slope of U(z,·) ≥ sup G over the points that can be reached from z". Both sides can be computed. *Right side*, 0 < a ≤ b, line with first coordinate a < c\*: for 0 ≤ b′ ≤ a, t(a,b′) = (a+b′)/2−h(b′,a) has the derivative ½−S(b′,a), and S(b′,a) ≥ ½ ⟺ A(b′) ≤ M(a). So the minimum is at b′ = r(M(a)) (or at b′ = 0 if M(a) ≤ 1), and (I1) gives there t = (a+b′)/2−(a−A(b′))+(a−b′)/2 = A(b′) = M(a) (= a/2 in the other case). Convexity in b′ excludes smaller values for b′ > a and b′ < 0. *Left side:* t = M(a) means a(t) = a, H_t(z) = h(z), so U(z,s) ≤ g(z)−p₀(Q−s) with p₀ = 1−M(a)/Q; by concavity in s all slopes are ≥ p₀. So the two sides are equal at s = Q: this equality is A(a) = 1+κM(a), i.e. equation (2.1). There is no slack; this is where C\*(Q) comes from. For a ≥ c\*: S(b′,a) > ½ for all b′ < c\*, t decreases with limit Q+(a−c\*)(S(c\*,a)−½) ≥ Q, W₀ is linear between c\* and the diagonal; so G ≤ 0 on the line, and p₀ = 0 suffices. For |ε| ≤ 1 one coordinate of z′ is not smaller than the corresponding one of z, and τ̄ is monotone.
Consequence: ∂_sU\*(a,b,Q−) = max_{b′}U\*(a,b′,Q)/Q for 0 < a ≤ b. This is the right (nonlocal) boundary condition on x₄ = Qx₅.

**3.2. Lower bound (5.5).** Suppose h−h\* ≤ E for min(a,b) ≤ a₁; let a = a₁+δ, δ ≤ ℓ₁. (1) The best landing point r_a of the line a is ≤ a−ℓ₁ ≤ a₁, i.e. in the region where h\* is known. Hence τ\*(a) ≤ τ(a)+E = t₁, and on the level p = 1−t₁/Q W\*_p = g\*−pQ on the *whole* lines a₁ and a. (2) On the diagonal only U\*(·,1) ≥ 0 is used: F(β) := H\*(β,β) ≥ β−A(a)−κE. (3) If A(a₁) ≤ M(b), concavity between a₁ and b is enough, because by (I1) the chord from h(a₁,b) to b−A(a₁) has the slope S(a₁,b). (4) If A(a₁) > M(b), (2) is too weak. But concavity in each variable and the symmetry give F′ ≤ 2(F−h\*(a₁,·))/(β−a₁): F cannot grow faster. Going *back* from b₁ (where (2) is sharp) to b this is a lower bound for F(b); the function of the theorem satisfies the equation with equality by (I2). (5) The old error enters with the coefficients (1−θ)+θκ ≤ 1 in (3) and (1−ϱ²)+ϱ²κ ≤ 1 in (4), so it is not amplified; the new error is ≤ (K₁/ℓ₁)δ². N steps give O(1/N) → 0. Order of constants: T < Q → α_T, K₁, ℓ₁ → N. The condition t₁ ≤ Q holds for large N because T < Q. I checked the direction of every inequality; this argument is complete.

**3.3. Strict inequality for every Q > 1 and every d (Theorem 5).** For the class d a jump over w = Qm has probability ϖ = 2^{−d} (jumps with probability jϖ, and several such children, are reduced to this case in the proof of Lemma 3: take the child with the largest p_j; I checked this reduction). So the condition for a supersolution g̃ = Q−(a+b)/2+h̃ is concavity plus h̃(ζ) ≥ ϖh̃(ζ₊)+(1−ϖ)H̃_{t₊}(ζ₋), t₊ = Q−g̃(ζ₊), where H̃_t belongs to h̃. Take h̃ = h−e with a small bump e at z₀ = (a₀,b₀), b₀ > 2.
*Long jumps:* ζ = ϖζ₊+(1−ϖ)ζ₋ with fixed ϖ; the right side is ≤ ϖh(ζ₊)+(1−ϖ)h(ζ₋), and h is strictly concave near z₀ along admissible lines, because h_aa < 0 and h_bb < 0 off the diagonal. For h_bb one needs r_b > 0, i.e. b₀ > 2: for b ≤ 2 (then M(b) = b/2 ≤ 1 ≤ A(a)) h is linear in b, and the argument does not work there (the text does not claim it). So there is a gain c(ρ₁,ϖ) > 0, which tends to 0 for ϖ → 0; this is consistent with U^{(d)} ↑ U\*.
*Short jumps:* ζ₊ is near z₀; but z₀ is not the best landing point of its line (that is r(M(a₀)) < a₀ ≤ b₀, and the minimum of t\*(a₀,·) is unique). So t₊ ≥ τ(a₀)+c, and on this level H_t = h near the support of e; hence e may be subtracted from H_t as well, and the condition becomes concavity of h−e.
This gives U^{(d)} < U\* at z₀. For the constants one has to compare zeros of g^{(d)}(b,b) and g\*(b,b), and near b = c\* the bump argument is not uniform; the text shifts U\* by (σ,σ) for min(a,b) ≥ a₁ and glues in the strip where g^{(d)} < g\* is known. I checked the gluing (g̃ and X coincide with g^{(d)}, W^{(d)}_p in a full neighbourhood of the interface), the compactness constant c₁ in (α), and the case v > c\*. The conclusion C^{(d)}(Q) ≤ c\*−σ is correct.

## 4. Issues

**Issue 1 (to be fixed, small; Theorem 3(c), end of 5.6).** "The minimum in (2.3) is attained where s = Q(1+∂_tH_t)" shows only that the points of the segments are stationary in t. *Add:* "By 5.6 W\*_p ≥ W_p for 0 ≤ p ≤ 1 (for p = 0 by the limit), and W\*_p(z) = sup_s(U\*(z,s)−ps) ≤ W_p(z), because U\* ≤ W_p+ps. So W_p = W\*_p is a supremum of affine functions of p, hence convex in p, and t ↦ H_t(a,b) = W_p−t+(a+b)/2 is convex on [0,Q]. So a stationary point is a minimum, and s(α) := Q(1+∂_tH_t(a,b)), α = a(t), is continuous and does not decrease in α. For fixed 0 < a < b it runs from its value at α = 0 (the edge of the set of Theorem 1) to Q for α → a if a ≤ c\*, and to its value at α = c\* if a > c\*. So the segments fill the set 0 < a < b above the set of Theorem 1, and below t = Q if b > c\*." (Numerically t ↦ H_t is convex, see Section 6.)

**Issue 2 (to be fixed; Theorem 6 = Proposition 6, last claim; also claim 6 of blind_statements_A.md).** The claim "g is the least function with g = Q−|x| for min(a,b) ≤ 0, concave in a and in b, such that (2.4)" is false.
*Counterexample.* Let g = U^{(1)}(·,Q), c\* = C\*(Q), L(a,b) = C₀−(a+b)/4, C₀ = 4Q+c\*, g′ = min(g,L). By Theorem 3 g ≤ g\*, and g\*(a,b) = −(b−a)(S(c\*,b)−½) for c\* ≤ a ≤ b, S(c\*,b) ≥ 1−Q/(b−c\*).
(1) L ≥ g where min(a,b) ≤ c\*: for min(a,b) ≤ 0 since g = Q−|a−b|/2; for 0 < a ≤ c\*, b ≥ c\*+8Q since g ≤ Q−(3/8)(b−c\*); for 0 < a ≤ c\*, b ≤ c\*+8Q since g ≤ Q ≤ L. So g′ has the right values for min(a,b) ≤ 0, it is concave in a and in b, and g′(b,b) = C₀−b/2 < 0 = g(b,b) for b > 2C₀.
(2) (2.4) holds for g′. Let W′_p belong to g′; so W′_p ≤ W_p.
If g′(P) = g(P), put p = g(P₊)/Q ≥ p′ = g′(P₊)/Q ≥ 0; as W_q+qQ does not decrease in q, 2g′(P₊)+W′_{p′}(P₋) ≤ p′Q+[p′Q+W_{p′}(P₋)] ≤ pQ+[pQ+W_p(P₋)] = 2g(P₊)+W_p(P₋) ≤ 2g(P) = 2g′(P).
If g′(P) = L(P) < g(P), then P = (a,b) with a, b > c\* by (1). Let P₊ = (a,b₊) (the other case is symmetric) and g′(P₊) ≥ 0. Since g\*(a,·) < 0 on the line except at the diagonal (proof of (W4), a > c\*), P₊ = (a,a), g(P₊) = 0, so L(P₊) ≥ 0, a ≤ 2C₀, g′(P₊) = 0, p′ = 0. From L(P) < g(P) ≤ 0: a+b > 4C₀, so b > 2C₀ ≥ a. P₋ = (a,2b−a), 2b−a > 2C₀ ≥ c\*+4Q, so S(c\*,2b−a) ≥ ¾ and
W′₀(P₋) ≤ W₀(P₋) = g(P₋) ≤ g\*(P₋) = −2(b−a)(S(c\*,2b−a)−½) ≤ −(b−a)/2 ≤ 2C₀−(a+b)/2 = 2L(P) = 2g′(P).
So g′ has all listed properties, but g′(b,b) < g(b,b) for b > 2C₀. (The gap in the proof in 9.3: the function min_p(W′_p+pQ) = W′₀ is equal to g′ only if g′ ≥ 0 on the ray.)
*Fix.* Add to the list of properties: "and g(b,b) ≥ 0 for b ≥ 2". *Proof of the corrected claim.* g has this property. Let g′ have all properties (if g′ > Q somewhere, W′_p for p > 1 is defined by the same properties). min(g′,g) has them too (the first two lines of (2) work for any two such functions), so let g′ ≤ g ≤ Q. Put Qȳ_p = W′_p+pQ, 0 ≤ p ≤ 1. Then ȳ₀ = g′/Q; ȳ_p is concave in a and in b and does not decrease in p (it is the least function that is concave in a and in b, equal to (Q−|x|)/Q for min(a,b) ≤ 0, ≥ g′/Q, and ≥ p(Q−1)/Q on the ray); W′_p+p ≥ U₁ ≥ 1_{y≥0}−|x| (concavity, first on a = 2, then in the other variable, as in 9.3); (2.4) for g(P₊) > 0 is condition (C) of Lemma 3 with N = 2 on coordinate lines. So the proof of Lemma 3 gives g ≤ Qȳ₀ = g′. ∎

**Issue 3 (cosmetic, one remark to add in Section 1).** The source takes all dyadic A₁ weights and says "finite sums", the text takes step weights, finite trees. *Add:* "The functions do not change for arbitrary weights and arbitrary φ ∈ L¹(ω): by Lemma 1(a) V satisfies the main inequality, by Lemma 1(b) V(z,w,m) ≥ w1_{y≥0}−m|x|; so going down N generations V(z,w,m) ≥ ΣP(J)[ω_J1_{ψ_J≥0}−(min_Jω)|φ_J|] ≥ E[ω1_{ψ_N≥0}]−E|φ|ω for every partial sum ψ_N." With conditional expectations instead of sums the same argument (proof of Lemma 2, conditional essential infima) gives U\* for every discrete filtration; this justifies the words "arbitrary filtrations", which are defined in the text only for finite trees.

**Issue 4 (cosmetic).** (1.2) is stated for x₃ > |x₁|x₅. It also holds for x₃ = |x₁|x₅: for 0 < a ≤ b, K → ∞ and fixed t < Q one gets K|x|+[bracket (2.3) at Kz] → s−a/b+t[(1−s/Q)−κa/b], so inf_K ≤ min{s−a/b, Q(1−a/b)}, which is 𝐁 by Theorem 1(c); and "≥" is trivial. So 𝐁\* and all 𝐁^{(d)} are continuous up to x₃ = |x₁|x₅, and Theorem 5 holds there too (equality for all d).

**Issue 5 (cosmetic).** Tables 9.1, 9.3 and the sentence after 9.1: correct digits are C\*(1.25) = 3.224, C\*(1.5) = 4.363, C\*(2) = 6.766, C\*(4) = 17.906; C\*/(2Q)−log Q = 0.715, 0.600, 0.507 for Q = 8, 16, 32 (Section 6).

**Issue 6 (cosmetic).** Section 6, Corollary 5: to the list of properties of U^∞ add "U^∞ ≤ U\*, and U^∞ does not decrease in s" (both are used in 5.5, 5.6 and are clear).

**Issue 7 (cosmetic, credit).** See Section 8: the upper bound of Theorem 1(a) is also contained in a commented-out lemma of the source file.

## 5. Comparison with the source (TeX file of arXiv:1612.03958, published version Anal. PDE 11 (2018))

* The definitions agree: dyadic martingales on an interval, |ε_J| ≤ 1 (or ±1), "the sum has only unspecified but finite number of terms", all dyadic A₁ weights with [w] ≤ Q, x₅ = inf_I w, 𝐁 = sup |I|⁻¹w{ψ ≥ 0}, the domain Ω, the formula for C(Q). For step weights against all weights see issue 3.
* The published version (2-4) uses m ≤ inf_I ω and "> λ". This is the same function for x₃ > |x₁|x₅: 𝐁 does not increase in x₅ (Lemma 1(d)), and 𝐁(x₂−δ) ≤ 𝐁^{>}(x₂) ≤ 𝐁(x₂) with 𝐁 continuous in x₂.
* Boundary values: x₄ = x₅ is the "first property" in §3.1 of the source; x₃ = |x₁|x₅ agrees with the lemma "sideBC" in the commented part of the file (all three cases compared).

## 6. Numerics (own programs in n027_audit1_code/; nothing here is used in the proofs)

1. **r and C\*(Q)** (formula.py, rcheck.py: two programs, different variables, high-order quadrature, they agree to 9 digits; residual of (2.1) ≤ 10⁻¹¹): C\* = 2.53981763 (Q = 1.1), 3.22429446 (1.25), 4.36344261 (1.5), 6.76625658 (2), 17.9056701 (4), 24.1520089 (5), 44.7116870 (8). A third program (bigQ.c, direct sums) gives the same values for Q = 2, 8, 32 and C\*/(2Q)−log Q = 0.5070, 0.3936, 0.3182, 0.2605 for Q = 32, 100, 300, 1000: consistent with Theorem 4(b).
2. **Own value iteration for finite trees** (trees.py: states (a,b,s) on a grid, only exact splits between grid points by 3D convex hulls, jump over s = Q; no formula of the text enters; all values are lower bounds for U\*). At 180 test points for each run formula − tree value lies between −1·10⁻¹³ and

| Q | mesh | max | mean |
|---|---|---|---|
| 1.5 | 0.1 | 1.4·10⁻² | 2.9·10⁻³ |
| 2 | 0.25 | 4.3·10⁻² | 9.8·10⁻³ |
| 2 | 0.125 | 2.1·10⁻² | 4.8·10⁻³ |
| 5 | 1/3 | 7.1·10⁻² | 1.8·10⁻² |

 The defect is halved with the mesh. Examples, Q = 2, s = 2 (mesh 0.25 / 0.125 / formula): (a,b) = (5,10): −1.3649/−1.3431/−1.3220; (3.75,7.5): −0.6773/−0.6581/−0.6398; (1.25,1.25): 1.0829/1.0883/1.0934.
3. **Explicit finite trees, checked from the definition** (explicit.py: the tree is written out leaf by leaf; means, min ω, A₁ constant at all nodes, multipliers ±1, gain are computed from the leaves; start x₁ = 0):

| Q | start (a,b,s) | leaves | max_J⟨ω⟩_J/min_Jω | \|x₂\|⟨ω1_{ψ≥0}⟩/⟨\|φ\|ω⟩ | C\*(Q) | C(Q), d = 1 (text, 9.3) |
|---|---|---|---|---|---|---|
| 1.5 | (3.6,3.6,1.5) | 27966 | 1.5 | 3.929 | 4.3634 | 3.21 |
| 2 | (5,5,2) | 2082 | 2 | 5.593 | 6.7663 | 4.56 |
| 2 | (6,6,2) | 57248 | 2 | 6.182 | 6.7663 | 4.56 |
| 5 | (18,18,5) | 215181 | 5 | 19.37 | 24.152 | – |

4. **One-step inequality for U\*** (ustar.h, onestep.c: own C implementation, agrees with formula.py to 10 digits). V = mU\*(z,w/m); 2–4 children, probabilities from 10⁻⁶ to 1, |ε| ≤ 1, children up to the largest possible w (85 % of the tests have jumps over s = Q), minima ≥ 1, parents also at s = Q and at a, b up to 1.6C\*. 1.25·10⁵ tests for each Q = 1.02, 1.2, 1.5, 2, 3, 5: worst margin −1.2·10⁻¹⁴ (rounding). t ↦ H_t(a,b) is convex in 2·10⁴ tests for each Q (worst −7·10⁻¹⁵). A directed search (attack.c: random starts, then 700 steps of descent of the margin; non-trivial splits only; Q = 1.2, 1.5, 2, 5) also ends at rounding level (−2·10⁻¹⁴). The "violation" 2.2·10⁻⁴ that the constructor's check_general.py reports for Q = 1.2 at (2.2684, 2.3413) on a coarse grid is a discretization error, as the log says: my value of this margin is +3.4·10⁻⁵ (pt.c). (I1), (I2) hold to 10⁻¹⁵ resp. to the accuracy of differences, S_b > 0 at 4000 random points for Q = 1.2, 2, 5. (In my first run there were defects of 10⁻⁵ for a, b < 0.01; they came from my quadrature near m = 0 and disappeared when I used the exact integrals on [0,1].)
5. **Dyadic cubes in ℝ^d** (dyad.py: as trees.py, but jumps over s = Q only with probability 2^{−d}; lower bounds; Q = 2, mesh 0.125):

| d | 1 | 2 | 3 | 5 | 8 | 12 | 16 | class \*, same mesh | formula |
|---|---|---|---|---|---|---|---|---|---|
| largest grid b with g^{(d)}(b,b) > 0 | 4.375 | 4.75 | 5.0 | 5.625 | 6.25 | 6.375 | 6.375 | 6.5 | 6.766 |
| g^{(d)}(4,4) | 0.0589 | 0.0989 | 0.1427 | 0.2132 | 0.2607 | 0.2741 | 0.2749 | – | – |
| g^{(d)}(5,5) | 0 | 0 | 0.0051 | 0.0588 | 0.1058 | 0.1212 | 0.1222 | 0.1251 | 0.1389 |

 So the values increase with d to those of the class \*. Finer meshes for d = 1 give C(2) > 4.5 and C(1.5) > 3.15, consistent with the constructor's 4.56 and 3.21. On the same mesh (U\*−U^{(d)})(1+b) ≥ 0.019 (d = 1) and ≥ 0.0048 (d = 3) at all grid points with b > 2, 0 < a ≤ b, a < 6.5: consistent with the strict inequality in Theorem 5.
6. **Theorem 1 for d = 1**, Q = 2 (same program): on {s ≤ 1+(Q−1)β} (a, b ≤ 2) the values agree with U₁+s−1 up to 4·10⁻⁴; g(1,1), g(1,2), g(2,2), g(3,3) ≥ 1.205, 0.870, 0.672, 0.297 against M = 1.125, 0.75, 0.5, 0.125: this is (d).
7. **Boundary behaviour (Theorem 9(a); not my part, a check for Section 7)** (dyad_edge.py, d = 1, grid fine near a = 0): at a = 1/16 [ab/4−h(a,b)]/(κa²) = 0.1250, 0.0862, 0.0474, 0.0345, 0.0217, 0.0159 for b = 1, 3/4, 1/2, 3/8, 1/4, 3/16, the same for Q = 2 and Q = 5; q₁(b) = 0.1250, 0.0859, 0.0469, 0.0339, 0.0208, 0.0153; for the class \* it would be b/16 = 0.0625, 0.0469, 0.0313, 0.0234, 0.0156, 0.0117. So the corners at b = 1, 1/2, 1/4 are visible.

## 7. Does Theorem 3 with Theorems 1, 7, 9 answer the task named by the source?

The source (arXiv:1612.03958, §3.2) wants (i) "to solve the corresponding boundary value problem for the Monge–Ampère equation, to find the function 𝐁", (ii) "to find the constant" C(Q). There 𝐁 = 𝐁_Q is the function for *dyadic* martingales on an interval. (Theorems 7 and 9 are the part of auditor 2; what follows assumes that they are correct.)

* **Not solved: (ii).** For the source C(Q) is not known for a single Q > 1. Known are 2Q < C(Q) < C\*(Q), the behaviour for Q → 1 and the leading term for Q → ∞. Theorem 1 does not help here: the constant is decided at points with x₄ = Qx₅ and small x₃/(|x₂|x₅), far from the set {x₄ ≤ x₅(1+(Q−1)β)}, and there Theorem 1 gives only C(Q) ≥ 2Q. Theorem 9 says nothing about C(Q).
* **(i) is not solved in the positive sense.** 𝐁_Q is known on the set of Theorem 1 (and to second order on a boundary piece), not on the rest of Ω.
* **(i) has a negative answer in two precise senses.** The programme taken literally (differential form of the main inequality, homogeneous Monge–Ampère equation, boundary data) produces U^{loc}, which is not 𝐁_Q for any Q > 1 (Theorem 7); and 𝐁_Q is not given by finitely many formulas of an o-minimal structure for any Q > 1 (Theorem 9). This fits the remark of the authors that they could not find a candidate, and it is the strongest reason to regard the question for a closed formula of 𝐁_Q as settled (negatively). It does not exclude an infinite, recursive description of 𝐁_Q, which would still be an answer; Proposition 6 is a reduction, not such a description.
* **Theorem 3 is a complete answer to a different, natural question:** the same extremal problem for arbitrary filtrations. There the programme of the source is carried out in full: U\* is affine on explicit segments in the planes b = const (homogeneous Monge–Ampère equation in (a,s)), with the unweighted function at x₄ = x₅ and the *nonlocal* condition ∂_sU\*(a,b,Q) = max_{b′}U\*(a,b′,Q)/Q at x₄ = Qx₅, and the constant is C\*(Q) = lim r. But 𝐁\* ≠ 𝐁_Q for every Q > 1, and the constants differ already in the main terms (2 against 4/(8−e) = 0.757 for Q → ∞; (Q−1)log against (Q−1)²log² for Q → 1). In the unweighted problem both functions coincide, so before this work one could have hoped that 𝐁\* = 𝐁_Q; Theorem 5 shows that this is not so. As an explicit supersolution 𝐁\* bounds 𝐁_Q for every Q; for large Q its constant 2Q log Q is larger than the constant (0.757…+o(1))Q log Q of the second supersolution on the sheet.

**Recommendation.** Status "partial"; not "solved". A fair one-line description: *the problem is solved completely for arbitrary filtrations (equivalently, dimension-free); for dyadic intervals the exact function is known on a part of the domain and has no finite formula (Theorem 9), and the exact C(Q) is open.*

## 8. Novelty and credit

* Two web queries (29 December, 8:22 PM PT). Found: A. Osękowski, *Weighted inequalities for martingale transforms and stochastic integrals* (c[w]_{A₁}(1+log[w]_{A₁}), no sharp constants); *Weighted weak-type inequality for martingales* (2017; bounded X, A_p weights); EJP 31 (2026), paper 195 (sharp weak-type maximal inequality, no weights); N. Osipov, arXiv:2309.04874 (Bellman functions for regular filtrations, L^p, no weights); P. Ivanisvili, A. Volberg, arXiv:1711.10578 (lower bound of order Q log Q). I found no exact weighted weak-type function and no exact constant for A₁ weights, neither for dyadic nor for general filtrations. So Theorems 3, 4, 5 seem to be new.
* Credit to be added (issue 7, cosmetic): the TeX file of arXiv:1612.03958 contains, commented out, not only the values on x₃ = |x₁|x₅ (label sideBC; the constructor says this) but also a lemma with proof (label sup_sol1) that x₄−(x₃+x₂x₅)²/(x₅(x₂²−x₁²)) = x₄−x₅(1−β) is a supersolution. This is the upper bound in Theorem 1(a). New in Theorem 1 are the exact set of equality in (a), and (b), (d).
* The reduction to V(x,y,w,m), the functions min{w,·} and the infimum over the scaling are Burkholder's method, as the sheet says.

## 9. What was not checked
Theorems 2, 7, 8, 9 (part of auditor 2), except: Section 7, Steps 1–3 (C(Q) > 2Q for every Q > 1), read once and correct; the numbers in Section 6, item 7. The constructor's programs were read only in part and not used. The search in Section 8 is short. Working notes with times: n027_audit1_code/working_notes.md.
