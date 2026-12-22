Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_B.md` — problem N223, third part

Tuesday 22 December 2026, times in Pacific time. Start 10:10. Statements: `blind_statements_B.md`, md5 62883e23852b6e668631248ab83a59eb.

**What I read.** The statements file; `paper/lattice-lebesgue/main.tex` (version 4, md5 32b089b1e34c60664fe60f42e669b830), called [I] below; the sheet N223 (md5 62ab0aaca5ec3b6d86835e80dccf510f). The hints file was not opened: everything below is level 1. No other file of the target folder was opened. *Disclosure:* I listed the names and sizes of the files in the target folder once, together with opening the rules, before I had read the rule against it.

## Verdict

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem B1 | **VALID** | Section 1. Monotonicity of f is not used; a positive proportion of good translates of TW is enough |
| Theorem B2 | **VALID** | Section 3 |
| Theorem B3 | **VALID** | Section 3 |
| Corollary B7 | **VALID** | Section 3. Connectedness is not used |
| Theorem B4 | **VALID, with Theorem Y′ as a black box** | Section 4. The hypothesis of Y′ is in a file that I was not allowed to open; see there what is needed from Y′ |
| Theorem B5 (a), (b) | **VALID** | Section 5 |
| Corollary B6 | **VALID** | Section 6 |

## 0. Conventions and tools

|·| is the Euclidean norm, on 𝕋^d = ℝ^d/ℤ^d the distance to 0, and ‖·‖ for matrices the operator norm. "For large N" means N ≥ N₀, where N₀ never depends on b (and not on σ₀ in Section 5). C, c > 0 may change from line to line and do not depend on N, b, σ₀. C₀ ∈ (0,1] is the constant in the inequality of McGehee, Pigno and Smith.

**(F1)** ‖R+v‖ = ‖R‖ for v ∈ ℤⁿ. So b ↦ ‖ℤⁿ∩(NV+b)‖ is ℤⁿ-periodic.

**(F2) Cosets** ([I], Lemma 2.3). If A is an integer n×n matrix, det A ≠ 0 and x₀ ∈ ℤⁿ, then ‖R‖ ≥ ‖{m ∈ ℤⁿ : x₀+Am ∈ R}‖ for every finite R ⊂ ℤⁿ.

**(F3) Tree** ([I], Lemma 2.2, with fibres of level 1 and 2). Let n ≥ 2 and let S ⊂ ℤⁿ be finite, κ₁ < κ₂ < … the first coordinates of the points of S, and let g_j be the number of second coordinates of the points of S that begin with κ_j. Then ‖S‖ ≥ C₀ⁿ Σ_j (1/j) Σ_{i ≤ g_j} 1/i. (In the sum of the weights keep only the points whose third, …, n-th coordinates have the place 1.)

**(F4) Unfolding.** For measurable F ⊂ ℝⁿ and λ > 0: ∫_{[0,1)ⁿ} #{m ∈ ℤⁿ : (m−b′)/λ ∈ F} db′ = λⁿ|F|. For measurable F ⊂ ℝⁿ×𝕋^d in the same way ∫_{[0,1)ⁿ×𝕋^d} #{m : ((m−b′)/λ, σ′) ∈ F} db′dσ′ = λⁿ|F|.

**(F5) Same side.** Let E be a subset of X = ℝⁿ or X = ℝⁿ×𝕋^d, z, z′ ∈ X, dist(z,z′) ≤ η < dist(z,∂E). Then z ∈ E if and only if z′ ∈ E. Indeed, the points of a shortest path from z to z′ have distance at most η from z. So the path is a connected set that does not meet ∂E.

**(F6)** Let W have a regular boundary with exponent γ. Then |∂W| = 0, W differs from its interior by a null set, and for fixed N the function b ↦ ‖ℤⁿ∩(NW+b)‖ is measurable. If T ∈ GL_n(ℝ), then ∂(TW) = T(∂W) and (∂TW)_η ⊂ T((∂W)_{‖T⁻¹‖η}); so TW has a regular boundary with the same exponent.

## 1. Proof of Theorem B1

Let λ = N^κ. Since κ(n+γ) < γ, we have λⁿ(λ/N)^γ → 0, and λ/N → 0. Let A be an integer matrix whose entries are nearest to those of (N/λ)T⁻¹. Then

 A = (N/λ)(T⁻¹+E), ‖E‖ ≤ nλ/N,

and det A ≠ 0 for large N. Let b ∈ ℝⁿ and R = ℤⁿ∩(NW+b). For b′ ∈ [0,1)ⁿ put (with the floor in every coordinate)

 x₀ = −⌊Ab′−b⌋ ∈ ℤⁿ, v = Ab′−b+x₀ ∈ [0,1)ⁿ.

For m ∈ ℤⁿ let y = (m−b′)/λ. Then x₀+Am−b = A(m−b′)+v, hence (x₀+Am−b)/N = (T⁻¹+E)y+v/N, and

 (1.1) x₀+Am ∈ R ⟺ y+T(Ey+v/N) ∈ TW, while m ∈ λTW+b′ ⟺ y ∈ TW.

Let D₁ ≥ 1 with TW ⊂ B(0,D₁), and η = C₁λ/N with C₁ = ‖T‖(2nD₁+√n). If |y| ≤ 2D₁, then |T(Ey+v/N)| ≤ η. If |y| > 2D₁ and N is large, then neither y nor y+T(Ey+v/N) is in B(0,D₁), so neither is in TW. By (F5) we get:

 (1.2) *if (m−b′)/λ ∉ (∂TW)_η for all m ∈ ℤⁿ, then {m ∈ ℤⁿ : x₀+Am ∈ R} = ℤⁿ∩(λTW+b′),*

and then ‖R‖ ≥ ‖ℤⁿ∩(λTW+b′)‖ by (F2).

By (F4) and (F6) the set of the b′ ∈ [0,1)ⁿ for which the condition in (1.2) fails has measure at most λⁿ|(∂TW)_η| ≤ Cλⁿ(λ/N)^γ, which tends to 0 as N → ∞. This bound does not depend on b. By hypothesis the set of the b′ ∈ [0,1)ⁿ with ‖ℤⁿ∩(λTW+b′)‖ < f(λ) has measure o(1) as N → ∞, and it does not depend on b either. So there is N₀, independent of b, such that for N ≥ N₀ some b′ lies in neither of the two sets. For this b′ we get ‖R‖ ≥ f(λ) = f(N^κ). ∎

**Remarks.** (1) f need not be monotone. (2) The proof needs only that for all large N the set of the b′ ∈ [0,1)ⁿ with ‖ℤⁿ∩(N·TW+b′)‖ ≥ f(N) has measure at least some fixed p > 0. (3) Consequence: for sets with a regular boundary, (N) is invariant under GL_n(ℝ), and it is equivalent to the bound c lnⁿN for a positive proportion of the translates, for all large N.

## 2. A lemma on typical translates

In this section |·| also denotes the outer measure of sets that are not known to be measurable.

**Lemma A.** Let n ≥ 2, and let V ⊂ ℝⁿ be bounded with |∂V| = 0 and int V ≠ ∅. For y ∈ ℝ let V_y = {x′ ∈ ℝⁿ⁻¹ : (y,x′) ∈ V}, and let r(y) be the supremum of the radii of the balls B ⊂ ℝⁿ⁻¹ with |B∖V_y| = 0 (r(y) = 0 if there are none). Let Y = {y : (int V)_y ≠ ∅}, a bounded nonempty open set, inf Y < u₀ ≤ ∞ and Y₀ = {y ∈ Y : y < u₀}. There is N₁ = N₁(V,u₀) such that for all N ≥ N₁, 0 < δ ≤ 1 with δN ≥ 2√n, and 1 ≤ M ≤ ¼|Y₀|N

 (2.1) |{b ∈ [0,1)ⁿ : ‖ℤⁿ∩(NV+b)‖ < C₀ⁿ ln(|Y₀|N/(8M))·ln(δN/(2√n))}| ≤ (N/M)·|{y ∈ Y₀ : r(y) < δ}|.

*Proof.* Fix N, and let Z be a measurable set that contains {y ∈ Y₀ : r(y) < δ} and has the same measure. As Y₀ is open, it contains finitely many disjoint intervals with total length at least ¾|Y₀|. So for N ≥ N₁ and all b₁ at least ½|Y₀|N integers κ satisfy (κ−b₁)/N ∈ Y₀. By (F4) with n = 1 the mean value over b₁ ∈ [0,1) of the number of the κ ∈ ℤ with (κ−b₁)/N ∈ Z is N|Z|. So the set H of the b₁ ∈ [0,1) for which this number is larger than M has measure at most N|Z|/M.

Write b = (b₁,b″). Since |∂V| = 0, for almost every b no point (k−b)/N, k ∈ ℤⁿ, lies in ∂V. Let b₁ ∈ [0,1)∖H be such that this holds for almost every b″; this is true for almost every b₁ ∈ [0,1)∖H. We show that for this b₁ and almost every b″ the opposite of the inequality in (2.1) holds. As ‖ℤⁿ∩(NV+b)‖ is a measurable function of b, Fubini's theorem then gives (2.1).

Put y_κ = (κ−b₁)/N, and call κ ∈ ℤ *good* if y_κ ∈ Y₀ and r(y_κ) ≥ δ. For every good κ choose a ball B_κ ⊂ ℝⁿ⁻¹ of radius ½δ with |B_κ∖V_{y_κ}| = 0. There are finitely many good κ. So for almost every b″ the following holds: for all good κ and all k′ ∈ ℤⁿ⁻¹, (k′−b″)/N ∈ B_κ implies (k′−b″)/N ∈ V_{y_κ}. Let b″ also have this property, and let S = ℤⁿ∩(NV+b).

(i) If κ is good, then S contains all points (κ,k′) with k′ ∈ ℤⁿ⁻¹∩(NB_κ+b″). The ball NB_κ+b″ has the radius ½δN, so it contains a cube with edges of length δN/√n ≥ 2 parallel to the axes. An interval of length ℓ ≥ 2 contains at least ℓ−1 ≥ ½ℓ integers. So κ is the first coordinate of a point of S, and at least δN/(2√n) integers are second coordinates of points of S that begin with κ.

(ii) If κ is the first coordinate of a point k ∈ S, then (k−b)/N ∈ int V, so y_κ ∈ Y. Hence in the increasing list of the first coordinates of the points of S those with y_κ < u₀ come first, and at most M of these are not good. So the j-th good κ has at most the place j+M. There are at least ½|Y₀|N−M ≥ ¼|Y₀|N good κ.

By (F3), with Σ_{j≤x} 1/(j+M) ≥ ln(x/(M+1)) ≥ ln(x/(2M)) and Σ_{i≤x} 1/i ≥ ln x,

 ‖S‖ ≥ C₀ⁿ Σ_{j ≤ |Y₀|N/4} 1/(j+M) · Σ_{i ≤ δN/(2√n)} 1/i ≥ C₀ⁿ ln(|Y₀|N/(8M))·ln(δN/(2√n)). ∎

## 3. Proofs of Theorems B2 and B3 and of Corollary B7

**3.1. Typical translates, n ≥ 2.** *Let V ⊂ ℝⁿ be bounded, |∂V| = 0 < |V|. Then for every K > 0 typical translates of V satisfy the bound K ln N.* (No rate for |(∂V)_η| is needed.)

*Proof.* V∖int V ⊂ ∂V is a null set, so int V ≠ ∅. We use Lemma A with u₀ = ∞, so Y₀ = Y. For y ∈ Y let g(y) be the supremum of the radii of the balls contained in the nonempty open set (int V)_y. Then 0 < g ≤ r on Y, and g is lower semicontinuous, because a compact ball in (int V)_y stays in the sections of the open set int V over neighbouring points. The sets {y ∈ Y : g(y) < δ} have finite measure and decrease to ∅ as δ → 0. So |{y ∈ Y : r(y) < δ}| → 0. Let 0 < ε ≤ ¼|Y| be so small that C₀ⁿ ln(|Y|/(8ε)) ≥ 2K. Choose δ ∈ (0,1] with |{y ∈ Y : r(y) < δ}| ≤ ε², and M = εN. For large N we have M ≥ 1 and ln(δN/(2√n)) ≥ ½ ln N, and (2.1) gives |{b ∈ [0,1)ⁿ : ‖ℤⁿ∩(NV+b)‖ < K ln N}| ≤ ε. Here ε can be arbitrarily small. ∎

**3.2. Theorem B2.** By (F6) and 3.1 typical translates of W satisfy the bound f(N) = K ln N for every K > 0. Theorem B1 with T = I and κ = γ/(2(n+γ)) gives inf_b ‖ℤⁿ∩(NW+b)‖ ≥ κK ln N for N ≥ N₀(K). As K is arbitrary, the claim follows. ∎

**3.3. Theorem B3.** Let T be the orthogonal matrix that maps x to (u, x·ω), where u is the signed distance of the line through x parallel to ω. Let V = TW; so V_u is the set W∩ℓ_u in the coordinate x·ω. We use Lemma A with n = 2 and u₀ = ∞. If y ∈ Y, then V_y contains a nonempty open set, so it has positive length. If moreover r(y) < ½δ, then no segment I ⊂ ℓ_y of length δ satisfies |I∖W| = 0. Hence |{y ∈ Y : r(y) < ½δ}| ≤ τ_ω(δ).

Let L = ln N, δ = N^(−1/2), c₁ = ½c′2^(−a) and M = max(1, N exp(−c₁L^a)). For large N, M ≤ ¼|Y|N. We apply (2.1) with ½δ in place of δ. The right side is at most exp(c₁L^a)·C′exp(−c′(½L)^a) = C′exp(−c₁L^a) → 0. On the left side ln(|Y|N/(8M)) ≥ min(L, c₁L^a)−C ≥ c₂L^a for large N, because a ≤ 1; and ln(½δN/(2√2)) ≥ ⅓L. So typical translates of V = TW satisfy the bound f(N) = c₃(ln N)^{1+a} with some c₃ > 0. By Theorem B1 ‖ℤ²∩(NW+b)‖ ≥ c₃κ^{1+a}(ln N)^{1+a} for all large N and all b. ∎

**3.4. Corollary B7.** Let T be an orthogonal matrix with the first row ν, and V = TW. V is open, and inf Y = u₋. We use Lemma A with n = 2 and u₀ = u₋+h. Let y = u₋+t ∈ Y₀. A segment contained in V_y with length ℓ is a ball of radius ½ℓ in ℝ. So r(y) < ½δ implies ϱ_ν(t) < δ, and |{y ∈ Y₀ : r(y) < ½δ}| ≤ C′δ^{γ′}. We may assume γ′ ≤ 1. With δ = N^(−1/2) and M = N^{1−γ′/4} the right side of (2.1), for ½δ in place of δ, is at most C′N^{−γ′/4} → 0. On the left side ln(|Y₀|N/(8M)) ≥ ⅕γ′ ln N and ln(½δN/(2√2)) ≥ ⅓ ln N for large N. So typical translates of TW satisfy the bound c ln²N, and Theorem B1 gives (N) for W. If ϱ_ν(t) ≥ ct^A for 0 < t < h, then {t ∈ (0,h) : ϱ_ν(t) < δ} ⊂ (0,(δ/c)^{1/A}), and the hypothesis holds with γ′ = 1/A. ∎

*Remark.* The connectedness of W is not used. (If W is not connected, then ϱ_ν(t) = 0 for sections that are empty, and the hypothesis says that there are few of them.)

## 4. Theorem B4

I was not allowed to read Theorem Y′. What the deduction needs from it is only this:

 (Y) *if TW satisfies the hypothesis, then for some c₁ > 0 typical translates of TW satisfy the bound c₁ ln²N* (N → ∞ through the reals).

This is contained in the statement that TW satisfies (N) with the constant c₁. Given (Y), Theorem B1 with n = 2, this T and f(N) = c₁ ln²N yields ‖ℤ²∩(NW+b)‖ ≥ c₁κ² ln²N for all large N and all b, that is, (N) for W. The regular boundary is needed only for this step. By Remark (2) after Theorem B1 it is enough that (Y) holds for a proportion p > 0 of the translates.

For the two hypotheses in item (x) of the sheet N223 (an arc or a corner, with wrong points of small density), whose conclusion is (N), this gives: *if W has a regular boundary and TW satisfies the hypothesis of (x)(a) or (x)(b) for some T ∈ GL₂(ℝ), then W satisfies (N)*. So the directions of the tangent and of the sides need not be rational.

## 5. Theorem B5

The proof is the one of Theorem B1, with a lattice of almost periods of Θ in place of A and with one more free choice, the class x₀. For h ∈ ℤ^d let ϑ_h = h₁θ₁+…+h_dθ_d; so h·Θk = k·ϑ_h modulo 1.

**5.1. Lemma E (density of the orbit).** *There is C₁ ≥ 1, depending on n, d, s, c₀, such that for all integers K ≥ 1, all x ∈ ℤⁿ, σ₀, σ₁ ∈ 𝕋^d and all ρ ∈ (0,1] with ρ ≥ C₁K^(−1/(s+d)) there is k ∈ x+{0,…,K−1}ⁿ with |Θk+σ₀−σ₁| ≤ √d ρ.*

*Proof.* Let 0 ≤ φ ∈ C_c^∞((−1,1)^d), ∫φ = 1, and g(σ) = Σ_{j∈ℤ^d} φ((σ−σ₁+j)/ρ), a smooth function on 𝕋^d that vanishes where |σ−σ₁| > √d ρ. Its Fourier coefficients are ĝ(h) = ρ^d e(−h·σ₁)φ̂(ρh), so ĝ(0) = ρ^d and |ĝ(h)| ≤ Cρ^d(1+ρ|h|)^(−s−d−1). Let Q = x+{0,…,K−1}ⁿ. For h ≠ 0 the hypothesis gives a coordinate of ϑ_h whose distance to ℤ is at least c₀|h|^(−s)/√n. So the product of n geometric sums Σ_{k∈Q} e(k·ϑ_h) has modulus at most Kⁿ⁻¹√n|h|^s/(2c₀). Hence

 Σ_{k∈Q} g(Θk+σ₀) = Σ_h ĝ(h)e(h·σ₀)Σ_{k∈Q}e(k·ϑ_h) ≥ Kⁿρ^d − CKⁿ⁻¹ρ^d Σ_{h≠0}|h|^s(1+ρ|h|)^(−s−d−1) ≥ Kⁿρ^d(1 − C′K⁻¹ρ^(−s−d)).

(The sum over 0 < |h| ≤ 1/ρ and the sum over |h| > 1/ρ are both at most Cρ^(−s−d).) This is positive if ρ ≥ C₁K^(−1/(s+d)) with C₁^{s+d} > C′. ∎

**5.2. Proposition (transfer).** *Let 𝒰, Θ be as in Theorem B5, 0 < κ < γ/((n+γ)(s+d+1)) and p > 0. There is N_p such that for all real N ≥ N_p, all b ∈ ℝⁿ, σ₀ ∈ 𝕋^d and λ = N^κ: every set G ⊂ [0,1)ⁿ×𝕋^d of outer measure at least p contains a point (b′,σ′) with ‖R(N,b,σ₀)‖ ≥ ‖ℤⁿ∩(λ𝒰^{σ′}+b′)‖.*

*Proof.* Since κ(n/γ+1) < 1/(s+d+1), there is β with nκ/γ < β < 1/(s+d+1)−κ. Let η = N^(−β). Then

 (5.1) λⁿη^γ → 0, (β+κ)(s+d+1) < 1.

Let D₁ = max(D,1) and c₃ = (4nD₁+√n+√d+3√(nd)D₁)⁻¹.

*Almost periods.* Let K₁ = ⌊c₃ηN/λ⌋ and ρ₁ = c₃η/λ. By (5.1) K₁ → ∞ and ρ₁ ≥ C₁K₁^(−1/(s+d)) for large N. By Lemma E there are w_i ∈ ⌊N/λ⌋e_i+{0,…,K₁−1}ⁿ, 1 ≤ i ≤ n, with |Θw_i| ≤ √d ρ₁; e_i is the i-th unit vector. Let A be the matrix with the columns w_i. The columns of A−(N/λ)I have lengths at most 1+√n K₁ ≤ 2√n c₃ηN/λ for large N. So A = (N/λ)(I+E) with ‖E‖ ≤ 2nc₃η, and det A ≠ 0 for large N.

*The class x₀.* Let (b′,σ′) ∈ [0,1)ⁿ×𝕋^d. Let K₃ = ⌊c₃ηN⌋ and ρ₃ = c₃η. By (5.1) ρ₃ ≥ C₁K₃^(−1/(s+d)) for large N. So by Lemma E there is x₀ ∈ ⌈b−Ab′⌉+{0,…,K₃−1}ⁿ with |Θx₀+σ₀−σ′| ≤ √d ρ₃. Then v := x₀−b+Ab′ ∈ [0,K₃)ⁿ, and |v| ≤ √n c₃ηN.

*Comparison.* For m ∈ ℤⁿ let y = (m−b′)/λ. Then x₀+Am−b = A(m−b′)+v, and with

 z = (y, σ′), ζ = ((I+E)y+v/N, Θx₀+σ₀+Σ_j m_jΘw_j)

we have x₀+Am ∈ R(N,b,σ₀) ⟺ ζ ∈ 𝒰, and m ∈ λ𝒰^{σ′}+b′ ⟺ z ∈ 𝒰. If |y| > 2D₁ and N is large, then y and (I+E)y+v/N are not in B(0,D), and neither z nor ζ is in 𝒰. If |y| ≤ 2D₁, then |m| ≤ 2D₁λ+√n ≤ 3D₁λ for large N, and

 |ζ−z| ≤ |Ey|+|v|/N+|Θx₀+σ₀−σ′|+Σ_j|m_j||Θw_j| ≤ c₃η(4nD₁+√n+√d+√n·3D₁·√d) = η.

By (F5): *if ((m−b′)/λ, σ′) ∉ (∂𝒰)_η for all m ∈ ℤⁿ, then {m : x₀+Am ∈ R(N,b,σ₀)} = ℤⁿ∩(λ𝒰^{σ′}+b′)*, and (F2) gives the inequality of the proposition for (b′,σ′).

*Conclusion.* By (F4) the set of the (b′,σ′) ∈ [0,1)ⁿ×𝕋^d for which this condition fails has measure at most λⁿ|(∂𝒰)_η| ≤ Cλⁿη^γ → 0. This does not depend on b, σ₀ and G. For N ≥ N_p the measure is less than p, so G contains a point outside of this set. ∎

**5.3. Proof of Theorem B5(a).** For integers j ≥ 1 let Σ_j be the set of all σ ∈ 𝕋^d with ‖ℤⁿ∩(N𝒰^σ+b)‖ ≥ (1/j)lnⁿN for all real N ≥ j and all b ∈ ℝⁿ. If 𝒰^σ satisfies (N) with some constant c(σ) and some N₀(σ), then σ ∈ Σ_j for all large j. The outer measure is countably subadditive, so some Σ_j has outer measure p > 0. Let G = [0,1)ⁿ×Σ_j. Its outer measure is at least p: if O ⊃ G is measurable, then for almost every b′ the section of O over b′ is measurable and contains Σ_j. Fix κ as in 5.2. If N ≥ N_p and λ = N^κ ≥ j, the proposition gives (b′,σ′) ∈ G with

 ‖R(N,b,σ₀)‖ ≥ ‖ℤⁿ∩(λ𝒰^{σ′}+b′)‖ ≥ (1/j)lnⁿλ = (κⁿ/j)lnⁿN. ∎

**5.4. Proof of Theorem B5(b).** We have |∂𝒰| = 0, so 𝒰 is measurable. If x ∈ ∂(𝒰^σ), then (x,σ) ∈ ∂𝒰. By Fubini's theorem the set Σ of all σ for which |{x : (x,σ) ∈ ∂𝒰}| = 0 and |𝒰^σ| > 0 is measurable, and p := |Σ| > 0, because ∫|𝒰^σ|dσ = |𝒰| > 0. Let K > 0. For σ ∈ Σ the set 𝒰^σ satisfies the hypotheses of 3.1; here n ≥ 2 is used. So for every σ ∈ Σ

 |{b′ ∈ [0,1)ⁿ : ‖ℤⁿ∩(λ𝒰^σ+b′)‖ < K ln λ}| → 0 (λ → ∞).

The norm is a measurable function of (b′,σ), because only finitely many m ∈ ℤⁿ matter. By dominated convergence the set G_λ of all (b′,σ′) ∈ [0,1)ⁿ×Σ with ‖ℤⁿ∩(λ𝒰^{σ′}+b′)‖ ≥ K ln λ has measure at least ½p for all λ ≥ λ_K. The proposition with ½p in place of p and with G = G_λ, λ = N^κ, gives ‖R(N,b,σ₀)‖ ≥ K ln λ = κK ln N for all large N, all b and all σ₀. K is arbitrary. ∎

**Remarks.** (1) In (a) it is enough that for the σ in a set of positive outer measure the bound c(σ)lnⁿN holds for a proportion p(σ) > 0 of the translates of N𝒰^σ, for all large N. (2) For 𝒰 = W×𝕋^d the proposition is Theorem B1 with T = I and a smaller κ. For "s+d+1 = 1" the range of κ would be the one of Theorem B1.

## 6. Corollary B6

Let pr : ℝⁿ×ℝ^d → ℝⁿ×𝕋^d be the projection; it does not increase distances. Let 𝒰 ⊂ ℝⁿ×[0,1)^d be as in the corollary, 𝒰 ⊂ B(0,D)×[0,1)^d, let ∂𝒰 be its boundary in ℝ^{n+d} and ∂_𝕋𝒰 the boundary of pr(𝒰) in ℝⁿ×𝕋^d. "Definable" refers to a polynomially bounded o-minimal expansion of the real field; semialgebraic sets and bounded subanalytic sets are definable in such structures (see [I], Section 6).

(i) *∂_𝕋𝒰 ⊂ pr(F) with F = ∂𝒰 ∪ (cl B(0,D)×∂[0,1]^d).* Let pr(x,σ) ∈ ∂_𝕋𝒰 with σ ∈ [0,1)^d. If σ ∈ (0,1)^d, then pr is a homeomorphism from a neighbourhood of (x,σ) in ℝⁿ×(0,1)^d onto an open set, and it maps the points of 𝒰 there to the points of pr(𝒰); so (x,σ) ∈ ∂𝒰. Otherwise σ ∈ ∂[0,1]^d, and |x| ≤ D.

(ii) *F is definable and has no interior points.* A definable set that is dense in a ball has interior points in this ball, since the closure of a definable set has the same dimension as the set. If a ball were contained in ∂𝒰, then 𝒰 would be dense in it, so 𝒰 would contain a smaller ball, whose points are not in ∂𝒰. The second part of F is clear.

(iii) *|(∂_𝕋𝒰)_η| ≤ Cη for 0 < η ≤ 1.* By [I], Lemma 6.1, after a similarity transformation, at most Cη^(−(n+d−1)) closed cubes of the grid with mesh η meet the bounded set F. So |F_η| ≤ Cη. If a point of ℝⁿ×𝕋^d has distance at most η from pr(f), f ∈ F, then it is pr(f+w) with |w| ≤ η. So (∂_𝕋𝒰)_η ⊂ pr(F_η), and pr does not increase the measure. Hence the condition on the boundary in Theorem B5 holds with the exponent 1.

(iv) *Sections.* 𝒰 contains a ball, so for all σ in a nonempty open subset of (0,1)^d the set 𝒰^σ has interior points. It is bounded and definable, as a section of a definable set (semialgebraic if 𝒰 is). By the known theorem on tame sets 𝒰^σ satisfies (N). So the hypothesis of (a) holds. ∎

## 7. Are the hypotheses needed? Special cases

**7.1. Theorem B1 is false without a condition on ∂W.** Let n = 2, p₁ < p₂ < … primes, Z = ∪_i {k/p_i : k ∈ ℤ²∩[−2p_i,2p_i]², k ∉ p_iℤ²} and W = B(0,1)∪Z. Then ℤ²∩p_iZ = (ℤ²∩[−2p_i,2p_i]²)∖p_iℤ²: if p_iZ contains k = p_ik′/p_j ∈ ℤ² with j ≠ i and k′ ∉ p_jℤ², then p_jk = p_ik′, so p_j divides k′, a contradiction (this construction is in [I], proof of Theorem 1.11). So ℤ²∩p_iW differs from the lattice points of a square in at most 25 points, and ‖ℤ²∩p_iW‖ ≤ (1+ln(4p_i+1))²+25. But Z is countable, so for fixed N and almost every b we have ℤ²∩(NW+b) = ℤ²∩(NB(0,1)+b), and the norm of this set is at least cN^{1/2}(ln N)^{−3/2} for all b (sheet N223, item (xi), without cusps). So typical translates of W satisfy the bound f(N) = N^{1/4}, but ‖ℤ²∩p_iW‖ = O(ln²p_i) is smaller than f(p_i^κ) for every κ > 0 and large i. Here ∂W has positive measure.

**7.2. The condition on Θ in Theorem B5 cannot be dropped.** For θ₁ = … = θ_d = 0, 𝒰 = B(0,1)×[0,½)×𝕋^{d−1} and σ₀ = (¾,0,…,0) the set R(N,b,σ₀) is empty, although 𝒰^σ satisfies (N) for the σ in a set of measure ½.

**7.3. Null sets and thin sets.** If |W| = 0 and W has a regular boundary, then ℤⁿ∩(N·TW+b) = ∅ for almost all b. So typical translates satisfy only bounds with f(N) = 0 for large N, and B1 says nothing. In B2, B3 and B5(b) the positive measure is needed for the same reason.

**7.4. Theorem B3 on a known example.** For W = {0 < x₁ < 1, |x₂| < e^{−1/x₁}} and lines parallel to the x₂-axis τ_ω(δ) = 1/ln(2/δ) for small δ, and the hypothesis fails for every a > 0; by [I], Remark 3.2, the tree sum in this direction is indeed only O(ln N ln ln N). For lines parallel to the x₁-axis τ_ω(δ) ≤ Cδ, and B3 with a = 1 gives (N).

**7.5.** For n = 1 the bound in B5(a) follows directly from the inequality of McGehee, Pigno and Smith as soon as R(N,b,σ₀) has at least N^c points. B2 and B5(b) are false for n = 1 (intervals).

## 8. Extensions (not part of the statements; one reader only)

**8.1. The criterion for sections in measure, all dimensions.** For V ⊂ ℝⁿ and y ∈ ℝ^i let ρ_i(V;y) be the supremum of the radii of the balls in the section V_y ⊂ ℝ^{n−i}, as in [I], Section 3. *Let W ⊂ ℝⁿ have a regular boundary with the exponent γ and interior points. Suppose that for some T ∈ GL_n(ℝ), γ′ ∈ (0,1] and C′ the set U = int(TW) satisfies |{y ∈ ℝ^i : U_y ≠ ∅, ρ_i(U;y) < δ}| ≤ C′δ^{γ′} for 1 ≤ i < n and 0 < δ ≤ 1. Then W satisfies (N) with a constant that depends only on n, γ and γ′.*

*Proof.* Let ε > 0 and δ_l = 2^{−l}. By (F4) in ℝ^i and Chebyshev's inequality the set of the b ∈ [0,1)ⁿ for which more than N^iδ_l^{γ′/2} integer vectors κ ∈ ℤ^i satisfy U_{p_κ} ≠ ∅, ρ_i(U;p_κ) < δ_l, p_κ = (κ−(b₁,…,b_i))/N, has measure at most C′δ_l^{γ′/2}. Choose l₀ = l₀(ε) such that the sum of these numbers over l ≥ l₀ and i < n is less than ε. For all other b the condition (T1) of [I], Theorem 3.1, holds for U with the exponent ½γ′ and a constant C(ε): for δ ≤ δ_{l₀}/2 choose l with δ ≤ δ_l < 2δ, and for larger δ use the trivial bound CN^i. (T2) is clear. So for N ≥ N₀(ε) and these b, ‖ℤⁿ∩(NU+b)‖ ≥ C₀ⁿc(n,½γ′)lnⁿN. For almost every b, ℤⁿ∩(N·TW+b) = ℤⁿ∩(NU+b). So typical translates of TW satisfy this bound, and Theorem B1 completes the proof. ∎

**8.2.** Theorem B1 and Proposition 5.2 also hold for sets that depend on N, if the constants in the condition on the boundary, the size of the sets and ‖T‖, ‖T⁻¹‖ are bounded, and if the lower bounds hold for a proportion p > 0 of the translates at the scale λ = N^κ.

<!-- NEXT -->
