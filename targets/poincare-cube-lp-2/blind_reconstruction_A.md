Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — L^p Poincaré-type inequalities on the discrete cube, 1 ≤ p ≤ 4/3 (N207)

Source of the statements: `blind_statements_A.md` (md5 3397a329814fe71bb901bf69c14d6036). Nothing else of the target, of the sheet or of the papers was opened. Start 21 December 2026, 23:25 PT.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 | VALID, complete proof in Section 1 |
| Theorem 2 | work in progress (Section 3) |
| Theorem 3 and its consequences | VALID given Theorems 1 and 2, complete derivation in Section 2 |

Notation: κ = √(π/2); w_A Walsh functions; ĝ_A = E g w_A; T_j g = D_jΔ^{-1}(g − E g) = Σ_{A∋j} |A|^{-1} ĝ_A w_A.

## 1. Theorem 1

**Step 1 (kernel).** For s ∈ [−1,1] let E_s be the expectation for ξ ∈ {−1,1}^n with independent coordinates of mean s. For j ∈ A, E_s[(ξ_j − s) w_A(ξ)] = (1 − s²)s^{|A|−1}, and for j ∉ A it is 0. Since ∫_0^1 s^{|A|−1}ds = 1/|A|, for every g and every a ∈ ℝ^n

  ⟨a, Tg(𝟏)⟩ = ∫_0^1 E_s[⟨a, ξ − s𝟏⟩ g(ξ)] ds/(1 − s²).  (1.1)

The translations g ↦ g(x·) commute with all D_j, so the same holds at every point x with g replaced by g(x·). Hence max_x|Tg(x)| ≤ max|g| · sup_{|a|=1} M(a), where

  M(a) := ∫_0^1 E_s|⟨a, ξ − s𝟏⟩| ds/(1 − s²) = ½∫_{−1}^1 E_s|⟨a, ξ − s𝟏⟩| ds/(1 − s²)

(the integrand is even in s, and it is bounded by Σ|a_j|, because E_s|ξ_j − s| = 1 − s²). So Theorem 1 follows from

**Proposition A.** M(a) ≤ κ|a| for all n and all a ∈ ℝ^n.

**Step 2 (a_j ≥ 0 for all j).** Put s = cos θ, δ_j = (ξ_j − cos θ)/sin θ. With x = tan(θ/2), δ_j = x with probability 1/(1+x²) and δ_j = −1/x with probability x²/(1+x²). As ds/(1−s²) = dθ/sin θ, M(a) = ½∫_0^π E|Σa_jδ_j| dθ. From E|X| = (2/π)∫_0^∞ (1 − Re E e^{iλX}) dλ/λ²,

  M(a) = ∫_0^∞ (1 − Φ(λ)) dλ/λ², Φ(λ) = (1/π)∫_0^π Re ∏_jφ(λa_j; tan(θ/2)) dθ, φ(u;x) = (e^{iux} + x²e^{−iu/x})/(1 + x²).

Replacing x by −x conjugates φ, so Φ(λ) = ∫_ℝ ∏_jφ(λa_j;x) dx/(π(1+x²)). For u ≥ 0 the function z ↦ φ(u;z) is analytic in the upper half-plane: at z = i the numerator vanishes, and |e^{iuz}| ≤ 1, |e^{−iu/z}| ≤ 1 there. It is bounded there and continuous up to the real line except at z = 0, where it is bounded and tends to 1 (|z²e^{−iu/z}| ≤ |z|²). Hence the Poisson integral at z = i gives Φ(λ) = ∏_jφ(λa_j; i). With N(z) = e^{iuz} + z²e^{−iu/z},
φ(u;i) = N′(i)/(2i) = (iue^{−u} + 2ie^{−u} + i²·iu·i^{−2}e^{−u})/(2i) = (1+u)e^{−u}. So

  M(a) = ∫_0^∞ (1 − ∏_j(1 + λa_j)e^{−λa_j}) dλ/λ²  (a_j ≥ 0).  (1.2)

For u ≥ 0, log(1+u) − u + u²/2 has derivative u²/(1+u) ≥ 0, so (1+u)e^{−u} ≥ e^{−u²/2}, and M(a) ≤ ∫_0^∞(1 − e^{−λ²|a|²/2}) dλ/λ² = κ|a|.

**Step 3 (a Fourier series with nonnegative coefficients).** For A ∈ ℝ let c_A(s) = E_s e^{iA(ξ_1−s)} = (cos A + i s sin A)e^{−isA}, s ∈ [−1,1]. Then c_A(±1) = 1, and

  c_A(s) = Σ_{k∈ℤ} w_k(A) e^{iπk(1−s)}, w_k(A) = sin²A/(πk − A)² ≥ 0, Σ_kw_k(A) = 1  (1.3)

(if A = πm: w_k(A) = 1 for k = m and 0 otherwise). Indeed, with y = πk − A, ½∫_{−1}^1 c_A(s)e^{iπks}ds = cos A·(sin y)/y + sin A·((cos y)/y − (sin y)/y²) = sin(A+y)/y − sin A sin y/y² = (−1)^k sin²A/y², because sin(A+y) = sin πk = 0 and sin y = −(−1)^k sin A. The 2-periodic extension of c_A is continuous and piecewise smooth, so the series converges absolutely; s = 1 gives the sum of the weights.

So c_A(s) = E e^{iπκ_A(1−s)} for an integer random variable κ_A with P(κ_A = k) = w_k(A). Note that κ_{−A} has the law of −κ_A.

For A ∈ ℝ^n let S(A) = ∫_{−1}^1 (1 − Re ∏_jc_{A_j}(s)) ds/(1−s²). By the formula for E|X| used above, M(a) = (1/π)∫_0^∞ S(λa) dλ/λ². Let X = Σ_jκ_{A_j} with independent summands. By (1.3), S(A) = E L(|X|) with

  L(k) = ∫_{−1}^1 (1 − cos πk(1−s)) ds/(1−s²) = ∫_0^{2πk}(1 − cos t)dt/t  (k = 0, 1, 2, …)

(cos πk(1−s) = (−1)^k cos πks is even in s; use 1/(1−s²) = ½(1/(1−s) + 1/(1+s))). So L is increasing.

**Step 4 (change of signs).** *Claim: S(A) ≤ S(|A|), where |A| = (|A_j|)_j.* Let 𝒞 be the set of all mixtures of uniform distributions on integer intervals {α, α+1, …, β} with α + β ≥ 0.

(a) If X has a law in 𝒞, then P(X = k) ≥ P(X = −k) for k ≥ 1. For one interval: if −k ∈ [α,β], then β ≥ −α ≥ k and k > −k ≥ α, so k ∈ [α,β].

(b) 𝒞 is closed under convolution. The convolution of the uniform laws on [α,β] and [α′,β′] is symmetric about (α+β+α′+β′)/2 and unimodal, so its superlevel sets are integer intervals [α″,β″] with α″ + β″ = α+β+α′+β′ ≥ 0, and it is a mixture of the uniform laws on them.

(c) For A ≥ 0 the law of κ_A is in 𝒞. If A = πm, it is the point mass at m ≥ 0. Otherwise the superlevel sets of k ↦ sin²A/(πk−A)² are the sets {k : |πk − A| ≤ r}, which are integer intervals [α,β] (if not empty) with α ≥ (A−r)/π and β > (A+r)/π − 1. So α + β > 2A/π − 1 ≥ −1, that is, α + β ≥ 0. The law is the mixture of the uniform laws on its superlevel sets.

Now split the indices into those with A_j ≥ 0 and those with A_j < 0. By Step 3, S(A) = E L(|X−Y|) and S(|A|) = E L(|X+Y|), where X = Σ_{A_j≥0}κ_{A_j} and Y = Σ_{A_j<0}κ_{|A_j|} are independent, with laws in 𝒞. The function t(k,l) = L(|k+l|) − L(|k−l|) is odd in k and odd in l, and t(k,l) ≥ 0 for k,l ≥ 1. Hence (all sums converge absolutely, since L grows logarithmically and P(|X| > r) = O(1/r))

  S(|A|) − S(A) = Σ_{k,l≥1} (P(X=k) − P(X=−k))(P(Y=l) − P(Y=−l)) t(k,l) ≥ 0. ∎

**Step 5.** By Steps 3 and 4, M(a) = (1/π)∫_0^∞S(λa)dλ/λ² ≤ (1/π)∫_0^∞S(λ|a_1|,…,λ|a_n|)dλ/λ² = M((|a_j|)_j) ≤ κ|a| by Step 2. This proves Proposition A and Theorem 1. ∎

*Remarks.* The constant is optimal (Section 2). The steps were checked numerically (`code_blind_A/check_theorem1.py`, evidence only).

## 2. Theorem 3 from Theorems 1 and 2

**Step 1 (interpolation).** *Claim: for 4 ≤ q < ∞ and every real g, |E g|^q + κ^{4−q}E|Tg|^q ≤ E|g|^q.*  (2.1)

Fix a map a: {−1,1}^n → ℝ^n with |a(x)| = 1, and let Ug = (E g, κ^{−1}⟨a(x),Tg(x)⟩), a linear operator from functions on the cube to functions on the disjoint union of a point of mass 1 and the cube with the measure κ⁴·(uniform probability). Extend U linearly to complex g.
- L^∞ → L^∞: norm ≤ 1 for real g by Theorem 1. Each component of U is an integral operator with a real kernel, for which the norm is the supremum of the L¹ norms of the kernel, for real and for complex g. So the norm is ≤ 1 for complex g.
- L⁴ → L⁴: norm ≤ 1 for real g by Theorem 2, as |⟨a,Tg⟩| ≤ |Tg|. For complex g apply this to Re(e^{iφ}g), note URe(e^{iφ}g) = Re(e^{iφ}Ug), and average over φ, using that the mean of (Re e^{iφ}z)⁴ is (3/8)|z|⁴. So the norm is ≤ 1 for complex g.

By the Riesz–Thorin theorem U has norm ≤ 1 on L^q, 4 ≤ q ≤ ∞. For a given real g take a(x) = Tg(x)/|Tg(x)| (any unit vector if Tg(x) = 0). This is (2.1). (The linearization by a(x) is needed: Theorem 1 with this constant is false for complex g.)

**Step 2 (duality).** Let 1 < p ≤ 4/3, q = p/(p−1) ≥ 4, and let f be given. Put g = |f|^{p−1}sgn f, so that fg = |f|^p = |g|^q. Since E(f−E f)(g−E g) = E (f−E f)ΔΔ^{−1}(g−E g) = Σ_jE D_jf·T_jg,

  E|f|^p = E f·E g + E⟨∇f,Tg⟩ ≤ |E f||E g| + E(κ^{(q−4)/q}|∇f|)(κ^{(4−q)/q}|Tg|)
   ≤ (|E f|^p + κ^{p(q−4)/q}E|∇f|^p)^{1/p}(|E g|^q + κ^{4−q}E|Tg|^q)^{1/q} ≤ (|E f|^p + κ^{p(q−4)/q}E|∇f|^p)^{1/p}(E|f|^p)^{1/q}.

As p(q−4)/q = p − 4(p−1) = 4−3p, this is E|f|^p − |E f|^p ≤ κ^{4−3p}E|∇f|^p, with κ^{4−3p} = (π/2)^{(4−3p)/2}. For p = 1 take g = sgn f: E|f| = E f·E g + E⟨∇f,Tg⟩ ≤ |E f| + κE|∇f| by Theorem 1.

**Step 3 (constants).** So c_p ≥ (2/π)^{(4−3p)/2}. The inequality for c_p, applied to f − E f, gives T_p ≥ c_p. The function f = x_1 gives T_p ≤ 1. So c_{4/3} = T_{4/3} = 1.

For p = 1 let h(t) = tanh(t/ε) and f_n(x) = h(S), S = n^{−1/2}Σx_j. Then D_jf_n = ½(h(S) − h(S − 2x_j/√n)) = n^{−1/2}x_jh′(S) + O(n^{−1}) uniformly, so | |∇f_n| − |h′(S)| | = O(n^{−1/2}), and by the central limit theorem E|∇f_n| → E h′(G), E|f_n − E f_n| → E|h(G)|, G standard Gaussian. As ε → 0, E h′(G) → 2/√(2π) and E|h(G)| → 1. So T_1 ≤ √(2/π), and with c_1 ≥ √(2/π), c_1 = T_1 = √(2/π).

For fixed f with f ≠ E f, limsup_{p↓1} c_p ≤ limsup T_p ≤ E|∇f|/E|f − E f|; the infimum over f is T_1. With the lower bound, c_p → √(2/π) as p ↓ 1. ∎

## 3. Theorem 2

Work in progress.
