Curated by Paata Ivanisvili

# N017, Part B: degenerate kernels (one Riesz transform), p = 2. A necessary and sufficient condition for arbitrary measures

Constructor A. Started Wednesday 30 December 2026. `constructor_A.md` (frozen) is not used in Part B1. [S] = `targets/two-weight-general-kernels/constructor_S.md` (frozen, audited), Theorem 1 for matrix measures.

## B1.0. Claims

n ≥ 1, m ≥ 0 are integers, σ, w locally finite positive Borel measures on ℝⁿ. Cubes, χ, truncations as in Part A: for a kernel k, k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), k(x,x) = 0, T_{a,b}f(x) = ∫k_{a,b}(x,y)f(y)dσ(y), T*_{a,b}g(y) = ∫\overline{k_{a,b}(x,y)}g(x)dw(x).

**Kernels.** k(x,y) = P(x,y)K(x,y), where
  P(x,y) = Σ_{j=1}^ra_j(x)\overline{b_j(y)}, a_j, b_j polynomials with complex coefficients, (1)
  |D_x^iK(x,y)|+|D_y^iK(x,y)| ≤ C₀|x−y|^{−n−m−i}, 0 ≤ i ≤ n+m+1 (derivatives continuous for x ≠ y; values in ℂ or ℂ^q). (2)
K is *non-degenerate* if |K(x,y)| ≥ c₀|x−y|^{−n−m} for x ≠ y. P may vanish anywhere. We only assume
  P(t,t) = 0 for every common point mass t of σ and w. (3)

**Tests.** 𝒫_b = {Σ_jb_jp_j : p_j polynomials of degree ≤ n+m}, 𝒫_a = {Σ_ja_jp_j : deg p_j ≤ n+m}. 𝓑 is the least constant with ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ 𝓑‖1_Rq‖_{L²(σ)} for all cubes R, q ∈ 𝒫_b and 0 < a < b, 𝓑* the least constant with ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ 𝓑*‖1_Rq‖_{L²(w)} for all R, q ∈ 𝒫_a, a, b.
**Replacement for A₂.**
  𝒜_P² = sup_R∫_R∫_{ℝⁿ}|P(x,y)|²(ℓ(R)+|y−c_R|)^{−2n−2m}dσ(y)dw(x)+sup_R∫_R∫_{ℝⁿ}|P(x,y)|²(ℓ(R)+|x−c_R|)^{−2n−2m}dw(x)dσ(y).

> **Theorem B1.** (i) ‖T_{a,b}‖_{L²(σ)→L²(w)} ≤ C(𝒜_P+𝓑+𝓑*), C = C(n,m,r,q,C₀,χ), for every K with (2).
> (ii) If K is non-degenerate, then 𝒜_P ≤ C(𝓑+𝓑*), and therefore sup_{a,b}‖T_{a,b}‖ ≈ 𝓑+𝓑*, with constants C(n,m,r,q,C₀,c₀,χ). In particular the condition 𝒜_P < ∞ is necessary.
> The constants do not depend on the coefficients of P.

> **Corollary B2 (one Riesz transform).** Let k(x,y) = (x_i−y_i)/|x−y|^{n+1}. For ALL pairs σ, w (common point masses allowed) the truncations are uniformly bounded from L²(σ) to L²(w) if and only if, uniformly in a, b, for all cubes R and all polynomials q of degree ≤ n+2
>   ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ C‖1_Rq‖_{L²(σ)} and ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ C‖1_Rq‖_{L²(w)}.
> The A₂ condition is not necessary; the condition that takes its place, and is necessary, is
>   sup_R∫_R∫_{ℝⁿ}(x_i−y_i)²(ℓ(R)+|y−c_R|)^{−2n−2}dσ(y)dw(x) < ∞ and its dual.

> **Corollary B3.** The same (degree ≤ n+2m) holds for k(x,y) = Ω_m(x−y)Ω′((x−y)/|x−y|)|x−y|^{−n−m}, Ω_m ≢ 0 any homogeneous polynomial of degree m ≥ 1 and Ω′ ∈ C^∞(S^{n−1}) without zeros: Riesz transforms of every order, and for n = 2 every even or odd Ω ∈ C^∞(S¹) all of whose zeros have finite order.

*Proof of the corollaries.* B2: m = 1, r = 2, a = (x_i,−1), b = (1,y_i), P(x,y) = x_i−y_i, P(t,t) = 0, K = |x−y|^{−n−1}; the functions in 𝒫_b, 𝒫_a are polynomials of degree ≤ n+2. B3: expand Ω_m(x−y) in monomials of x and y; r ≤ C(n,m), degree ≤ n+2m, K = Ω′|x−y|^{−n−m}. If n = 2 and Ω is even or odd with zeros of finite order, the zeros are ±θ_1, …, ±θ_s, and ±θ_i have the same order m_i; Ω divided by Π(x·θ_i^⊥)^{m_i} (restricted to S¹) is smooth without zeros. ∎

## B1.1. The idea

T f(x) = ∫K(x,y)P(x,y)f(y)dσ(y) is the scalar kernel K, of order n+m, between two matrix measures of rank one. A kernel of order n+m > n is admissible, because ℝⁿ can be considered as a subspace of ℝ^{n+m}. The degeneracy of k has disappeared: K has no zeros, and the A₂ condition for the matrix measures is 𝒜_P.

## B1.2. Proof of (i)

Let a(x), b(y) ∈ ℂʳ be the columns (a_j(x)), (b_j(y)); P(x,y) = a(x)^T\overline{b(y)}. Define r×r matrix measures (positive semidefinite, locally finite)
  dΣ(y) = \overline{b(y)}b(y)^Tdσ(y), dW(x) = \overline{a(x)}a(x)^Tdw(x).
For F: ℝⁿ → ℂʳ put f = b^TF. Then ⟨dΣF,F⟩ = |b^TF|²dσ, so ‖F‖_Σ = ‖f‖_{L²(σ)}, and
  T_{a,b}f(x) = ∫K_{a,b}(x,y)a(x)^T\overline{b(y)}b(y)^TF(y)dσ(y) = a(x)^TG(x), G(x) = ∫K_{a,b}(x,y)dΣ(y)F(y), ‖T_{a,b}f‖_{L²(w)} = ‖G‖_W. (4)
Every f ∈ L²(σ) that vanishes on {b = 0} has the form b^TF, F = \overline{b}f/|b|², and T_{a,b}f does not depend on f|_{{b=0}}. So ‖T_{a,b}‖_{L²(σ)→L²(w)} is the norm of the operator with the scalar kernel K_{a,b} from L²(Σ) to L²(W). (If q > 1, treat the components of K separately.)
Consider Σ, W as measures on ℝ^{n+m} that live on ℝⁿ×{0}, and extend the kernel: for X = (x,x′), Y = (y,y′) ∈ ℝⁿ×ℝ^m, X ≠ Y,
  K̂_{a,b}(X,Y) = K_{a,b}(x,y)χ(4|x−y|/|x′−y′|) (= K_{a,b}(x,y) if x′ = y′; = 0 if x = y). (5)
On the support |x−y| ≥ |x′−y′|/4, so |x−y| ≤ |X−Y| ≤ 5|x−y|; the second factor is homogeneous of degree 0 and equals 1 for |x′−y′| ≤ 2|x−y|. Hence K̂_{a,b} is bounded, has bounded range, and |D_X^iK̂_{a,b}|+|D_Y^iK̂_{a,b}| ≤ C|X−Y|^{−n−m−i}, 0 ≤ i ≤ n+m+1, C independent of a, b. A cube Q of ℝ^{n+m} meets ℝⁿ×{0} in ∅ or in a cube R with ℓ(R) = ℓ(Q), |c_R−c_Q| ≤ Cℓ(Q). [S], Theorem 1 in dimension n+m gives
  ‖T_{a,b}‖ ≤ C(𝒜(Σ,W)+𝓑(Σ,W)+𝓑*(Σ,W)).
*The constants.* tr(\overline{a}a^T\overline{b}b^T) = |a^T\overline{b}|² = |P(x,y)|², so 𝒜(Σ,W) ≤ C𝒜_P. The tests of [S] are made on 1_Qp with ℂʳ-valued polynomials p of degree ≤ n+m in ℝ^{n+m}; on ℝⁿ×{0} they are polynomials of degree ≤ n+m in x, and by (4) they are the tests of T_{a,b} on 1_Rb^Tp, b^Tp ∈ 𝒫_b. In the same way the dual tests are those of T*_{a,b} on 1_Ra^Tp. So 𝓑(Σ,W) ≤ 𝓑, 𝓑*(Σ,W) ≤ 𝓑*. ∎

## B1.3. Proof of (ii)

Let K be non-degenerate and 𝓑+𝓑* < ∞. The upper bound follows from (i) as soon as 𝒜_P ≤ C(𝓑+𝓑*), and the lower bound 𝓑+𝓑* ≤ 2sup‖T_{a,b}‖ is trivial.

*Step 1. For every cube S*
  ∫_{|x−c_S|≥Λ₀ℓ(S)}|x−c_S|^{−2n−2m}∫_S|P(x,y)|²dσ(y)dw(x) ≤ C𝓑², Λ₀ = Λ₀(n,m,r,C₀,c₀). (6)
Let M = Σ(S) = ∫_S\overline{b}b^Tdσ. Choose e_1, …, e_{r′} ∈ ℂʳ, r′ = rank M, such that the vectors M^{1/2}e_i are an orthonormal basis of ran M. Then e_i^*Me_i = 1 and Σ_iMe_ie_i^*M = M. Put f_i = 1_Sb^Te_i; ‖f_i‖²_{L²(σ)} = e_i^*Me_i = 1, and b^Te_i ∈ 𝒫_b. Let Λ₀ℓ(S) ≤ |x−c_S| ≤ ϱ, and let a be so small and b so large that K_{a,b}(x,y) = K(x,y) for these x and y ∈ S. With K₀ = K(x,c_S) and ε = CΛ₀^{−1} we have |K(x,y)−K₀| ≤ ε|K₀| for y ∈ S, by (2) and the lower bound for |K|. So
  |T_{a,b}f_i(x)| = |a(x)^T∫_SK(x,y)\overline{b}b^Te_idσ| ≥ |K₀|(|a(x)^TMe_i|−ε∫_S|P(x,y)||b(y)^Te_i|dσ(y)) ≥ |K₀|(|a(x)^TMe_i|−ε(∫_S|P(x,y)|²dσ(y))^{1/2}).
Since Σ_i|a^TMe_i|² = a^TM\overline{a} = ∫_S|P(x,y)|²dσ(y), we get for rε² ≤ ¼
  Σ_i|T_{a,b}f_i(x)|² ≥ |K₀|²(½−rε²)∫_S|P(x,y)|²dσ(y) ≥ ¼c₀²|x−c_S|^{−2n−2m}∫_S|P(x,y)|²dσ(y).
Integrate over x with respect to w; the left side gives at most r𝓑². Let ϱ → ∞. In the same way, with W and T*_{a,b},
  ∫_{|y−c_S|≥Λ₀ℓ(S)}|y−c_S|^{−2n−2m}∫_S|P(x,y)|²dw(x)dσ(y) ≤ C𝓑*². (6*)

*Step 2. For every cube R* ∫_R∫_R|P(x,y)|²dσ(y)dw(x) ≤ C𝓑²ℓ(R)^{2n+2m}. (7)
We may assume Λ₀ ≥ 2√n. Let x, y ∈ R, x ≠ y, and let S be the largest dyadic subcube of R (R itself allowed) with y ∈ S and |x−c_S| ≥ Λ₀ℓ(S). It exists, because x ≠ y, and S ≠ R. For its parent |x−c_{Ŝ}| < Λ₀ℓ(Ŝ), so Λ₀ℓ(S) ≤ |x−c_S| ≤ 3Λ₀ℓ(S). By (6) the set of the pairs that belong to a given S contributes at most C𝓑²ℓ(S)^{2n+2m} to (7), and there are 2^{jn} cubes S with ℓ(S) = 2^{−j}ℓ(R). The sum is ≤ C𝓑²ℓ(R)^{2n+2m}Σ_j2^{jn−j(2n+2m)}. The pairs x = y contribute Σ_t|P(t,t)|²σ({t})w({t}) = 0 by (3).

*Step 3.* In ∫_R∫|P|²(ℓ(R)+|y−c_R|)^{−2n−2m}dσdw the points y with |y−c_R| ≥ Λ₀ℓ(R) contribute at most C𝓑*² by (6*) for S = R, and the points y with |y−c_R| < Λ₀ℓ(R) at most C𝓑² by (7) for the cube with centre c_R and side 2Λ₀ℓ(R). The other half of 𝒜_P is estimated in the same way with (6) and (7). ∎

*Remark (what the condition 𝒜_P says for one Riesz transform).* On pairs of cubes R, S of side l at distance ~ l it says ∫_R∫_S(x_i−y_i)²dσdw ≤ Cl^{2n+2}: with the means c, c′ and the variances V_w, V_σ of the i-th coordinate, w(R)σ(S)((c−c′)²+V_w+V_σ) ≤ Cl^{2n+2}. So A₂ may fail only as far as both measures concentrate on the same thin slab x_i ≈ const.

## B1.4. Ledger, sources, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Theorem B1 (kernels P·K, p = 2, arbitrary measures) | proved | [S], Theorem 1 (matrix measures; audited: valid) |
| Corollary B2 (one Riesz transform, every n) | proved | Theorem B1 |
| Corollary B3 (symbols Ω_mΩ′; n = 2: even or odd symbols with zeros of finite order) | proved | Theorem B1 |
| symbols with one-sided zeros (Ω(θ₀) = 0 ≠ Ω(−θ₀)), zeros of infinite order; p ≠ 2 | NOT claimed | – |

*Consistency with the sheet.* Theorem (uncond)(iii) (A₂ is not necessary if Ω has a zero): the measures there satisfy 𝒜_P < ∞. Theorem (uncond)(iv) (a smooth kernel for which all tests on polynomials hold but T is unbounded): that kernel is Σλ_j^{−j}sin(λ_jx_1)sin(λ_jy_1)ψψ; it is not of the form P·K with K non-degenerate, and r is not bounded.
*Sources.* Tests on polynomials for general kernels: Li, Shen, Volberg and Wick (arXiv:2612.32079, unrefereed, not used) and [S]. The observation that a kernel P·K with a polynomial P is a scalar kernel between matrix measures of rank one, which turns the zeros of the symbol into matrix structure, and Theorem B1 are new as far as we can tell (short search, 30 December 2026: the literature has the vector of Riesz transforms, and single Riesz transforms only for doubling measures).
*Points to attack.* (1) The order of K is n+m > n: the use of [S] in ℝ^{n+m} for measures on ℝⁿ×{0}, and the extension (5) of the kernel. (2) (4): complex conjugates in Σ and W; f on the set {b = 0}. (3) Step 1: e_i depends on S, but only the number r of tests enters. (4) (3): common point masses do no harm, because P(t,t) = 0. (5) The tests are global (output on all of ℝⁿ).

*Proposed text for the sheet (LaTeX).*
```latex
\begin{theorem}[one Riesz transform, $p=2$]\label{t:oneR}
Let $\sigma,w$ be any positive locally finite measures on $\R^n$ and $k(x,y)=\Omega_m(x-y)\,\Omega'(\frac{x-y}{|x-y|})\,|x-y|^{-n-m}$, where $\Omega_m\not\equiv0$ is a homogeneous polynomial of degree $m\ge1$ and $\Omega'\in C^\infty(S^{n-1})$ has no zeros; for example $k=(x_i-y_i)/|x-y|^{n+1}$. Then the $T_{a,b}$ are uniformly bounded from $L^2(\sigma)$ to $L^2(w)$ if and only if, uniformly in $a,b$, for all cubes $R$ and all polynomials $q$ of degree at most $n+2m$,
\[
\|T_{a,b}(\mathbf 1_Rq)\|_{L^2(w)}\le C\|\mathbf 1_Rq\|_{L^2(\sigma)}\quad\text{and}\quad \|T^*_{a,b}(\mathbf 1_Rq)\|_{L^2(\sigma)}\le C\|\mathbf 1_Rq\|_{L^2(w)} .
\]
The following condition, together with its dual, is necessary and takes the place of $A_2$:
\[
\sup_R\int_R\int_{\R^n}\frac{|\Omega_m(x-y)|^2}{(\ell(R)+|y-c_R|)^{2n+2m}}\,d\sigma(y)\,dw(x)<\infty .
\]
\end{theorem}
\noindent\emph{Idea.} Write $\Omega_m(x-y)=\sum_ja_j(x)b_j(y)$. Then $T$ is the operator with the kernel $\Omega'(\cdot)|x-y|^{-n-m}$, which has no zeros, between the matrix measures $bb^{T}d\sigma$ and $aa^{T}dw$, and Theorem~\ref{t:H} for matrix measures applies.
```
