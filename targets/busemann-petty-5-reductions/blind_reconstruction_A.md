Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): reductions for Busemann–Petty Problem 5

Started 2026-12-21, 23:40 PT. First version 2026-12-22, 00:20 PT.
Input: `blind_statements_A.md` (md5 dbcdeac84346d286d93166d97962df0b) and nothing else of the target folder.

## Verdict table

| claim | verdict | where |
|---|---|---|
| (A1) formula for ψ, ψ ≥ 0 | VALID, proved | §1 |
| (A2) ∫F(‖x‖_K) dD²ψ = 0, D²ψ(rK) = 0 | VALID, proved | §2 |
| (A3) equivalence (i) (ii) (iii), convex/concave case | VALID, proved (uses James 1947) | §3 |
| (B1) (F) ⇒ C(C−¾|K|) ≥ ∫_K ψ ≥ 0, equality case | VALID, proved | §4 |
| (B2) C < (9π²/128)^{1/3}|K| | VALID, proved | §4 |
| (B3) equivalence with C ≤ ¾|K| | VALID, proved | §4 |
| (B4) inequality (F) itself | OPEN IN THIS REPORT so far (see §6) | §6 |
| Theorem C, polytope K₀ | VALID, exact arithmetic + proof of the reduction to facet normals | §5 |

Notation. |·| is volume in the dimension that fits, or the Euclidean norm; ω_m is the volume of the unit ball of ℝ^m; A_K(u) = |K∩u^⊥|; S_K is the surface area measure; ν is the outer unit normal of ∂K (exists for a.e. boundary point); h_{ΠK}(x) = |x||K|x^⊥| = ½∫|⟨x,v⟩|dS_K(v). Equation (1): h_K(u)A_K(u) = C for all unit u.

## 1. (A1)

Let x∈∂K, u an outer unit normal at x; then ⟨x,u⟩ = h_K(u) > 0. P = P_{x,u} is the projection onto u^⊥ along x, and it is the identity on u^⊥.

*Projection term.* Let Q be the orthogonal projection onto x^⊥. Since P y − y ∈ ℝx, we have QP = Q, so K|x^⊥ = Q(PK). The restriction of Q to the hyperplane u^⊥ multiplies (n−1)-volume by |⟨u, x/|x|⟩| = h_K(u)/|x|. Hence h_{ΠK}(x) = |x||K|x^⊥| = h_K(u)|P K|.

*Section term.* ‖x‖_K = 1, so C‖x‖_K = C = h_K(u)|K∩u^⊥| by (1).

Subtracting: ψ(x) = h_K(u)(|PK| − |K∩u^⊥|). Because P is the identity on u^⊥, K∩u^⊥ = P(K∩u^⊥) ⊂ PK, so ψ(x) ≥ 0. ψ is positively homogeneous of degree 1, so ψ ≥ 0 everywhere. ∎

Equality ψ(x) = 0 holds iff PK = K∩u^⊥ (two convex bodies in u^⊥, one contained in the other, with equal volume). This is used in §3.

## 2. (A2)

ψ is a difference of two norms, so D²ψ is a matrix of signed Radon measures and ∇ψ ∈ L^∞ exists a.e. and is homogeneous of degree 0.

**Step 1 (integration by parts).** φ(x) = F(‖x‖_K) is Lipschitz with compact support. Mollifying φ (φ_ε → φ uniformly with supports in a fixed compact set, ∇φ_ε → ∇φ in L¹) gives ∫φ d∂_i∂_jψ = −∫∂_iφ ∂_jψ dx = −∫F′(‖x‖_K) ∂_i‖x‖_K ∂_jψ dx.

**Step 2 (radial integration).** For bounded g, homogeneous of degree 0, and f bounded with compact support, ∫f(‖x‖_K)g(x)dx = n∫_0^∞f(r)r^{n−1}dr · ∫_K g dx. So

  ∫φ d∂_i∂_jψ = −n(∫_0^∞F′(r)r^{n−1}dr)·∫_K ∂_i‖x‖_K ∂_jψ(x) dx.

**Step 3 (boundary form).** Parametrise K by x = rθ, θ∈∂K, 0<r<1: dx = r^{n−1}⟨θ,ν(θ)⟩dr dS(θ), and ∇‖·‖_K(θ) = ν(θ)/⟨θ,ν(θ)⟩ for a.e. θ. So for g as in Step 2

  ∫_K ∂_i‖x‖_K g dx = (1/n)∫_{∂K}ν_i g dS.

It remains to show ∫_{∂K}ν⊗∇ψ dS = 0.

**Step 4 (identity for every K = −K).** ∫_{∂K}ν⊗∇h_{ΠK}dS = ∫_{S^{n−1}}A_K(v) v⊗v dS_K(v).
Proof. For θ outside the null set where S_K(θ^⊥) > 0 [countably many great subspheres can have positive S_K measure up to the usual argument: {θ∈∂K : S_K(θ^⊥)>0} is null because ∫_{∂K}S_K(θ^⊥)dS(θ) = ∫S({θ∈∂K:⟨θ,v⟩=0})dS_K(v) = 0], dominated convergence gives ∇h_{ΠK}(θ) = ½∫sgn⟨θ,v⟩ v dS_K(v). By Fubini the left side is ½∫[∫_{∂K}sgn⟨θ,v⟩ν(θ)dS(θ)]⊗v dS_K(v). Apply the divergence theorem (constant vector fields) to K∩{⟨·,v⟩≥0}: its outer normal on the flat part K∩v^⊥ is −v, so ∫_{∂K∩{⟨θ,v⟩>0}}ν dS = A_K(v)v. By symmetry the inner integral is 2A_K(v)v. ∎

**Step 5.** ∫_{∂K}ν⊗∇‖·‖_K dS = ∫_{∂K}ν⊗ν/⟨θ,ν⟩ dS = ∫v⊗v h_K(v)^{−1}dS_K(v), since ⟨θ,ν(θ)⟩ = h_K(ν(θ)).

By (1), A_K(v) = C/h_K(v), so Steps 4 and 5 give ∫_{∂K}ν⊗∇ψ dS = 0. This proves the first statement of (A2).

**Consequence.** Take F_k smooth, decreasing, equal to 1 on [0,r], equal to 0 on [r+1/k,∞). F_k(‖x‖_K) → 1_{rK} pointwise and boundedly on a fixed compact set, and |D²ψ| is finite there; dominated convergence gives D²ψ(rK) = 0. ∎

Remark. Steps 4–5 are valid for every K; with the general K one gets ∫φ dD²(h_{ΠK}) = −(∫F′r^{n−1}dr)∫A_K v⊗v dS_K. Equation (1) enters only through A_K h_K = C on the support of S_K.

## 3. (A3)

(i)⇒(ii). K = LB with L∈GL(n), B the unit ball. |LB|x^⊥||x| = |det L| h_{ΠB}(L^{−1}x) = |det L|ω_{n−1}|L^{−1}x| = |det L|ω_{n−1}‖x‖_K. And h_K(u)A_K(u) = |L^Tu|·|det L|ω_{n−1}/|L^Tu| = |det L|ω_{n−1} = C. So ψ = 0. The identity ψ = 0 is h_{ΠK} = C h_{K°}, i.e. ΠK = C·K°.

(ii)⇒(iii). Trivial.

(iii)⇒(ii). μ = Σm_ij∂_i∂_jψ has a sign and, by (A2), μ(rK) = 0 for every r. So μ = 0. After a linear change of variables (m = LLᵀ, ψ̃(y) = ψ(Ly)) ψ̃ is harmonic as a distribution, so smooth by Weyl's lemma. It is homogeneous of degree 1, so ∇ψ̃ is homogeneous of degree 0 and continuous at 0, hence constant; ψ̃ is linear and even, so ψ̃ = 0.

(ii)⇒(i). Let ψ = 0. By (A1) and its equality case, P_{x,u}K = K∩u^⊥ for every x∈∂K and every outer normal u at x. So ‖P_{x,u}z‖_K ≤ ‖z‖_K for all z. For y∈u^⊥ and t∈ℝ this gives ‖y+tx‖_K ≥ ‖P_{x,u}(y+tx)‖_K = ‖y‖_K, i.e. y is orthogonal to x in the sense of Birkhoff–James for every y∈u^⊥. So for every x≠0 there is a hyperplane H = u^⊥ with H ⊥ x. James 1947, Theorem 5, says that a normed space of dimension ≥ 3 with this property (for each element x there is a hyperplane H with H ⊥ x) is an inner product space. So ‖·‖_K is Euclidean and K is an ellipsoid. (Here n ≥ 3 is used.)

*Convex or concave ψ.* If ψ is convex or concave, D²ψ is a positive or negative semidefinite matrix-valued measure and (iii) holds with m = identity. ψ convex means that h_{ΠK} − h_{CK°} is a support function, i.e. C·K° is a Minkowski summand of ΠK. ∎

## 4. (B1), (B2), (B3)

n = 3. Suppose (1). The body IK has radial function A_K = C/h_K, so IK = C·K° and T = (IK)° = C^{−1}K. ΠT = C^{−2}ΠK.

**(B1)** ∫_K‖y‖_K dy = 3∫_0^1r·r²dr|K| = ¾|K|. (F) for K gives ∫_K h_{ΠK} dy = C²∫_K h_{ΠT}dy ≤ C². So

  ∫_Kψ = ∫_K h_{ΠK} − C·¾|K| ≤ C² − ¾C|K| = C(C − ¾|K|),

and ∫_Kψ ≥ 0 by (A1). So C ≥ ¾|K|. If C = ¾|K| then ∫_Kψ = 0, ψ ≥ 0 is continuous, so ψ = 0 on K and everywhere by homogeneity, and K is an ellipsoid by (A3). For an ellipsoid C = π|det L| = ¾·(4π/3)|det L| = ¾|K|. ∎

**(B2)** |IK| = C³|K°|. Busemann 1953: |IK| ≤ (3π²/4)|K|² (n = 3), equality only for ellipsoids. Iriyeh–Shibata: |K||K°| ≥ 32/3. So C³·32/(3|K|) ≤ C³|K°| ≤ (3π²/4)|K|², i.e. C³ ≤ (9π²/128)|K|³. Equality would need an ellipsoid, but then |K||K°| = 16π²/9 > 32/3. So the inequality is strict; (9π²/128)^{1/3} = 0.88540… < 0.886. (F) is not used. ∎

**(B3)** Assume (F). If every solution of (1) in ℝ³ is an ellipsoid, then every solution has C = ¾|K|. Conversely, if every solution has C ≤ ¾|K|, then by (B1) C = ¾|K| and K is an ellipsoid. ∎

## 5. Theorem C

**Reduction to facet normals.** Let K be a symmetric polytope in ℝ^n. N(x) = |x|/A_K(x/|x|), N(0) = 0, is a norm (Busemann 1949). Let c be the minimum of h_K(m)/N(m) over the facet normals m. Every u≠0 lies in the normal cone of some vertex p, so u = Σλ_im_i with λ_i ≥ 0 and m_i normals of facets that contain p; h_K is linear on this cone. So h_K(u) = Σλ_ih_K(m_i) ≥ cΣλ_iN(m_i) ≥ cN(u). For a unit vector u, h_K(u)/N(u) = h_K(u)A_K(u). Hence min_u h_KA_K is attained at a facet normal. ∎

**Exact computation.** `code_blind_A/polytope_exact.py` uses integers and fractions only. Facets are found by brute force from all triples of the 38 points; the central section by m^⊥ is the convex hull of all intersections of segments [p,q] with m^⊥; h_K(m)A_K(m/|m|)/|m| = h_K(m)·(area of the projection of the section to a coordinate plane)/|m_j| is rational. Output (`polytope_exact.out`): 38 vertices, 36 facets, 72 edges; |K₀| = 965680;

| facet normals | number | h_K(m) | h_KA_K/|K₀| |
|---|---|---|---|
| (0,1,1) type | 12 | 80 | 9060/12071 = 0.750559… |
| (0,17,27) type | 24 | 1890 | 2191455/2921182 = 0.750194… |

So min_u h_KA_K/|K₀| = 2191455/2921182 = ¾ + 1137/5842364 > ¾, and twice this number is 2191455/1460591 > 3/2. For ellipsoids h_KA_K/|K| ≡ ¾ by §4. ∎

## 6. (B4): inequality (F)

Status in this version: not proved, not refuted. Partial results are listed below and will be extended.

* Φ(K) = ∫_K h_{ΠT}, T = (IK)°, is GL(3)-invariant and Φ(ball) = 1.
* Φ(K) = ¼∫_{S²}ρ_K(θ)⁴ |T|θ^⊥| dθ.
* Numerically Φ ≤ 1 in all tests (cube 0.957, octahedron 0.955, cylinder 0.977, double cone 0.979).
* Second variation at the ball: ≤ 0, with kernel exactly the directions of ellipsoids.
* Rigorous weaker bound: Φ(K) ≤ π²/8.
