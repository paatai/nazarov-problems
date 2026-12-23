Curated by Paata Ivanisvili

# N112 (Problem 5 of Busemann and Petty) in ℝ³: a one-sided curvature criterion, a new bound for the constant, and finiteness of the symmetry group

**Target:** busemann-petty-5-r3. **Constructor pass A.** 22 December 2026 (PT), started 10:26 PT.

**STATUS: PARTIAL. Problem 5 in ℝ³ is NOT solved here.** Proved are four statements about all solutions K = −K ⊂ ℝ³ of h_K(u)|K∩u^⊥| = C, without smallness or symmetry assumptions. The exact obstruction to a full proof and the best candidates for an inequality that would finish it are in `NOTE.md`.

## 0. Claims

Notation. |·| is the volume in the respective dimension, du the Lebesgue measure on S² (total mass 4π), h = h_K, ρ = ρ_K, A_K(u) = |K∩u^⊥|, S_K the surface area measure, K = −K ⊂ ℝ³ a convex body with interior points. A *solution* is such a body with
    10|
(1) h_K(u)A_K(u) = C for all u ∈ S².

If S_K = f_K du is absolutely continuous, put F_K(u) = π²C^{−2}f_K(u)h_K(u)⁴ for a solution K. This function does not change under linear maps, that is F_{TK}(v) = F_K(u) for v ∥ T^{−t}u, and F_K = 1 for ellipsoids. If ∂K is C² with positive Gauss curvature κ, then 1/F_K = (C/π)²κ(x)/⟨x,ν(x)⟩⁴ at the point x with the normal ν(x) = u.

> **Theorem A (one-sided curvature criterion).** Let K be a solution, let S_K be absolutely continuous, and let F_K ≤ 3/2 almost everywhere. Then K is an ellipsoid. In particular: a solution with a C² boundary and
> κ(x) ≥ (2/3)·(π/C)²·⟨x,ν(x)⟩⁴ for all x ∈ ∂K
> is an ellipsoid (for ellipsoids κ(x) = (π/C)²⟨x,ν(x)⟩⁴).
>
    20|> **Theorem B (bounds for the constant).** (B1) Let n ≥ 2 and g_n = (2+(n−1)√(n+2))/(2(n+1)). For every origin-symmetric convex body K ⊂ ℝⁿ, min_uh_K(u)|K∩u^⊥| ≤ g_n|K|. For n = 3 this is ((1+√5)/4)|K| = 0.80901…·|K|; for n = 2 it is ⅔|K|, with equality for the regular hexagon. (B2) Every solution K ⊂ ℝ³ satisfies ¾|K| ≤ C < ((1+√5)/4)|K|. (B3) For every solution K ⊂ ℝ³ there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ 1.285·𝓔.
>
> **Theorem C (symmetries).** There is an absolute constant N₀ such that for every solution K ⊂ ℝ³ that is not an ellipsoid the group {T ∈ GL(3): TK = K} is finite and has at most N₀ elements.
>
> **Proposition D (necessary conditions).** Let K be a solution. (D1) I(K°) ⊂ ΠK° ⊂ (π²/C)K, hence C²|K°| ≤ π²|K|, with equality only for ellipsoids. (D2) The mean of F_K with respect to h_K^{−3}du/(3|K°|) is π²|K|/(C²|K°|) ≥ 1. (D3) If S_K is isotropic (every K has such a linear image), then ∬|⟨u,v⟩|dS_K(u)dS_K(v) ≥ ½S_K(S²)², with equality only for ellipsoids.

So for a solution that is not an ellipsoid F_K has a mean ≥ 1 and an essential supremum > 3/2: it must have regions with small curvature.

**Not claimed:** Problem 5 in ℝ³; the value of N₀; that the constants 3/2, 1.285 or (1+√5)/4 are best possible.
    30|
## Claim ledger

| item | status |
|---|---|
| Theorem A | [proved], Section 3; uses (B3) |
| Theorem B | [proved], Section 2; the lower bound in (B2) is on the sheet N112, item (x)(d) (Fei's inequality) |
| Theorem C | [proved], Section 4; uses the theorem on bodies of revolution (sheet, item (viii)) and the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin |
| Proposition D | [proved], Section 5 |
| Section 6 (tests) | [numerical], not used |

---
    40|
## 1. Conventions

σ = du/4π, E = mean with respect to σ. E_w means that the variable is a radial direction w: x = ρ(w)w ∈ ∂K, and E_u that it is a normal direction u: x(u) = ∇h(u) is the point of ∂K with the normal u (it is unique for almost all u). α is the angle between a boundary point x and its normal u; cos α = h(u)/|x|. t = tan α. On S², with the gradient ∇ of S²,

(1.1) |∇ρ(w)| = ρ(w)tan α, |∇h(u)| = h(u)tan α.

R f(u) is the mean of f over S²∩u^⊥. f_k is the part of f of degree k. R f_k = λ_kf_k, λ_k = P_k(0) for even k: λ₂ = −1/2, λ₄ = 3/8, λ₆ = −5/16, and |λ_k| decreases. So −5/16 ≤ λ_k ≤ 3/8 for all even k ≥ 4. ‖f‖² = Ef².

Put Y = ρ² and X = RY. Then A_K = πX, and (1) reads X = c/h with c = C/π. Both functions are Lipschitz.
    50|
**Lemma 1.** Let K be a solution. Then E⟨∇X,∇Y⟩ ≤ 0.
*Proof.* For almost every w ∈ S² both h and ρ are differentiable at w. Let x = h(w)w+∇h(w) ∈ K be the point with the normal w, and ξ = ρ^{−1}w−ρ^{−2}∇ρ the gradient at w of the gauge of K; ξ ∈ K°. So 1 ≥ ⟨x,ξ⟩ = h/ρ−ρ^{−2}⟨∇h,∇ρ⟩, that is ⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0. Now ∇X = −ch^{−2}∇h and ∇Y = 2ρ∇ρ. ∎
(This pointwise inequality is Proposition 2 of `targets/busemann-petty-5-linear/constructor_A.md`.)

## 2. Proof of Theorem B

**2.1. A polynomial.** Let n ≥ 2, t₀ = (n+2)^{−1/2}, b = 1+2t₀, a₄ = −1/(2t₀(1+t₀)²) and p(t) = t−a₄(t−t₀)²(1−t)(t+b). The coefficients of t³ and of t in p vanish [t³: −a₄(1−b+2t₀) = 0; t: 1−a₄(t₀²(1−b)−2t₀b) = 1+2a₄t₀(1+t₀)² = 0]. So p(t) = a₀+a₂t²+a₄t⁴ is even, and p(t) ≥ |t| on [−1,1], with equality only for |t| ∈ {t₀,1}. Let p = p₀+p₂G₂+p₄G₄ be the expansion in the Gegenbauer (zonal) polynomials of ℝⁿ of degrees 0, 2, 4 with G_k(1) = 1. Then p₄ < 0, because a₄ < 0. The means of t², t⁴ over S^{n−1} are 1/n and 3/(n(n+2)), and a₀ = −a₄t₀²b, a₂ = −a₄(1+2t₀+3t₀²); this gives

p₀ = a₀+a₂/n+3a₄/(n(n+2)) = (2+(n−1)√(n+2))/(n(n+1)) = (2/n)g_n.

**Lemma 2** (König, Lewis, Lin 1983; König, Tomczak-Jaegermann 1992, in the theory of projection constants). *If μ is a probability measure on S^{n−1} with ∫⟨u,v⟩²dμ(v) = 1/n for all u ∈ S^{n−1}, then ∬|⟨u,v⟩|dμdμ ≤ p₀.*
*Proof.* ∬|⟨u,v⟩| ≤ ∬p(⟨u,v⟩) = p₀+p₂∬G₂+p₄∬G₄; ∬G₂dμdμ = 0 by isotropy, ∬G₄dμdμ ≥ 0 by the addition theorem, p₄ < 0. ∎

**2.2. Proof of (B1).** Let K = −K ⊂ ℝⁿ be a convex body, A_K(u) = |K∩u^⊥|, m = min_uh_KA_K. m/|K| does not change under linear maps [A_K(ξ) := |ξ|^{−1}|K∩ξ^⊥| = ∫_Kδ(⟨ξ,y⟩)dy satisfies A_{TK}(ξ) = |det T|A_K(T^tξ), and h_{TK}(ξ) = h_K(T^tξ)]. So we may assume that S_K is isotropic: ∫⟨u,v⟩²dS_K(v) = S/n for all u ∈ S^{n−1}, S = S_K(S^{n−1}) (Petty 1961: this holds for the image of smallest surface area among the volume preserving linear images). A_K(u) ≤ |K|u^⊥| = ½∫|⟨u,v⟩|dS_K(v), A_K ≥ m/h_K, and by the Cauchy–Schwarz inequality S² ≤ ∫h_KdS_K∫h_K^{−1}dS_K = n|K|∫h_K^{−1}dS_K. Hence

(2.1) mS²/(n|K|) ≤ m∫h_K^{−1}dS_K ≤ ∫A_KdS_K ≤ ½∬|⟨u,v⟩|dS_KdS_K ≤ ½p₀S²,

that is m ≤ (n/2)p₀|K| = g_n|K|. For n = 2 and the regular hexagon with circumradius 1: |K| = 3√3/2, and hA_K = (√3/2)·2 = √3 = ⅔|K| at the normals of the sides; elsewhere hA_K is not smaller, since by 4.2 of `targets/busemann-petty-5-reductions/constructor_A.md` the minimum is attained at a normal of a side (the proof holds in every dimension). ∎

**2.3. Proof of (B2).** For a solution m = C. If C = (3/2)p₀|K|, then |⟨u,v⟩| = p(⟨u,v⟩) for S_K⊗S_K-almost all pairs, so |⟨u,v⟩| ∈ {1,1/√5} for all u,v in the support of S_K; then the support is finite and K is a polytope. But no polytope is a solution (sheet N112, item (i)). This proves the upper bound in (B2). (In the same way C < g_n|K| for solutions in ℝⁿ, n ≥ 3.) The lower bound is item (x)(d) of the sheet (Fei's inequality, unrefereed, proof checked by us).

**2.4. Proof of (B3).** This is the proof of `targets/busemann-petty-5-reductions/constructor_A2.md`, 2.2, with the better bound for γ = C/|K|. There: Q(u) = |K|^{−1}∫_K⟨x,u⟩²dx satisfies Q/m₊ ≤ h_K² ≤ Q/m₋ with numbers m_±(γ), and m₊/m₋ = N(τ)/D(τ), where 1−τ+τ²/3 = 1/(2γ), N(τ) = 1/3−τ/2+τ²/5, D(τ) = 1/3−τ+(35/24)τ²−(6/5)τ³+(23/40)τ⁴−(3/20)τ⁵+τ⁶/60. γ < (1+√5)/4 gives 0 ≤ τ < τ₁ = 0.44923…. Let W = 1.649D−N. On [0,0.45] W″ ≥ 1.649(35/12−(36/5)τ+(69/10)τ²−3τ³)−2/5 > 0.92, W′(0.45) < −0.06 and W(τ₁) > 0 (rational arithmetic, `code_A/check_constants.py`). So W is decreasing and W ≥ W(τ₁) > 0 on [0,τ₁], and m₊/m₋ < 1.649 < 1.285². ∎

*What will be used:* after a linear map K is in isotropic position (Q is a multiple of |u|²), and then max h ≤ 1.285·min h.

## 3. Proof of Theorem A

F_K is invariant: for a solution, C(TK) = |det T|C(K), and f_K h_K⁴, extended to ℝ³∖0 as a function of degree 0, is multiplied by |det T|² (well known: h_KdS_K is the cone measure and h_K^{−3}du that of K°, and f_Kh_K⁴ is their quotient). So we may assume that K is in isotropic position. Put ω = 1.285, r = min h = min ρ, R₀ = max h = max ρ; R₀ ≤ ωr. The body may be multiplied by a constant.

**3.1. The part of degree 2.** ∫_K⟨x,u⟩²dx = (1/5)∫ρ⁵⟨w,u⟩²dw does not depend on u ∈ S², so (ρ⁵)₂ = 0. For b > 0 let G = Y−bρ⁵; then Y₂ = G₂. As a function of Y, G has the derivative 1−(5b/2)ρ³. ρ³ varies in an interval [r³,ω³r³]; choose b such that (5b/2)ρ³ ∈ [1−η,1+η] with η = (ω³−1)/(ω³+1). So G is a Lipschitz function of Y with the constant η, and with V = Var Y
    80|
(3.1) ‖Y₂‖² ≤ Var G ≤ η²V, η² < 0.1292.

[Var G = ½∬(G(w)−G(w′))².] Y is even, so ‖∇Y‖² = Σk(k+1)‖Y_k‖² ≥ 6‖Y₂‖²+20(V−‖Y₂‖²) ≥ (20−14η²)V, and

(3.2) ‖Y₂‖² ≤ η²(20−14η²)^{−1}‖∇Y‖².

**3.2. An upper bound for ‖∇X‖.** For even k ≥ 4 (λ_k−3/8)(λ_k+5/16) ≤ 0, i.e. λ_k² ≤ λ_k/16+15/128; for k = 2 λ₂²−λ₂/16−15/128 = 21/128. As X = RY, Lemma 1 and (3.2) give
    90|
‖∇X‖² = Σk(k+1)λ_k²‖Y_k‖² ≤ (1/16)E⟨∇X,∇Y⟩+(15/128)‖∇Y‖²+(21/128)·6‖Y₂‖² ≤ θ‖∇Y‖², θ = 15/128+(63/64)η²/(20−14η²) < 0.12418.

**3.3. A lower bound for ‖∇X‖.** Let F_K ≤ Θ, that is f_K ≤ Θc²h^{−4}. By (1.1) |∇Y|² = 4ρ⁴t². The surface element of ∂K at x = ρ(w)w is ρ²(cos α)^{−1}dw, so dw = hρ^{−3}dℋ²(x), and ∫_{∂K}g(x)dℋ²(x) = ∫g(x(u))f_K(u)du, because S_K is absolutely continuous [the set of the u with more than one point x has measure 0, hence also S_K-measure 0]. So, with |x(u)| = h sec α and sec α ≤ R₀/r ≤ ω,

‖∇Y‖² = (4/4π)∫|x(u)|h t²f_Kdu ≤ 4Θc²E_u[|x(u)|h^{−3}t²] ≤ 4Θω·E_u[c²h^{−2}t²] = 4Θω‖∇X‖²,

since |∇X| = c|∇h|/h² = ct/h.

**3.4.** Together ‖∇Y‖² ≤ 4ωθΘ‖∇Y‖², and 4ωθ·(3/2) < 0.958. So ∇Y = 0 for Θ = 3/2, ρ is constant, and K is a ball. ∎
   100|
*Remark.* For every solution, without any assumption on S_K, 3.2 says in isotropic position ∫ρ(w)⁴tan²α dw ≥ 2.01·(C/π)²∫h(u)^{−2}tan²α du. Convexity alone gives an inequality in the opposite direction, but with a factor close to 3 (`NOTE.md`, (3)). So the two inequalities do not contradict each other, and Theorem A needs its hypothesis on F_K.

## 4. Proof of Theorem C

For a solution K let K also denote its image in isotropic position with |K| = 1. By (B3) these bodies lie between two fixed balls. Each linear symmetry of K preserves the volume and the inertia form, so G(K) = {T: TK = K} ⊂ O(3); it is a closed subgroup.
If G(K) is infinite, it contains all rotations about some axis; then K is a body of revolution and an ellipsoid (sheet N112, item (viii)).
Suppose that there are solutions K_j, not ellipsoids, with |G(K_j)| → ∞. A finite subgroup of SO(3) with more than 60 elements is cyclic or dihedral. So G(K_j) contains a rotation of order m_j → ∞, and after a rotation of K_j its axis is e₃. By Blaschke's selection theorem K_j → K for a subsequence; K is a solution in isotropic position, because h and A_K depend continuously on K. For every angle β there are integers l_j with 2πl_j/m_j → β, so K is invariant under the rotation about e₃ by β. Hence K is an ellipsoid (item (viii)), and by isotropy a ball. By the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021), Theorem 1) K_j is an ellipsoid for large j, a contradiction. ∎
   110|
## 5. Proof of Proposition D

(D1) IK° ⊂ ΠK° holds for every symmetric convex body (sections are contained in projections). For u ∈ S² K°|u^⊥ is the polar body of K∩u^⊥ in u^⊥. By the Blaschke–Santaló inequality in the plane and (1) h_{ΠK°}(u) = |K°|u^⊥| ≤ π²/A_K(u) = (π²/C)h_K(u). So ΠK° ⊂ (π²/C)K. With polar coordinates and the self-adjointness of the spherical Radon transform
3C|K°| = ∫h_K^{−2}·Ch_K^{−1}du = ∫ρ_{K°}²A_Kdu = ∫ρ_K²A_{K°}du ≤ (π²/C)∫ρ_K³du = 3(π²/C)|K|.
In the case of equality |K°∩u^⊥| = |K°|u^⊥| for all u; then K° is an ellipsoid (Martini 1989, sheet N112, "Two reductions" (a)).
(D2) (3|K°|)^{−1}∫F_Kh^{−3}du = π²C^{−2}(3|K°|)^{−1}∫h dS_K = π²|K|/(C²|K°|), and (D1).
(D3) By (2.1) for a solution CS²/(3|K|) ≤ ½∬|⟨u,v⟩|dS_KdS_K, and C ≥ ¾|K| with equality only for ellipsoids. (For a ball there is equality: the mean of |⟨u,v⟩| is ½.) ∎

   120|## 6. Tests

`code_A/check_constants.py`: all numerical constants of Sections 2 and 3 in rational arithmetic. `code_A/check_bounds.py` (floating point): for cube, octahedron, dodecahedron, icosahedron, rhombic dodecahedron, a ball with 12 caps cut off and random polytopes, with S_K in isotropic position, the quotient ½∬|⟨u,v⟩|dS_KdS_K/(|K|∫h^{−1}dS_K) is at most 0.8090 (attained by the regular dodecahedron), and min hA_K/|K| is at most 0.7502.

## 7. What this adds to the sheet, novelty

- (B2) replaces C < 0.886|K| (item (x)(d)); (B3) replaces the factor 1.3 by 1.285 (item (x)(c)).
- (B1) is an upper bound for the maximin problem in item (ix), which Martini, Mustafaev and Zarbaliev (Aequationes Math. 99 (2025), Section 1) call "a challenging open problem": the largest value of min_u|K∩u^⊥|·2h_K(u)/|K| in ℝ³ lies between 1.50038 (item (ix)) and (1+√5)/2 = 1.61803…. Before: at most 1.772, from Busemann's inequality and the lower bound for the volume product (Lutwak's inequality in J. Math. Anal. Appl. 176 (1993) has |K°| in place of |K|).
- Theorem A is a uniqueness region of a new kind: it needs a bound for the curvature function from one side only, and no closeness to an ellipsoid; compare item (x)(b), where D²(½‖x‖²) has to be bounded from both sides.
- Searches: the sheet N112 (openness checks of December 2026) lists no global uniqueness result in ℝ³ without continuous symmetry. Two web searches on 22 December 2026 for (B1) gave the two papers just quoted and no bound of this form. Theorems A and C, (B1), (D1)–(D3): NEW AS FAR AS WE CAN TELL. Lemma 2 is KNOWN: it is the upper bound (2+(n−1)√(n+2))/(n+1) for projection constants (H. König, D. R. Lewis, P.-K. Lin, Studia Math. 75 (1983), 341–358; H. König, N. Tomczak-Jaegermann, *Norms of minimal projections*, arXiv:math/9211211).
   130|
## 8. Steps that an auditor should attack

1. Lemma 1: the sign, and that both gradients are taken at the same direction w.
2. (3.1): G as a Lipschitz function of Y; the choice of b.
3. 3.3: the change of variables from w to u for an absolutely continuous S_K; the bound sec α ≤ R₀/r.
4. 2.1, 2.2: the two vanishing coefficients of p, the sign of p₄, the direction of each inequality in (2.1).
5. Section 4: that the limit body is a solution of revolution, and the use of the local theorem.
6. (D1): polar of a section, and the self-adjointness with the exponents of n = 3.

   140|## 9. Proposed sheet text (N112), only after the checks

```latex
\item[(xi)] \emph{Dimension three: curvature, constant, symmetries.} Let $K\subset\R^3$ satisfy (1). (a) $\frac34|K|\le C<\frac{1+\sqrt5}4|K|$, and there is an ellipsoid with
$\mathcal E\subset K\subset1.285\,\mathcal E$; for every origin-symmetric convex body in $\R^3$ one has $\min_uh_K(u)|K\cap u^\perp|\le\frac{1+\sqrt5}4|K|$ (use $|K\cap u^\perp|\le|K|u^\perp|$, integrate against $S_K$ in the position of smallest surface area, and apply the bound of K\"onig, Lewis and Lin for $\iint|\langle u,v\rangle|$ of isotropic measures). (b) If the surface area measure has a density $f_K$ and
$f_Kh_K^4\le\frac32\,(C/\pi)^2$, then $K$ is an ellipsoid; for a $C^2$ boundary this means that the Gauss curvature is at least $\frac23(\pi/C)^2\langle x,\nu(x)\rangle^4$, that is, at least $\frac23$ of the value for ellipsoids.
(c) The group of linear symmetries of a solution that is not an ellipsoid is finite, and its order is bounded by an absolute constant.
\emph{Proof of (b).} In isotropic position let $Y=\varrho_K^2$, $X=\mathcal RY=C/(\pi h_K)$ (mean over great circles; multipliers $-\frac12,\frac38,-\frac5{16},\dots$ in degrees $2,4,6,\dots$). At almost every
direction $\langle\nabla h_K,\nabla\varrho_K\rangle\ge\varrho_K(h_K-\varrho_K)\ge0$, so $\int\langle\nabla X,\nabla Y\rangle\le0$; as $\lambda^2\le\frac\lambda{16}+\frac{15}{128}$ for $-\frac5{16}\le\lambda\le\frac38$, and as the part of
degree $2$ of $Y$ is small, $\int|\nabla X|^2\le0.1242\int|\nabla Y|^2$. On the other hand the change of variables from radial directions to normals gives
$\int|\nabla Y|^2\le4\cdot1.285\cdot\frac32\int|\nabla X|^2$. So $\nabla Y=0$.
   150|```

## Errata after the audit

Added on 22 December 2026 (PT) by the recorder; the text above is unchanged (md5 of the audited version: 2fd9d770433d27508d1224dfbc47c053). No theorem changes. Sources: `audit_hostile_A.md`, `blind_reconstruction_A.md`.

1. **(D1), case of equality.** The condition "|K°∩u^⊥| = |K°|u^⊥| for all u" in Section 5 is wrong: it fails for ellipsoids that are not balls. Replace the sentence by: "In the case of equality the radial functions of I(K°), ΠK° and (π²/C)K coincide, so I(K°) = ΠK°, and K° is an ellipsoid (Martini 1989)." Without Martini's theorem: ΠK° = (π²/C)K means equality in the planar Blaschke–Santaló inequality for K∩u^⊥ for every u, so all central sections of K are ellipses, and K is an ellipsoid.
2. **(D1), the inclusion I(L) ⊂ ΠL for L = K°.** "Sections are contained in projections" is not a sufficient reason: it gives only ρ_{I(L)}(u) ≤ h_{ΠL}(u). Add: for unit vectors u, v the projection of L∩u^⊥ to v^⊥ has the area |L∩u^⊥||⟨u,v⟩| and is contained in L|v^⊥. So ⟨ρ_{I(L)}(u)u,v⟩ ≤ h_{ΠL}(v) for all v, that is, ρ_{I(L)}(u)u ∈ ΠL. (Petty 1952; Martini 1989.)
3. **Credit of Lemma 2.** The statement, for all isotropic probability measures on ℝⁿ and with the cases of equality, is Lemma 5 (a) of B. Bukh and C. Cox, *Nearly orthogonal vectors and small antipodal spherical codes*, Israel J. Math. 238 (2020), 359–388 (arXiv:1803.02949). For measures on the sphere the calculation, with the same polynomial, is already in H. König and N. Tomczak-Jaegermann, *Norms of minimal projections*, J. Funct. Anal. 119 (1994), 253–280, (4.3)–(4.6) of the arXiv version. König, Lewis and Lin (1983) have the number only for superspaces of dimension n(n+1)/2. Theorem 1.1 of the paper of 1994 (the bound for projection constants) must not be quoted from there: its proof uses a false proposition (Chalmers and Lewicki, Studia Math. 200 (2010), 103–129); complete proof: Deręgowska and Lewandowska, J. Funct. Anal. 285 (2023), 109950. Lemma 2 is proved completely above and is not affected.
4. **Novelty of (D1), (D2).** The inequality C²|K°| ≤ π²|K|, and with it (D2), also follows from Busemann's intersection inequality and C ≥ ¾|K|, in the stronger form C³|K°| ≤ (3π²/4)|K|². The proof in Section 5 does not need C ≥ ¾|K|. New as far as we can tell are only the inclusion ΠK° ⊂ (π²/C)K and (D3).
5. **Hypothesis.** (D2), and the sentence on the mean and the essential supremum of F_K after the claims, need that S_K is absolutely continuous.
6. **(D3)** holds for every solution, without the hypothesis that S_K is isotropic: ∬|⟨u,v⟩|dS_KdS_K = 2∫h_{ΠK}dS_K ≥ 2C∫h_K^{−1}dS_K ≥ 2C·S_K(S²)²/(3|K|) ≥ ½S_K(S²)² (blind reconstruction).
7. **(B3).** The argument gives 1.2840 in place of 1.285 (blind reconstruction; exact check in `code_record/sheet_constants.py`). As C ↓ ¾|K| the bound of this argument tends to 1.2583, not to 1.
8. **Reference.** In arXiv:2101.08384 the local theorem has no number.
9. **Section 6.** The largest value of min h_KA_K/|K| in `code_A/check_bounds.txt` is 0.75000 (rhombic dodecahedron), not 0.7502.
10. **Section 9** is superseded by item (xii) of the sheet N112.
