Curated by Paata Ivanisvili

# N023: Lerner's inequality for the centered maximal function in dimension n ≥ 3, 1 < p < n/(n−2) (constructor A)

Problem id: N023. Started 19:24 PT, completed 19:40 PT, Monday 21 December 2026 (America/Los_Angeles).

**Status: PROVED** (constructor's claim; not yet audited). For every n ≥ 3, every 1 < p < n/(n−2) and every centrally symmetric convex body K ⊂ ℝⁿ there is
A = A(n,p) > 1, independent of K, with ‖M_0 f‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ). For n = 1, 2 the same proof gives all 1 < p < ∞, again with A = A(n,p)
    10|independent of K. For balls the range p < n/(n−2) is sharp (failure for p ≥ n/(n−2) is known; a short proof is included). Not claimed: the sharp range for bodies
K other than balls, the endpoint p = n/(n−2) for such K, and any explicit value of A.

The proof below is self-contained and is shorter than the sketch: the Dirichlet form, the Sobolev inequality, the discount factor and the local central limit
theorem are replaced by one induction (Lemma 7.1) and by an elementary two-sided bound for convolution powers of a uniform density on a symmetric convex body
(Lemma 6.2). The route of the sketch is also correct; it is verified in full in Section 10 as a second proof of the key estimate.

---

## 1. Claims (exact statements)

    20|**Setting.** n ≥ 1. A *body* is a compact convex set K ⊂ ℝⁿ with nonempty interior and K = −K. |·| is Lebesgue measure (and |x| the Euclidean norm of a
vector). B is the closed Euclidean unit ball, ω_n = |B|. For measurable f: ℝⁿ → [0,∞] and r > 0

    A_r f(x) = |rK|^{-1} ∫_{x+rK} f(y) dy,      M_0 f(x) = sup_{r>0} A_r f(x),

and M_0^0 f = f, M_0^{N+1} f = M_0(M_0^N f). (By Section 3.1 all these functions are measurable.)

> **Theorem 1.** Let n ≥ 3, 1 < p < n/(n−2) and let K = B be the unit ball. There is C = C(n,p) < ∞ such that for every 0 ≤ f ∈ L^p(ℝⁿ)
>
>     ‖f‖_p ≤ C ‖M_0 f − f‖_p.
    30|>
> Consequently ‖M_0 f‖_p ≥ (1 + C^{−p})^{1/p} ‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ). So for balls, n ≥ 3 and 1 < p < ∞, Lerner's inequality
> (‖M_0 f‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p, with some A > 1) holds if and only if p < n/(n−2).
>
> **Lemma (sets).** Let n ≥ 3 and let K be any body. There are c_0 = c_0(n) ∈ (0,1/2] and, for every M ≥ 1, an integer N = N(n,M) such that for every measurable
> E ⊂ ℝⁿ with 0 < |E| < ∞
>
>     |{x : M_0^N 1_E(x) ≥ c_0 M^{−(n−2)/n}}| ≥ c_0 M |E|.
>
> Neither c_0 nor N depends on K. One can take N(n,M) = 2⌈C_* M^{2/n}⌉ with C_* = C_*(n).
    40|>
> **Theorem 2.** (a) Let n ≥ 3 and 1 < p < n/(n−2). There is C = C(n,p) such that ‖f‖_p ≤ C‖M_0 f − f‖_p for every body K ⊂ ℝⁿ and every 0 ≤ f ∈ L^p(ℝⁿ).
> (b) Let n ∈ {1,2} and 1 < p < ∞. There is C = C(n,p) such that ‖f‖_p ≤ C‖M_0 f − f‖_p for every body K ⊂ ℝⁿ and every 0 ≤ f ∈ L^p(ℝⁿ).
> In both cases Lerner's inequality holds with A = (1 + C^{−p})^{1/p}, which does not depend on K.

Remark. For signed or complex f apply the theorems to |f|: ‖M_0|f|‖_p ≥ A‖f‖_p.

## 2. Claim ledger

| # | claim | status |
    50||---|---|---|
| 1 | Theorem 1 (balls, n ≥ 3, 1 < p < n/(n−2)) | [proved], Sections 3–8 |
| 2 | "only if" for balls: failure for p ≥ n/(n−2) | [proved], Section 9 (known: p > n/(n−2) in the source; p = n/(n−2) in the project's earlier note) |
| 3 | Lemma (sets), for every K, constants depending only on n | [proved], Sections 5–8 |
| 4 | Theorem 2(a), (b), constants independent of K | [proved], Sections 3–8 |
| 5 | The route of the sketch (Dirichlet form, Sobolev, discounted hitting time) | [proved], Section 10; not used elsewhere |
| 6 | Numerical sanity checks, n = 3, radial functions | [numerical], Section 11; not used in the proof |

---

    60|## 3. Preliminaries

Fix a body K. Put k = |K|^{-1} 1_K and k_r(x) = r^{-n} k(x/r), so that A_r f = k_r ∗ f (K is symmetric). ‖·‖_K is the norm with closed unit ball K.

**3.1. Measurability.** Let f ≥ 0 be bounded with bounded support. Then (x,r) ↦ A_r f(x) is continuous on ℝⁿ × (0,∞): if (x_i,r_i) → (x,r), then
1_{x_i+r_iK}(y) → 1_{x+rK}(y) for every y outside the boundary of x+rK, which is a null set because K is convex, and dominated convergence applies.
For an arbitrary measurable f: ℝⁿ → [0,∞] put f_i = min(f,i)·1_{iB}. By monotone convergence A_r f = sup_i A_r f_i, hence M_0 f = sup_{r>0, i≥1} A_r f_i is a
supremum of continuous functions of x, so it is lower semicontinuous, in particular Borel measurable, with values in [0,∞]. By induction every M_0^N f, N ≥ 1, is
well defined and lower semicontinuous. It depends only on the a.e. class of f.

    70|**3.2. Monotonicity, homogeneity, sublinearity.** For measurable f, g ≥ 0 and λ ≥ 0: if f ≤ g a.e. then A_r f ≤ A_r g and M_0 f ≤ M_0 g everywhere;
M_0(λf) = λM_0 f; M_0(f+g) ≤ M_0 f + M_0 g. By induction the iterates M_0^N are monotone and positively homogeneous (and M_0^N(f+g) ≤ M_0^N f + M_0^N g).

**3.3. M_0 h ≥ h a.e.** for every measurable h: ℝⁿ → [0,∞]. If h is locally integrable, then almost every x is a Lebesgue point:
|B(x,t)|^{-1}∫_{B(x,t)}|h(y) − h(x)|dy → 0 as t → 0. Choose R with K ⊂ RB. Then
|A_r h(x) − h(x)| ≤ |rK|^{-1}∫_{B(x,rR)}|h(y) − h(x)|dy = (|RB|/|K|)·|B(x,rR)|^{-1}∫_{B(x,rR)}|h(y) − h(x)|dy → 0 as r → 0, so M_0 h(x) ≥ h(x). In general
apply this to min(h,i), use M_0 h ≥ M_0 min(h,i) ≥ min(h,i) a.e., and let i → ∞.
Consequently h ≤ M_0 h ≤ M_0² h ≤ … a.e.

    80|**3.4. Covariance.** Write M_0^{(K)} for the operator of the body K. Let L be an invertible linear map, b ∈ ℝⁿ, Φ(x) = Lx + b. The change of variables
y = Φ(u) gives

    |rK|^{-1}∫_{x+rK} f(Φ(u)) du = |rLK|^{-1}∫_{Φ(x)+rLK} f(y) dy,   hence   M_0^{(K)}(f∘Φ) = (M_0^{(LK)} f)∘Φ,

and the same identity holds for all iterates. Moreover M_0^{(ρK)} = M_0^{(K)} for every ρ > 0 (the supremum is over all r > 0).
So M_0^{(K)} commutes with translations and with dilations.

**3.5. L^p bound with a constant independent of K.** For 1 < p < ∞ and 0 ≤ f ∈ L^p(ℝⁿ): ‖M_0 f‖_p ≤ B_{n,p}‖f‖_p with B_{n,p} = (3ⁿ 2^p p/(p−1))^{1/p}.
*Proof.* Weak type (1,1): let 0 ≤ g ∈ L¹, λ > 0, and let F be a compact subset of the open set {M_0 g > λ}. Each x ∈ F has an r_x > 0 with
    90|∫_{x+r_xK} g > λ|r_xK|. The interiors of the sets x + r_xK, x ∈ F, cover F (0 is an interior point of K); take a finite subcover, order it by decreasing radius
and select greedily a disjoint subfamily x_i + r_iK, i ∈ I. If x + rK was not selected, it meets a selected x_i + r_iK with r_i ≥ r, so ‖x − x_i‖_K ≤ r + r_i and
x + rK ⊂ x_i + (2r + r_i)K ⊂ x_i + 3r_iK. Hence |F| ≤ Σ_I 3ⁿ|r_iK| ≤ 3ⁿλ^{-1}Σ_I ∫_{x_i+r_iK} g ≤ 3ⁿλ^{-1}‖g‖_1, and so |{M_0 g > λ}| ≤ 3ⁿλ^{-1}‖g‖_1.
Now let f ∈ L^p, λ > 0. Since f ≤ f1_{f>λ/2} + λ/2, we have M_0 f ≤ M_0(f1_{f>λ/2}) + λ/2; here f1_{f>λ/2} ∈ L¹ because f1_{f>λ/2} ≤ f^p(λ/2)^{1−p}. Therefore
‖M_0 f‖_p^p = p∫_0^∞ λ^{p−1}|{M_0 f > λ}|dλ ≤ p∫_0^∞ λ^{p−1}·(2·3ⁿ/λ)∫_{f>λ/2} f dx dλ = 2·3ⁿ p ∫ f(x)·(2f(x))^{p−1}/(p−1) dx = 3ⁿ2^p (p/(p−1)) ‖f‖_p^p. ∎

**3.6. Vitali covering lemma.** Let 𝓕 be a family of sets x + rK with x ∈ ℝⁿ and 0 < r ≤ R < ∞. There are countably many pairwise disjoint members
B_i = x_i + r_iK of 𝓕 such that every member of 𝓕 is contained in some 5B_i := x_i + 5r_iK.
*Proof.* Let 𝓕_j be the set of members with R2^{−j−1} < r ≤ R2^{−j}, j = 0, 1, … . Choose 𝓖_0 ⊂ 𝓕_0 maximal among the disjoint subfamilies of 𝓕_0 and,
   100|inductively, 𝓖_j ⊂ 𝓕_j maximal among the disjoint subfamilies of 𝓕_j whose members are disjoint from all members of 𝓖_0, …, 𝓖_{j−1} (Zorn). The union 𝓖 of the 𝓖_j
is a disjoint family of sets with nonempty interior, so it is countable. If x + rK ∈ 𝓕_j, then by maximality it meets some x' + r'K ∈ 𝓖_0 ∪ … ∪ 𝓖_j; here
r ≤ R2^{−j} < 2r'. Hence x + rK ⊂ x' + (r' + 2r)K ⊂ x' + 5r'K. ∎

## 4. From iterates to Lerner's inequality

**Lemma 4.1.** Let 1 < p < ∞ and N ≥ 1, and suppose that ‖M_0^N f‖_p ≥ 2‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ). Then for all 0 ≤ f ∈ L^p(ℝⁿ)

    ‖f‖_p ≤ C‖M_0 f − f‖_p   with C = Σ_{i=0}^{N−1} B_{n,p}^i,   and   ‖M_0 f‖_p^p ≥ (1 + C^{−p})‖f‖_p^p.

   110|*Proof.* Let g = M_0 f − f. By 3.5, M_0 f ∈ L^p, so g is defined a.e., g ∈ L^p, and g ≥ 0 a.e. by 3.3. We claim that for all N ≥ 1

    M_0^N f ≤ f + Σ_{i=0}^{N−1} M_0^i g   a.e.

For N = 1 this is an equality. If it holds for N, then by 3.2 and M_0 f = f + g a.e.
M_0^{N+1} f ≤ M_0 f + Σ_{i=0}^{N−1} M_0^{i+1} g = f + g + Σ_{i=1}^{N} M_0^i g = f + Σ_{i=0}^{N} M_0^i g a.e. So 2‖f‖_p ≤ ‖M_0^N f‖_p ≤ ‖f‖_p + C‖g‖_p by 3.5, which is the first
claim. Since (a+b)^p ≥ a^p + b^p for a, b ≥ 0 and p ≥ 1, ‖M_0 f‖_p^p = ∫(f+g)^p ≥ ‖f‖_p^p + ‖g‖_p^p ≥ (1 + C^{−p})‖f‖_p^p. ∎

**Lemma 4.2.** Let N ≥ 1, a > 0, b > 0, and suppose that |{M_0^N 1_E ≥ a}| ≥ b|E| for every measurable E with 0 < |E| < ∞. Then for every 0 < p < ∞ and
   120|0 ≤ f ∈ L^p(ℝⁿ): ‖M_0^N f‖_p^p ≥ a^p b ‖f‖_p^p.

*Proof.* For λ > 0 let E_λ = {f > λ}; |E_λ| ≤ λ^{−p}‖f‖_p^p < ∞. Since f ≥ λ1_{E_λ}, 3.2 gives M_0^N f ≥ λM_0^N 1_{E_λ}, so
{M_0^N f ≥ aλ} ⊃ {M_0^N 1_{E_λ} ≥ a} and |{M_0^N f ≥ aλ}| ≥ b|E_λ| (trivially true if |E_λ| = 0). Multiply by pλ^{p−1} and integrate over λ ∈ (0,∞): the left side
becomes ∫(M_0^N f/a)^p dx, the right side b‖f‖_p^p. ∎

## 5. Maximal balls of density 1/M

**Lemma 5.1.** Let M > 1 and let E ⊂ ℝⁿ be measurable with 0 < |E| < ∞. There are countably many pairwise disjoint sets B_i = x_i + ρ_iK, ρ_i > 0, with

   130|    |E ∩ B_i| = |B_i|/M  for all i,      and      Σ_i |B_i| ≥ 5^{−n} M |E|.

*Proof.* For x ∈ ℝⁿ and r > 0 let d_x(r) = |E ∩ (x+rK)|/|rK|. This is a continuous function of r, and d_x(r) ≤ |E|/|rK| → 0 as r → ∞. Let E_d be the set of all x ∈ E
with d_x(r) → 1 as r → 0; by 3.3 (the Lebesgue point argument for h = 1_E) |E∖E_d| = 0. Let x ∈ E_d. Because M > 1, the set {r > 0 : d_x(r) ≥ 1/M} is not empty; it is
relatively closed in (0,∞) and bounded by R := (M|E|/|K|)^{1/n}. So it has a largest element ρ(x) ≤ R, and d_x(r) < 1/M for r > ρ(x); by continuity
d_x(ρ(x)) = 1/M. Apply 3.6 to the family {x + ρ(x)K : x ∈ E_d}: we get disjoint B_i = x_i + ρ_iK, ρ_i = ρ(x_i), with E_d ⊂ ∪_i 5B_i. Since 5ρ_i > ρ(x_i),
|E ∩ 5B_i| < |5B_i|/M = 5ⁿ|B_i|/M. Hence |E| = |E_d| ≤ Σ_i|E ∩ 5B_i| ≤ 5ⁿM^{−1}Σ_i|B_i|. ∎

## 6. Convolution powers of the uniform density on a body

   140|**Normal position.** We say that K is in normal position if n^{−1/2}B ⊂ K ⊂ n^{1/2}B.

**Lemma 6.1.** Every body K has a linear image LK in normal position.

*Proof.* Choose v_1, …, v_n ∈ K for which |det(v_1,…,v_n)| is maximal (K is compact); the maximum is positive since K has interior points. Let L be the linear map
with Lv_i = e_i. Then ±e_i ∈ LK, so LK contains {x : |x_1| + … + |x_n| ≤ 1}, which contains n^{−1/2}B by the Cauchy–Schwarz inequality. If y = Σa_ie_i ∈ LK, then
L^{−1}y = Σa_iv_i ∈ K, and by maximality |a_i| = |det(v_1,…,v_{i−1},L^{−1}y,v_{i+1},…,v_n)|/|det(v_1,…,v_n)| ≤ 1. So LK ⊂ [−1,1]ⁿ ⊂ n^{1/2}B. ∎

For K in normal position ω_nn^{−n/2} ≤ |K| ≤ ω_nn^{n/2}, and a random vector X with density k satisfies, for every unit vector θ,

   150|    (6.1)   a_n ≤ E⟨X,θ⟩² ≤ n,     a_n := n^{−n−1}/(n+2),        E|X|² ≤ n.

The upper bounds hold because |X| ≤ n^{1/2}. For the lower bound, ∫_{ρB}⟨x,θ⟩²dx = ρ^{n+2}ω_n/(n+2), so
E⟨X,θ⟩² ≥ |K|^{−1}∫_{n^{−1/2}B}⟨x,θ⟩²dx ≥ (ω_nn^{n/2})^{−1}n^{−(n+2)/2}ω_n/(n+2) = n^{−n−1}/(n+2).

Let k^{(1)} = k and k^{(j+1)} = k^{(j)} ∗ k (defined at every point by the convolution integral).

**Lemma 6.2.** Let n ≥ 1. There are constants c_1, c_2 ∈ (0,1] and C_1 < ∞, depending only on n, such that for every body K in normal position and every j ≥ 1

    (U)   k^{(j)}(z) ≤ C_1 j^{−n/2}   for all z ∈ ℝⁿ,
   160|    (L)   k^{(j)}(z) ≥ c_1 j^{−n/2}   for all |z| ≤ c_2 j^{1/2}.

*Proof.* Let f = k^{(j)}. It is a probability density, even, with compact support (contained in jK), upper semicontinuous (for j = 1 because K is closed; for j ≥ 2 it is
continuous, as a convolution of two bounded functions with compact support). It is *log-concave*:
f((1−t)x + tx') ≥ f(x)^{1−t}f(x')^t for all x, x' ∈ ℝⁿ, 0 < t < 1. For j = 1 this is clear. If f_1, f_2 are log-concave, then so is f_1∗f_2 by the Prékopa–Leindler
inequality (Prékopa 1971, 1973; Leindler 1972): *if h, h_0, h_1 ≥ 0 are integrable and h((1−t)y + ty') ≥ h_0(y)^{1−t}h_1(y')^t for all y, y', then
∫h ≥ (∫h_0)^{1−t}(∫h_1)^t*; use it with h_0(y) = f_1(x−y)f_2(y), h_1(y) = f_1(x'−y)f_2(y), h(y) = f_1((1−t)x+tx'−y)f_2(y).
(For f = k^{(j)}, j ≥ 2, the Brunn–Minkowski inequality is enough: k^{(j)}(z) = |K|^{−j}|S_z| with S_z = {(x_1,…,x_{j−1}) ∈ K^{j−1} : z − x_1 − … − x_{j−1} ∈ K} ⊂ ℝ^{n(j−1)}, and (1−t)S_x + tS_{x'} ⊂ S_{(1−t)x+tx'}, so
|S_{(1−t)x+tx'}| ≥ |S_x|^{1−t}|S_{x'}|^t if both sets are nonempty, and this is trivial otherwise.)

Let F = f(0). Since f is even and log-concave, f(z) = f(z)^{1/2}f(−z)^{1/2} ≤ F for all z; so F = max f, and F > 0. Let S = {z : f(z) ≥ F/e}. S is convex (log-concavity),
   170|symmetric, closed (upper semicontinuity), bounded, and contains a neighbourhood of 0 (for j = 1, S = K; for j ≥ 2, f is continuous and f(0) > F/e). So S is a body; let
‖·‖_S be its norm and h_S(θ) = max_{x∈S}⟨x,θ⟩, |θ| = 1, its support function; |⟨x,θ⟩| ≤ ‖x‖_S h_S(θ) for all x.

*Decay outside S:* f(x) ≤ Fe^{−‖x‖_S} for x ∉ S. Indeed let 1 ≤ t < ‖x‖_S. Then x/t ∉ S, so f(x/t) < F/e, while log-concavity gives
f(x/t) ≥ f(x)^{1/t}F^{1−1/t}. Hence f(x)^{1/t} < F^{1/t}/e, that is f(x) < Fe^{−t}. Let t → ‖x‖_S.

*S is large in every direction.* Let X_1, …, X_j be independent with density k. X_1 + … + X_j has density f, and E X_i = 0, so by (6.1), for |θ| = 1,

    j a_n ≤ ∫⟨x,θ⟩² f(x)dx ≤ h_S(θ)² F [ |S| + ∫_{ℝⁿ}‖x‖_S² e^{−‖x‖_S}dx ] = h_S(θ)² F|S| (1 + n·(n+1)!),

   180|because ∫_{ℝⁿ}g(‖x‖_S)dx = |S|∫_0^∞ g(t)nt^{n−1}dt. Also 1 ≥ ∫_S f ≥ F|S|/e, so F|S| ≤ e. Hence h_S(θ) ≥ c_2 j^{1/2} for all unit vectors θ, with
c_2 := (a_n/(e(1 + n(n+1)!)))^{1/2} < 1. Since S is closed and convex, S ⊃ c_2j^{1/2}B: if x ∉ S, there is a unit vector θ with ⟨x,θ⟩ > h_S(θ) ≥ c_2j^{1/2}, so
|x| > c_2j^{1/2}.

*(U)* F ≤ e/|S| ≤ e/(ω_nc_2ⁿj^{n/2}). So C_1 = e/(ω_nc_2ⁿ).

*(L)* By (6.1) ∫|x|²f(x)dx = E|X_1 + … + X_j|² = jE|X_1|² ≤ nj, so ∫_{|x| > (2nj)^{1/2}} f ≤ 1/2 and 1/2 ≤ ∫_{|x| ≤ (2nj)^{1/2}} f ≤ Fω_n(2nj)^{n/2}. For |z| ≤ c_2j^{1/2} we have z ∈ S, so
f(z) ≥ F/e ≥ c_1j^{−n/2} with c_1 = 1/(2eω_n(2n)^{n/2}) (decrease c_1 to 1 if necessary). ∎

## 7. The key estimate

   190|**Lemma 7.1 (comparison).** Let s > 0, T = A_s, let E' ⊂ ℝⁿ be measurable with 0 < |E'| < ∞, N ≥ 0, and

    V_N = Σ_{j=0}^{N} T^j 1_{E'}.

Let D < ∞ be a number such that V_N ≤ D a.e. on E'. Then M_0^N 1_{E'} ≥ V_N/D a.e. on ℝⁿ.

*Proof.* We have V_N ≥ 1 on E', so D ≥ 1. We show by induction that M_0^j 1_{E'} ≥ V_j/D a.e., for j = 0, …, N. For j = 0: V_0 = 1_{E'} and D ≥ 1. Suppose the claim holds for
some j < N. Note that V_{j+1} = 1_{E'} + TV_j.
Off E': V_{j+1}/D = T(V_j/D) ≤ T(M_0^j 1_{E'}) ≤ M_0^{j+1} 1_{E'}.
On E': V_{j+1}/D ≤ V_N/D ≤ 1 ≤ M_0^{j+1} 1_{E'} a.e., the last inequality by 3.3. ∎
   200|
(Probabilistic meaning: V_N(y) is the expected number of visits to E' during the first N steps of the walk with steps uniform in sK started at y; V_N(y)/D is a lower
bound for the probability to hit E' within N steps. The proof does not use this.)

**Proposition 7.2.** Let n ≥ 3. There are c_* ∈ (0,1] and C_* ≥ 1, depending only on n, such that for every body K, every 0 < m ≤ 1 and every measurable
E' ⊂ K with |E'| = m|K|,

    M_0^N 1_{E'} ≥ c_* m^{(n−2)/n}   a.e. on K,      where N = 2⌈C_* m^{−2/n}⌉.

*Proof.* By 3.4 (with a linear map L, E' replaced by LE' and K by LK) and Lemma 6.1 we may assume that K is in normal position. Put

   210|    s = m^{1/n} ∈ (0,1],   T = A_s,   C_* = 4n/c_2²,   J = ⌈C_*s^{−2}⌉,   N = 2J.

T^j is convolution with k_s^{(j)}(z) = s^{−n}k^{(j)}(z/s), j ≥ 1.

*Upper bound for V_N.* By (U), for every x ∈ ℝⁿ

    V_N(x) ≤ 1 + Σ_{j=1}^{N}∫_{E'} k_s^{(j)}(x−z)dz ≤ 1 + Σ_{j=1}^{∞} C_1 s^{−n}j^{−n/2}|E'| = 1 + C_1ζ(n/2)|K| ≤ D := 1 + C_1ζ(n/2)ω_nn^{n/2},

because s^{−n}|E'| = s^{−n}m|K| = |K|. Here n ≥ 3 is used: ζ(n/2) = Σj^{−n/2} < ∞. D depends only on n.

*Lower bound for V_N on K.* Let y ∈ K, z ∈ E' ⊂ K. Then |y−z| ≤ 2n^{1/2}. For j ≥ J we have c_2 j^{1/2} ≥ c_2C_*^{1/2}/s = 2n^{1/2}/s ≥ |y−z|/s, so (L) applies:
   220|k_s^{(j)}(y−z) ≥ c_1s^{−n}j^{−n/2}. As C_*s^{−2} ≥ 1, J ≤ 2C_*s^{−2}, so for J ≤ j ≤ 2J we have j ≤ 4C_*s^{−2} and k_s^{(j)}(y−z) ≥ c_1(4C_*)^{−n/2}. Hence

    V_N(y) ≥ Σ_{j=J}^{2J}∫_{E'} k_s^{(j)}(y−z)dz ≥ J c_1(4C_*)^{−n/2}|E'| ≥ C_*s^{−2}·c_1(4C_*)^{−n/2}·m|K| ≥ c'm^{1−2/n},

with c' = C_*c_1(4C_*)^{−n/2}ω_nn^{−n/2}. By Lemma 7.1, M_0^N 1_{E'} ≥ V_N/D ≥ (c'/D)m^{1−2/n} a.e. on K. So c_* = min(1, c'/D) works. ∎

**Proposition 7.3.** Let n ∈ {1,2}. There is c_* ∈ (0,1], depending only on n, and for every 0 < m ≤ 1 there is N = N(n,m) such that for every body K and every
measurable E' ⊂ K with |E'| = m|K|: M_0^N 1_{E'} ≥ c_* a.e. on K.

*Proof.* As before let K be in normal position. Now take s = 1, T = A_1, C_* = 4n/c_2², J = ⌈C_*⌉, and let H_N = Σ_{j=1}^{N}j^{−n/2}; H_N → ∞ because n ≤ 2. For N ≥ J, (U) gives
   230|V_N ≤ D := 1 + C_1m|K|H_N everywhere, and (L) gives, for y ∈ K, V_N(y) ≥ Σ_{j=J}^{N}c_1j^{−n/2}m|K| ≥ c_1m|K|(H_N − H_J). By Lemma 7.1

    M_0^N 1_{E'} ≥ c_1m|K|(H_N − H_J)/(1 + C_1m|K|H_N)   a.e. on K.

Since |K| ≥ ω_nn^{−n/2}, the right side is at least c_1(H_N − H_J)/((mω_nn^{−n/2})^{−1} + C_1H_N), which tends to c_1/C_1 as N → ∞ (n, m fixed) and does not depend on K. So the claim holds with
c_* = min(1, c_1/(2C_1)) and N = N(n,m) large. ∎

## 8. Proofs of the Lemma and of Theorems 1 and 2

**Proof of the Lemma (sets), any body K, n ≥ 3.** Let c_0 = min(c_*, 5^{−n}), with c_* from Proposition 7.2.
   240|*Case M ≥ 2.* Let N = 2⌈C_*M^{2/n}⌉ and let B_i = x_i + ρ_iK be the sets of Lemma 5.1. By 3.4 (translation and dilation), Proposition 7.2 with m = 1/M applies to
E ∩ B_i ⊂ B_i: M_0^N 1_{E∩B_i} ≥ c_*M^{−(n−2)/n} a.e. on B_i. By monotonicity M_0^N 1_E ≥ c_*M^{−(n−2)/n} ≥ c_0M^{−(n−2)/n} a.e. on ∪_iB_i, and
|∪_iB_i| = Σ_i|B_i| ≥ 5^{−n}M|E| ≥ c_0M|E|.
*Case 1 ≤ M < 2.* Take N = 2⌈C_*M^{2/n}⌉ again (any N ≥ 1 works). By 3.3, M_0^N 1_E ≥ 1_E a.e., and c_0M^{−(n−2)/n} ≤ 1; so the set in question has measure ≥ |E| ≥ c_0M|E|, since c_0 ≤ 1/2. ∎

**Proof of Theorem 2(a) (it contains the inequality of Theorem 1).** Let n ≥ 3, 1 < p < n/(n−2). For M ≥ 1 the Lemma and Lemma 4.2 with a = c_0M^{−(n−2)/n}, b = c_0M give, for all 0 ≤ f ∈ L^p(ℝⁿ),

    ‖M_0^N f‖_p^p ≥ c_0^{p+1} M^{1−p(n−2)/n} ‖f‖_p^p,     N = N(n,M).

   250|The exponent 1 − p(n−2)/n is positive. Fix M = M(n,p) so large that c_0^{p+1}M^{1−p(n−2)/n} ≥ 2^p. Then ‖M_0^N f‖_p ≥ 2‖f‖_p with N = N(n,M(n,p)), and Lemma 4.1 gives
‖f‖_p ≤ C‖M_0 f − f‖_p and ‖M_0 f‖_p^p ≥ (1 + C^{−p})‖f‖_p^p with C = Σ_{i<N}B_{n,p}^i, which depends only on n and p. ∎

**Proof of Theorem 2(b).** Let n ∈ {1,2}, 1 < p < ∞, and let c_* be the constant of Proposition 7.3. Let M ≥ 2 and N = N(n,1/M) from Proposition 7.3. As in the proof of the Lemma, Lemma 5.1 and
Proposition 7.3 give |{M_0^N 1_E ≥ c_*}| ≥ Σ_i|B_i| ≥ 5^{−n}M|E| for every measurable E with 0 < |E| < ∞. By Lemma 4.2, ‖M_0^N f‖_p^p ≥ c_*^p5^{−n}M‖f‖_p^p. Choose
M = max(2, 5ⁿ(2/c_*)^p). Then ‖M_0^N f‖_p ≥ 2‖f‖_p for all 0 ≤ f ∈ L^p, and Lemma 4.1 finishes the proof; all constants depend only on n and p. ∎

**Theorem 1** is the case K = B of Theorem 2(a) together with Section 9. ∎


**Remark 8.1 (fewer radii; [proved], not part of the claims above).** Let λ > 1, Λ = {λ^i : i ∈ ℤ} and M_Λ f = sup_{r∈Λ}A_r f ≤ M_0 f. Theorems 1 and 2 hold for M_Λ in place of M_0, with C = C(n,p,λ).
Changes in the proof: 3.3 holds along r ∈ Λ, r → 0; dilations are used only with factors in Λ. In Lemma 5.1 let ρ(x) be the largest element r of Λ with d_x(r) ≥ 1/M; then
d_x(λ^iρ(x)) < 1/M for i ≥ 1, so B_i = x_i + ρ_iK has density m_i := |E∩B_i|/|B_i| ∈ [1/M, λⁿ/M), and with λ^{i−1} < 5 ≤ λ^i we get |E ∩ 5B_i| ≤ |E ∩ λ^iB_i| ≤ (5λ)ⁿ|B_i|/M, so
Σ|B_i| ≥ (5λ)^{−n}M|E|. In Proposition 7.2 let s be the largest element of Λ with s ≤ m^{1/n}; then s^{−n}m ≤ λⁿ and s^{−2}m ≥ m^{1−2/n}, and the proof gives the same estimate with constants
depending on n and λ and with N = 2⌈C_*λ²m^{−2/n}⌉ (the iterates increase a.e., so N(1/M) can be used for all m_i ≥ 1/M). Proposition 7.3 uses s = 1 ∈ Λ.

## 9. Sharpness of the range for balls

Let K = B, n ≥ 3 and u(x) = min(1, |x|^{2−n}). As the minimum of two superharmonic functions, u is superharmonic on ℝⁿ, so A_r u ≤ u for all r > 0 and M_0u ≤ u everywhere.

(a) *p > n/(n−2)* [source, Remark 1 of the poster; Ivanisvili–Jaye–Nazarov; Korry]: u ∈ L^p and M_0 u = u a.e. So no A > 1 is possible.

(b) *p = n/(n−2)* [project's earlier note]. Let R ≥ 2 and f_R = u·1_{RB}. As p(n−2) = n,

    ‖f_R‖_p^p = ω_n + nω_n∫_1^R t^{−1}dt = ω_n(1 + n log R).

M_0 f_R ≤ M_0 u ≤ u gives ∫_{|x|≤2R}(M_0 f_R)^p ≤ ω_n(1 + n log 2R). If |x| > 2R, then x + rB meets RB only if r ≥ |x| − R ≥ |x|/2, so
M_0 f_R(x) ≤ (ω_n(|x|/2)ⁿ)^{−1}∫_{RB}|y|^{2−n}dy = 2^{n−1}nR²|x|^{−n}. Hence ∫_{|x|>2R}(M_0 f_R)^p ≤ (2^{n−1}nR²)^p·nω_n(2R)^{n−np}/(np−n) = C'_nR^{2p+n−np} = C'_n, because 2p + n − np = n − p(n−2) = 0. So

    ‖M_0 f_R‖_p^p/‖f_R‖_p^p ≤ (1 + n log 2R + C'_n/ω_n)/(1 + n log R) → 1   as R → ∞,

and no A > 1 is possible. Together with Theorem 2(a) this proves the last sentence of Theorem 1. ∎

## 10. The route of the sketch, verified (a second proof of Proposition 7.2)

This section is independent of Lemma 7.1; it is not used above. Let n ≥ 3, let K be in normal position, E' ⊂ K, |E'| = m|K|, 0 < m ≤ 1, s = m^{1/n}, T = A_s, k_s(x) = s^{−n}k(x/s),
θ = 1 − s²/2 ∈ [1/2,1). Constants C, c > 0 depend only on n and may change.

**10.1. Hitting probabilities.** Put q_0 = 1_{E'}, q_{j+1} = 1_{ℝⁿ∖E'}Tq_j, p_j = q_0 + … + q_j (q_j(x) = P_x(τ = j), p_j(x) = P_x(τ ≤ j), where τ is the first time ≥ 0 at which the walk with steps uniform in sK is in E').
Summing the recursion, p_{j+1} = 1_{E'} + 1_{ℝⁿ∖E'}Tp_j. By induction 0 ≤ p_j ≤ 1 (T1 = 1), and p_j = 1 on E'. Moreover M_0^j 1_{E'} ≥ p_j a.e.: this is clear for j = 0, and
M_0^{j+1}1_{E'} ≥ max(1_{E'}, T(M_0^j 1_{E'})) ≥ max(1_{E'}, Tp_j) ≥ p_{j+1} a.e. by 3.3.

**10.2. The discounted potential.** u := Σ_{j≥0}θ^jq_j. Then 0 ≤ u ≤ Σq_j ≤ 1, u = 1 on E', and u = Σ_{j≥0}θ^{j+1}Tq_j = θTu off E'. Since q_j ≤ T^j1_{E'}, ∫u ≤ Σθ^j|E'| = |E'|/(1−θ) < ∞, so u ∈ L¹ ∩ L^∞ ⊂ L².
Let ν := u − θTu. Then ν = 0 off E' and 1 − θ ≤ ν = 1 − θTu ≤ 1 on E'. Let κ := ∫ν ∈ (0,|E'|]. T is a self-adjoint contraction of L² (convolution with an even probability density), so ν ∈ L² and u = (I − θT)^{−1}ν = Σ_{j≥0}θ^jT^jν.

**10.3. Energy identity.** Let 𝓓(u) = ∬k_s(x−z)|u(x) − u(z)|²dxdz. Expanding the square (u ∈ L², ∫k_s = 1, k_s even) 𝓓(u) = 2‖u‖_2² − 2⟨Tu,u⟩. Since u = 1 on the support of ν,

    κ = ∫νu = ‖u‖_2² − θ⟨Tu,u⟩ = (1−θ)‖u‖_2² + (θ/2)𝓓(u),   so   𝓓(u) ≤ 2κ/θ ≤ 4κ.

**10.4. Mollification.** Let φ(x) = c_n'(1 − n|x|²)_+², ∫φ = 1; φ is C¹ and vanishes outside n^{−1/2}B ⊂ K. Let φ_s(x) = s^{−n}φ(x/s), w = φ_s∗u. As φ_s = 0 off sK and k_s = s^{−n}|K|^{−1} on sK,
φ_s ≤ Ck_s and |∇φ_s| ≤ Cs^{−1}k_s. Since ∫φ_s = 1, ∫∇φ_s = 0, the Cauchy–Schwarz inequality gives for every x

    |w(x) − u(x)|² = |∫φ_s(x−z)(u(z) − u(x))dz|² ≤ ∫φ_s(x−z)|u(z) − u(x)|²dz ≤ C∫k_s(x−z)|u(z) − u(x)|²dz,
    |∇w(x)|² = |∫∇φ_s(x−z)(u(z) − u(x))dz|² ≤ (Cs^{−1}∫k_s(x−z)|u(z) − u(x)|dz)² ≤ Cs^{−2}∫k_s(x−z)|u(z) − u(x)|²dz.

Integrating, ‖w − u‖_2² ≤ C𝓓(u) ≤ Cκ and ‖∇w‖_2² ≤ Cs^{−2}𝓓(u) ≤ Cs^{−2}κ. In particular w ∈ W^{1,2}(ℝⁿ).

**10.5. Sobolev step: κ ≥ cm.** The Sobolev inequality ‖w‖_{2n/(n−2)} ≤ S_n‖∇w‖_2 holds for all w ∈ W^{1,2}(ℝⁿ), n ≥ 3 (for C_c^∞ functions it is the Gagliardo–Nirenberg–Sobolev inequality; C_c^∞ is dense in W^{1,2}(ℝⁿ)). By Chebyshev
|{w ≥ 1/2}| ≤ (2‖w‖_{2n/(n−2)})^{2n/(n−2)} ≤ C(s^{−2}κ)^{n/(n−2)} and |{|u − w| ≥ 1/2}| ≤ 4‖u−w‖_2² ≤ Cκ. Since u = 1 on E', E' is contained in the union of the two sets:

    m|K| = |E'| ≤ C(s^{−2}κ)^{n/(n−2)} + Cκ.

So either Cκ ≥ m|K|/2, or C(s^{−2}κ)^{n/(n−2)} ≥ m|K|/2, that is κ ≥ cs²m^{(n−2)/n} = cm^{2/n}m^{(n−2)/n} = cm. In both cases κ ≥ cm (recall |K| ≥ ω_nn^{−n/2}).

**10.6. Green function.** Let y ∈ K and z ∈ E'. With C_*, J from Proposition 7.2 we saw k_s^{(j)}(y−z) ≥ c for J ≤ j ≤ 2J ≤ 4C_*s^{−2}. For 0 ≤ t ≤ 1/2 we have 1 − t ≥ 4^{−t} (log is concave; equality at t = 0 and t = 1/2), so
θ^j ≥ θ^{4C_*/s²} ≥ 4^{−(s²/2)(4C_*/s²)} = 4^{−2C_*} for these j. Therefore Σ_{j≥1}θ^jk_s^{(j)}(y−z) ≥ cJ ≥ cs^{−2} and, by 10.2, for a.e. y ∈ K

    u(y) ≥ Σ_{j≥1}θ^j∫k_s^{(j)}(y−z)ν(z)dz ≥ cs^{−2}κ ≥ c_4m^{1−2/n}.

**10.7. From the discount to N steps.** u = Σ_{j≤N}θ^jq_j + Σ_{j>N}θ^jq_j ≤ p_N + θ^{N+1}, because Σ_jq_j ≤ 1. As θ^{N+1} ≤ e^{−(N+1)s²/2}, for N ≥ 2s^{−2}log(2/(c_4m^{1−2/n})) we get p_N ≥ u − (c_4/2)m^{1−2/n} ≥ (c_4/2)m^{1−2/n} a.e. on K,
and M_0^N1_{E'} ≥ p_N a.e. by 10.1. This is Proposition 7.2 again, with N of order m^{−2/n}log(2/m). ∎

*What had to be repaired in the sketch.* Nothing essential. (i) For M = 1 the maximal ball of density 1/M need not exist, so 1 ≤ M < 2 is treated separately (Section 8). (ii) "By continuity m = 1/M" is correct because the maximal ball has density exactly 1/M (Lemma 5.1).
(iii) The local central limit theorem, uniformly in s and in the body, is replaced by Lemma 6.2. (iv) The Dirichlet form, Sobolev and discount steps are correct but not needed: Lemma 7.1 gives the lower bound directly, with N of order M^{2/n}.

## 11. Numerical sanity checks (n = 3, K = B, radial functions; evidence only)

Script `code_A/radial_n3.py` (output `code_A/radial_n3.out`, 30 s). Averages over balls of a piecewise power radial function are computed from exact antiderivatives; the supremum over r is replaced by a maximum over ≥ 1200 radii, so the computed values of M_0 f are lower
bounds at the grid points; norms are computed by a log-trapezoid rule on ≈ 3000 points.

A. Ratios ‖M_0 f‖_p/‖f‖_p; the critical exponent is n/(n−2) = 3.

| f | p=2.0 | p=2.5 | p=2.9 | p=3.0 | p=3.2 | p=4.0 |
|---|---|---|---|---|---|---|
| 1_B | 1.0757 | 1.0241 | 1.0112 | 1.0094 | – | 1.0019 |
| min(1,1/∣x∣)·1_{∣x∣<10²} | 1.05775 | 1.01138 | 1.00271 | 1.00183 | 1.00079 | 1.00002 |
| min(1,1/∣x∣)·1_{∣x∣<10⁴} | 1.05725 | 1.01050 | 1.00171 | 1.00094 | 1.00023 | 1.00000 |
| min(1,1/∣x∣)·1_{∣x∣<10⁸} | 1.05672 | 1.01029 | 1.00123 | 1.00047 | 1.00003 | 1.00000 |

At p = 3 the excess over 1 halves when log R doubles, as in Section 9(b); for p < 3 the ratios stay away from 1.

B. Iterates of f = 1_B: ‖M_0^N 1_B‖_p^p/|B| and the maximum of M_0^N 1_B/min(1,1/|x|), which must be ≤ 1 since min(1,1/|x|) is a fixed point.

| N | p=1.5 | p=2.0 | p=2.5 | p=3.5 | max quotient |
|---|---|---|---|---|---|
| 1 | 1.601 | 1.154 | 1.059 | 1.013 | 1.0000 |
| 4 | 11.30 | 2.556 | 1.630 | 1.221 | 1.0000 |
| 8 | 121.5 | 7.358 | 2.872 | 1.603 | 1.0000 |
| 16 | 2289 | 49.31 | 7.372 | 2.409 | 1.0000 |
| 24 | 10213 | 199.6 | 16.04 | 3.171 | 1.0000 |

For p < 3 the growth is unbounded (Theorem 1 predicts this for every f), for p = 3.5 the sequence is bounded by ‖min(1,1/|x|)‖_{3.5}^{3.5}/|B| = 7.

C. The quantity V_N(y)/D of Lemma 7.1 at |y| = 1, divided by m^{1/3}, for three radial sets E' ⊂ B with |E'| = m|B| (a ball, a thin shell at |x| = 1, a rarefied shell at |x| = 1/2), m = s³, s = 1/2, 1/4, 1/8, 1/16, N = 8/s²: it stays between 0.26 and 1.42; for the ball
it is 0.333, 0.290, 0.272, 0.264 (see the output file for all values). This agrees with Proposition 7.2.

D. j^{3/2}k^{(j)}(0) for the ball: 0.674, 0.581, 0.635, 0.672, 0.697, 0.706 for j = 2, 3, 5, 10, 30, 100, inside the (very generous) bounds c_1 = 0.003, C_1 = 1.5·10⁷ of Lemma 6.2.

E. Direct check of Lemma 7.1 (`code_A/lemma71_check.py`, output `code_A/lemma71_check.out`): E' = B, steps s = 1/2, 1, 2, N = 1, 2, 4, 8, 16, 24. The computed (lower bound for) M_0^N 1_B exceeds V_N/D at all grid points with 1.05 < |x| < 15 in all 18 cases.

## 12. How the result bears on the question of the sheet

Question of the sheet: "Does Lerner's inequality hold for the centered maximal function operator when n = 1? n = 2? What about 1 < p < n/(n−2) and n ≥ 3?" Theorem 1 answers the last part: **yes, in the whole range**. The parts n = 1 and n = 2 were answered by Pérez Lázaro and Zbarsky; Theorem 2(b) gives a new proof
and shows that the constant can be chosen independently of K, which Zbarsky called likely but not clear (arXiv:1908.08487v1, Remark 2). So for balls the question is settled completely: Lerner's inequality for (n,p), 1 < p < ∞, holds if and only if n ≤ 2 or p < n/(n−2).
In Zbarsky's notation (p_0(K) = the largest p_0 such that the inequality holds for all 1 < p < p_0; q_0(K) = the infimum of p for which there is a nonzero fixed point in L^p) we get p_0(B) = q_0(B) = n/(n−2) and p_0(K) ≥ n/(n−2) for every K ⊂ ℝⁿ, n ≥ 3.

What stays open: the value of p_0(K) for bodies other than balls (Zbarsky: q_0(K) > n/(n−2) for generic K), in particular whether p_0(K) = q_0(K) (studied in the separate file `constructor_A2.md`, if present), and the sharp constant.

## 13. Literature

*Read in full or in the relevant parts (versions given).*
- P. Ivanisvili, B. Jaye, F. Nazarov, Lower bounds for uncentered maximal functions in any dimension, IMRN 2017, no. 8, 2464–2479, arXiv:1602.05895v1: Theorem 1 (uncentered and almost centered operators); the remark that it fails for M_0, balls, p > n/(n−2), and that for n ≥ 3, p ≤ n/(n−2), M_0 f = f forces f = 0. No result for M_0 with n ≥ 3.
- P. Ivanisvili, S. Zbarsky, C. R. Math. Acad. Sci. Paris 357 (2019), 339–344, arXiv:1807.04399v2: n = 1, 1 < p < 2; p near 1 in every dimension. "[…] the full characterization of the pairs (p,n) […] seems to be unknown."
- F. J. Pérez Lázaro, J. Math. Anal. Appl. 486 (2020), 123928, arXiv:1908.08425v2: n = 1, 1 < p < ∞, by iteration of M_0.
- S. Zbarsky, J. Geom. Anal. 31 (2021), 817–824, arXiv:1908.08487v1, read in full: Theorem 1 (n = 1, 2, every K, constant depending on K and p); Theorem 3 (n ≥ 3: no nonzero fixed points in L^p for p ≤ n/(n−2); for generic K none for p ≤ q with some q > n/(n−2)). For n ≥ 3 the inequality itself is not proved there; it is posed as a question ("what is the maximal p_0(K) […]").
- S. Korry, Collect. Math. 52 (2001), 289–294: fixed points for balls exist in L^p if and only if n ≥ 3 and p > n/(n−2).
- J. Kinnunen, O. Martio, Maximal operator and superharmonicity (in the proceedings Function Spaces, Differential Operators and Nonlinear Analysis, Prague 2000; only the zbMATH review was read): the limit of the iterates of the centered operator for balls is the least superharmonic majorant.
- W.-Y. Pan, X.-H. Dong, arXiv:2210.00526v1 and arXiv:2211.15147v1: uncentered operators for measures. A. K. Lerner, arXiv:2601.19272v1 (Bull. London Math. Soc. 2026): restricted reverse weak type bounds, uncentered.
- J. Madrid, arXiv:2609.12440v2, and V. Ciccone, M. Hormozi, J. Madrid, J. Niksiński, B. Wróbel, arXiv:2610.10247v1; V. Ciccone, B. Wróbel, arXiv:2509.13791v2, arXiv:2607.06041v1: *upper* norms of centered maximal operators; no lower bounds of Lerner type.

*Searches (21 December 2026).* Two citation databases (OpenAlex and a second one), all works citing Zbarsky (2 and 2), Ivanisvili–Zbarsky (3 and 4), Pérez Lázaro (1 and 2), Ivanisvili–Jaye–Nazarov (5 and 8), Korry (13), Martín–Soria 2006 (6), Colzani–Pérez Lázaro 2010 (5), Lerner 2010 (35), Pan–Dong (0); arXiv full-text and abstract searches for
"fixed points" + "maximal operator", "centered maximal" + "lower bound", "centered" + "norm" + "Hardy–Littlewood maximal operator"; general web searches. None of the works found treats Lerner's inequality for the centered operator in dimension n ≥ 3 beyond p close to 1.

*Verdict.* Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 2(a): NEW AS FAR AS WE CAN TELL. Theorem 2(b): the inequality is KNOWN (Pérez Lázaro n = 1; Zbarsky n = 1, 2); the independence of the constant of K for n = 2 is NEW AS FAR AS WE CAN TELL. Lemma (sets): NEW AS FAR AS WE CAN TELL; it is a quantitative form of classical potential theory
(a set of measure m|B| in the unit ball has Newtonian capacity ≥ cm^{(n−2)/n}). Section 9(b): project's earlier note.

*Credit for the method.* The reduction from iterates to one application (Lemma 4.1) is taken from Ivanisvili–Zbarsky and Zbarsky (end of the proof of his Theorem 1); working with level sets and with balls of prescribed average goes back to Ivanisvili–Jaye–Nazarov; the use of lim M_0^N 1_B is in Zbarsky and Korry. The new points are: maximal balls of a *small* density
1/M, with M → ∞ (this produces the factor M in the measure), and the uniform lower bound c M^{−(n−2)/n} for finitely many iterates on such balls, for arbitrary sets of density 1/M (Lemmas 6.2 and 7.1).

## 14. The steps an auditor should attack hardest

1. Lemma 7.1 (six lines; everything rests on it): the induction uses V_{j+1} ≤ V_N ≤ D on E' and V_{j+1} = TV_j off E'.
2. Lemma 6.2, especially the claim that all constants depend only on n, uniformly in the body K and in j ≥ 1; the decay estimate outside S and the support function estimate.
3. Proposition 7.2: s^{−n}|E'| = |K| in the upper bound (this is why s = m^{1/n}), and the count of j ∈ [J,2J] in the lower bound; the value of N depends only on n and m.
4. Lemma 5.1: exact density 1/M of the chosen sets, and the inequality |E ∩ 5B_i| < 5ⁿ|B_i|/M.
5. The covariance step: Proposition 7.2 is applied to E ∩ B_i after a dilation and, for general K, after a linear map; E_λ is an arbitrary set of finite measure.
6. Constants: B_{n,p} in 3.5 and N(n,M) do not depend on K, hence C(n,p) does not.

## 15. Proposed sheet text (LaTeX)

```latex
\begin{theorem*}
Let $K\subset\R^n$ be a centrally symmetric convex body and let $M_0f(x)=\sup_{r>0}|rK|^{-1}\int_{x+rK}f$. Suppose that
$n\ge3$ and $1<p<\frac n{n-2}$, or $n\in\{1,2\}$ and $1<p<\infty$. Then there is a constant $C=C(n,p)$, independent of $K$, such that
\[
\|f\|_p\le C\,\|M_0f-f\|_p\qquad\text{for all }0\le f\in L^p(\R^n),
\]
and therefore $\|M_0f\|_p\ge(1+C^{-p})^{1/p}\|f\|_p$. For balls and $n\ge3$ the range $p<\frac n{n-2}$ is sharp.
\end{theorem*}

\noindent\emph{Proof in brief ($n\ge3$).} (1) By sublinearity $M_0^Nf\le f+\sum_{i<N}M_0^i(M_0f-f)$, so it is enough to find $N=N(n,p)$ with
$\|M_0^Nf\|_p\ge2\|f\|_p$. (2) By the layer-cake formula this follows, for large $M$, from the estimate
\[
|\{M_0^N1_E\ge c_0M^{-(n-2)/n}\}|\ge c_0M|E|\qquad(0<|E|<\infty,\ N=N(n,M)),
\]
because $1-p\frac{n-2}n>0$. (3) For almost every $x\in E$ take the largest ball $x+\rho K$ in which $E$ has density $1/M$. By Vitali's lemma there are
disjoint balls $B_i$ of this kind with $\sum|B_i|\ge5^{-n}M|E|$. (4) In such a ball, rescaled to $K$, let $E'=E\cap K$, $m=1/M$, $s=m^{1/n}$, let $T$ be the average
over $x+sK$ and $V_N=\sum_{j\le N}T^j1_{E'}$. By induction $M_0^N1_{E'}\ge V_N/\sup V_N$. The convolution powers of the uniform density $k$ on $K$
(in a suitable position) satisfy $k^{(j)}\le C_1j^{-n/2}$ everywhere and $k^{(j)}\ge c_1j^{-n/2}$ on $\{|z|\le c_2\sqrt j\}$, with constants that depend only on $n$, because
they are even and log-concave with covariance comparable to $jI$. Hence $\sup V_N\le C$ (here $n\ge3$ is used) and $V_N\ge cs^{-2}m=cm^{(n-2)/n}$ on $K$ for
$N\approx s^{-2}$. For $n\le2$ one takes $s=1$, $N\to\infty$, and gets $M_0^N1_{E'}\ge c$ on $K$. \qed

\noindent\emph{Novelty and credit.} The question for $n\ge3$ is from \cite{IJN13}; see also \cite{IZ,Zb}. For $n=1$ the inequality is due to P\'erez L\'azaro \cite{PL}, for $n=1,2$ to
Zbarsky \cite{Zb} (with a constant depending on $K$). The reduction (1) is from \cite{IZ,Zb}. The range $1<p<\frac n{n-2}$ for $n\ge3$ and the independence of $K$ are new as far as we can tell.

\noindent\emph{What remains.} For $K$ other than balls the supremum $p_0(K)\ge\frac n{n-2}$ of the admissible exponents is not known.
```

Bibliography entries needed: [IJN13], [IJN17], [Ko], [IZ], [PL], [Zb] as in the sheet; for the Prékopa–Leindler inequality: A. Prékopa, Logarithmic concave measures with application to stochastic programming, Acta Sci. Math. (Szeged) 32 (1971), 301–316; L. Leindler, On a certain converse of Hölder's inequality II,
Acta Sci. Math. (Szeged) 33 (1972), 217–223; A. Prékopa, On logarithmic concave measures and functions, Acta Sci. Math. (Szeged) 34 (1973), 335–343.

---

## Errata after the audit (21 December 2026, 21:51 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found no mathematical error. The text above is unchanged (md5 before this section: e2deacdf0179d8086d08aee151eef621); it is to be read with the following corrections.
The status line "not yet audited" is superseded by `AUDIT.md`.

- **E1 (F1 of the audit).** Lines 9, 20, 30, 40, 50, 60, 70, 79, 89, 98, 108, 117, 127, 137, 147, 157, 168, 178, 189, 199, 210, 221, 231, 241 and 250 of this file begin with a stray line number and a bar ("    10|", …). These are not part of the text or of the formulas.
- **E2 (F2).** "Bodies K other than balls" in the status paragraph, in Section 12 ("What stays open") and in the LaTeX text of Section 15 ("What remains") must read "bodies K other than ellipsoids, n ≥ 3": by 3.4 everything proved for balls holds for all their linear images.
- **E3 (F3).** Section 13, "Credit for the method": S. Korry does not iterate M_0; he uses superharmonicity and the maximum principle. The limit of the iterates is used by Zbarsky. That for balls it is the least superharmonic (almost everywhere) majorant is a theorem of J. Kinnunen and O. Martio
  (*Maximal operator and superharmonicity*, Theorem 2.5), who credit P. Koosis for continuous functions in the plane.
- **E4 (F4).** Section 13: to the works that cite both papers of Zbarsky add J. Wu, arXiv:2612.32660v1 (19 December 2026); it concerns upper norms for radii in a short interval and cites them only in passing. To the background on fixed points add J. Martín and J. Soria, Ann. Acad. Sci. Fenn. Math. 31 (2006), 39–46
  (arXiv:math/0409017), Theorem 3.5: a rearrangement invariant space contains a nonconstant fixed point of M_0 (balls) if and only if n ≥ 3 and it contains L^{n/(n−2),∞} ∩ L^∞.
- **E5 (F5).** For n = 1 every body is a multiple of one interval, so the independence of K is trivial there; it has content for n ≥ 2. For signed or complex f also the stronger inequality holds: ‖f‖_p ≤ C‖M_0|f| − f‖_p, because |M_0|f| − f| ≥ M_0|f| − |f| ≥ 0 a.e.
- **E6 (F2, F6).** The LaTeX text of Section 15 was not copied to the sheet N023 word for word. The sheet contains the same theorem; for balls it uses the shorter proof of the blind reconstruction (averages over the heat kernel instead of the averages A_s), and for other bodies Lemmas 6.2 and 7.1 of this file.
- **E7 (credit, n = 2; added 21 December 2026, 23:31 PT).** The independence of K for n = 2 is not a new result of Theorem 2(b): it follows from Zbarsky's Theorem 1 by compactness. If K_0 ⊂ K ⊂ (1+η)K_0, then M_0^{(K)}f ≥ (1+η)^{−n}M_0^{(K_0)}f and M_0^{(K_0)}f ≥ (1+η)^{−n}M_0^{(K)}f. So the best constant in
  Lerner's inequality depends continuously on K; it is invariant under linear maps, and the bodies modulo linear maps form a compact space (John). Hence a positive ε(K,p) for every K gives a positive infimum over K. This corrects the verdict on Theorem 2(b) in Section 13 and the credit sentence in Section 15 (see also Section 12), and supersedes the remark on n ≥ 2 in E5.
  Theorem 1 for p close to 1 was known as well (Ivanisvili–Zbarsky, Zbarsky); new is the whole range 1 < p < n/(n−2) for n ≥ 3.
