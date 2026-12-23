Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): reductions for Busemann–Petty Problem 5

Started 2026-12-21, 23:40 PT. First version saved 2026-12-22, about 00:09 PT; proof of (F) added 00:16 PT. Completed 00:33 PT: clearer wording in §2 Step 4, invariance in §6.7, second numerical test in §6.8, sources and literature in §§7–8; no verdict and no proof step was changed.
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
| (B4) inequality (F) itself | VALID, proved (new route: exact formula for 1 − ∫_K h_{ΠT} as an integral of squares; also the equality case) | §6 |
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
Proof. For every v the set {θ∈∂K : ⟨θ,v⟩ = 0} is (n−2)-dimensional and has surface measure 0. So by Fubini ∫_{∂K}S_K(θ^⊥)dS(θ) = 0, i.e. S_K(θ^⊥) = 0 for a.e. θ∈∂K. For these θ dominated convergence gives ∇h_{ΠK}(θ) = ½∫sgn⟨θ,v⟩ v dS_K(v). By Fubini the left side is ½∫[∫_{∂K}sgn⟨θ,v⟩ν(θ)dS(θ)]⊗v dS_K(v). Apply the divergence theorem (constant vector fields) to K∩{⟨·,v⟩≥0}: its outer normal on the flat part K∩v^⊥ is −v, so ∫_{∂K∩{⟨θ,v⟩>0}}ν dS = A_K(v)v. By symmetry the inner integral is 2A_K(v)v. ∎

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

**(B2)** |IK| = C³|K°|. Busemann 1953: |IK| ≤ (3π²/4)|K|² (n = 3), equality only for ellipsoids. Iriyeh–Shibata: |K||K°| ≥ 32/3. So C³·32/(3|K|) ≤ C³|K°| ≤ (3π²/4)|K|², i.e. C³ ≤ (9π²/128)|K|³. Equality would need an ellipsoid, but then |K||K°| = 16π²/9 > 32/3. So the inequality is strict; (9π²/128)^{1/3} = 0.88534… < 0.886. (F) is not used. ∎

**(B3)** Assume (F). If every solution of (1) in ℝ³ is an ellipsoid, then every solution has C = ¾|K|. Conversely, if every solution has C ≤ ¾|K|, then by (B1) C = ¾|K| and K is an ellipsoid. ∎

## 5. Theorem C

**Reduction to facet normals.** Let K be a symmetric polytope in ℝ^n. N(x) = |x|/A_K(x/|x|), N(0) = 0, is a norm (Busemann 1949). Let c be the minimum of h_K(m)/N(m) over the facet normals m. Every u≠0 lies in the normal cone of some vertex p, so u = Σλ_im_i with λ_i ≥ 0 and m_i normals of facets that contain p; h_K is linear on this cone. So h_K(u) = Σλ_ih_K(m_i) ≥ cΣλ_iN(m_i) ≥ cN(u). For a unit vector u, h_K(u)/N(u) = h_K(u)A_K(u). Hence min_u h_KA_K is attained at a facet normal. ∎

**Exact computation.** `code_blind_A/polytope_exact.py` uses integers and fractions only. Facets are found by brute force from all triples of the 38 points; the central section by m^⊥ is the convex hull of all intersections of segments [p,q] with m^⊥; h_K(m)A_K(m/|m|)/|m| = h_K(m)·(area of the projection of the section to a coordinate plane)/|m_j| is rational. Output (`polytope_exact.out`): 38 vertices, 36 facets, 72 edges; |K₀| = 965680;

| facet normals | number | h_K(m) | h_KA_K/|K₀| |
|---|---|---|---|
| (0,1,1) type | 12 | 80 | 9060/12071 = 0.750559… |
| (0,17,27) type | 24 | 1890 | 2191455/2921182 = 0.750194… |

So min_u h_KA_K/|K₀| = 2191455/2921182 = ¾ + 1137/5842364 > ¾, and twice this number is 2191455/1460591 > 3/2. For ellipsoids h_KA_K/|K| ≡ ¾ by §4. ∎

## 6. (B4): inequality (F) is true — proof with an exact deficit formula

**Theorem.** Let K = −K ⊂ ℝ³ be a convex body, T = (IK)°. Then ∫_K h_{ΠT}(y)dy ≤ 1, with equality iff K is an ellipsoid.
More precisely, 1 − ∫_K h_{ΠT} is an explicit integral of squares, formula (6.6).

The proof is a null-Lagrangian argument: an explicit tangent vector field M on S² (the space of central planes), whose divergence equals the integrand up to a nonnegative term; the nonnegative term is Wirtinger's inequality in each central plane.

### 6.0 Notation

g ∈ C^∞(S²) is even and positive (later g = ρ_K²). For u∈S² let C_u = S²∩u^⊥, parametrised by θ = θ_ψ = cosψ e₁ + sinψ e₂, where (e₁,e₂,u) is a positively oriented orthonormal basis; θ' = dθ/dψ = u×θ, and ' = d/dψ for functions on C_u; avg f = (1/2π)∫_0^{2π} f dψ. For functions on C_u put

* p(ψ) = the derivative of g at the point θ_ψ in the direction u. Since g is even, g(ψ+π) = g(ψ) and p(ψ+π) = −p(ψ). A function with the last property is called *odd*; its Fourier series Σp_je^{ijψ} has only odd j.
* G(u) = avg g, q = q(u) = avg(pθ) ∈ u^⊥, q̂ = q/G.
* ϑ = the π-periodic function with ϑ' = G − g, avg ϑ = 0. Explicitly ϑ(ψ) = (1/2π)∫_0^{2π}V(t−ψ)g(θ_t)dt, where V is π-periodic and V(s) = π/2 − s on (0,π). [Integrate by parts: (1/π)∫_0^π(π/2−s)g'(ψ+s)ds = (1/π)(−(π/2)(g(ψ+π)+g(ψ)) + πG) = G − g(ψ); and ∫V = 0.]
* (Rp)(ψ) = (1/2π)∫_0^{2π}V(t−ψ)sin(t−ψ)p(t)dt.

### 6.1 The functional

Let K have a C^∞ radial function ρ_K and g = ρ_K². Then A_K(u) = ½∫_{C_u}ρ_K²dψ = πG(u), and h_T = 1/ρ_{IK} = 1/(πG) on S²; this is a C^∞ support function (IK is convex by Busemann 1949). In polar coordinates

  ∫_K h_{ΠT} = ∫_{S²}∫_0^{ρ_K(θ)} r·r² |T|θ^⊥| dr dθ = ¼∫_{S²}ρ_K(θ)⁴ |T|θ^⊥| dθ.

T|θ^⊥ is a planar convex body with support function h_T restricted to θ^⊥, so |T|θ^⊥| = ½∫(h_T² − (∂h_T)²)dφ over u∈S²∩θ^⊥, where ∂ is the derivative when u rotates in θ^⊥, i.e. in the direction ±θ' (θ' = u×θ). With ∂h_T = −⟨∇G,±θ'⟩/(πG²) and the symmetry dθ dφ(u) = du dψ(θ) of the flag measure,

(6.1)  ∫_K h_{ΠT} = (1/4π)∫_{S²} Q(u)du,  Q = avg(g²)/G² − avg(g²⟨θ',∇G⟩²)/G⁴.

The right side makes sense for every even g > 0; from now on no convexity is used.

### 6.2 Derivatives along rotations

Fix u and a unit vector w∈u^⊥; let R_s be the rotation in the plane span(u,w) with R_su = u_s = cos s u + sin s w. It maps C_u to C_{u_s}, and d/ds R_sθ|_{s=0} = −⟨θ,w⟩u for θ∈u^⊥. Extend g to ℝ³∖0 homogeneously of degree 0 (so ∇g(θ) ⊥ θ), and let r(ψ) = D²g(θ)[u,u]. At s = 0:

 (a) d/ds g(R_sθ_ψ) = −⟨θ_ψ,w⟩p(ψ); hence d/ds G(u_s) = −⟨q,w⟩, i.e. **∇G = −q**;
 (b) d/ds ϑ_{u_s}(R_sθ_ψ) = −(1/2π)∫V(t−ψ)⟨θ_t,w⟩p(t)dt (V is bounded, g smooth: differentiate under the integral);
 (c) p_{u_s}(R_sθ_ψ) = ⟨∇g(R_sθ_ψ),u_s⟩, so its derivative is −⟨θ_ψ,w⟩r(ψ) + ⟨∇g(θ_ψ),w⟩ = −⟨θ_ψ,w⟩r(ψ) + ⟨θ'_ψ,w⟩g'(ψ).

### 6.3 The vector field

M(u) = −G(u)^{−2} avg(ϑ p θ') ∈ u^⊥.

It does not depend on the choice of (e₁,e₂) and it is a smooth tangent field on S². Its covariant derivative in the direction w is the projection to u^⊥ of d/ds M(u_s), and d/ds R_sθ' = −⟨θ',w⟩u is projected to 0. Take w = e₁, e₂, take the scalar product with w and add. Because

 Σ_i⟨θ_t,e_i⟩⟨θ'_ψ,e_i⟩ = ⟨θ_t,θ'_ψ⟩ = sin(t−ψ), ⟨θ_ψ,θ'_ψ⟩ = 0, |θ'_ψ| = 1,

the second derivative r drops out, and (a), (b), (c) give

  div M = −G^{−2}avg(−p·Rp + ϑg') − 2G^{−3}avg(ϑp⟨θ',q⟩).

Since −avg(ϑg') = avg(ϑ'g) = avg((G−g)g) = G² − avg(g²),

(6.2)  div M = 1 − avg(g²)/G² + G^{−2}avg(p Rp) − 2G^{−2}avg(ϑp⟨θ',q̂⟩),  and ∫_{S²}div M du = 0.

### 6.4 The operator R

The kernel V(s)sin s is even and changes sign under s→s+π. Its Fourier coefficients for odd j are c_j = (1/π)∫_0^π(π/2−s) sin s cos(js)ds. Because ∫_0^π(π/2−s)sin(ms)ds = π/m for even m ≠ 0,

 c_{±1} = ¼, c_j = ½(1/(j+1) − 1/(j−1)) = −1/(j²−1) for odd |j| ≥ 3.

The part of p with j = ±1 is 2⟨θ,q⟩ (because avg(pθ) = q), and |p_1|² = |p_{−1}|² = |q|². Let η = −Σ_{|j|≥3}p_je^{ijψ}/(j²−1). Then

(6.3)  η''+η = p − 2⟨θ,q⟩, Rp = ½⟨θ,q⟩ + η, avg(pRp) = ½|q|² + avg(η² − η'²).

### 6.5 Completing the square

Let ζ = −ϑ⟨θ',q̂⟩; it is odd. As ⟨θ',q̂⟩' = −⟨θ,q̂⟩ and ⟨θ',q̂⟩'' = −⟨θ',q̂⟩, we have ζ''+ζ = −ϑ''⟨θ',q̂⟩ + 2ϑ'⟨θ,q̂⟩ = g'⟨θ',q̂⟩ + 2⟨θ,q⟩ − 2g⟨θ,q̂⟩. So χ = η + ζ satisfies

(6.4)  χ''+χ = P, P := p − 2g⟨θ,q̂⟩ + g'⟨θ',q̂⟩.

(P is the derivative at θ, in the direction a(u) = u + q̂(u), of the extension of g that is homogeneous of degree −2.)

**Claim.** (6.5)  avg(g²⟨θ',q̂⟩²) − avg(pRp) + 2avg(ϑp⟨θ',q̂⟩) = avg(χ'² − χ²).

Proof. Write b = ⟨θ',q̂⟩, b' = −⟨θ,q̂⟩, g = G − ϑ'.
 1. avg(g²b²) = G²avg(b²) − 2G avg(ϑ'b²) + avg(ϑ'²b²). Here G²avg(b²) = ½|q|². Next −2G avg(ϑ'b²) = 4G avg(ϑbb') = −4avg(ϑb⟨θ,q⟩) = 4avg(ζ⟨θ,q⟩). Last, ζ' = −ϑ'b − ϑb', so ζ'² = ϑ'²b² + 2ϑϑ'bb' + ϑ²b'² = ϑ'²b² + (ϑ²bb')' − ϑ²bb'' = ϑ'²b² + (ϑ²bb')' + ϑ²b², hence avg(ϑ'²b²) = avg(ζ'² − ζ²).
 2. By (6.3), −avg(pRp) = −½|q|² + avg(η'² − η²).
 3. 2avg(ϑpb) = −2avg(ζp) = −4avg(ζ⟨θ,q⟩) − 2avg(ζ(η''+η)) = −4avg(ζ⟨θ,q⟩) + 2avg(ζ'η' − ζη).
The sum is avg(ζ'²−ζ²) + avg(η'²−η²) + 2avg(ζ'η'−ζη) = avg(χ'²−χ²). ∎

### 6.6 End of the proof

By (6.1) (with ∇G = −q), (6.5) and (6.2), at every u

  Q = avg(g²)/G² − G^{−2}avg(g²⟨θ',q̂⟩²) = 1 − div M − G^{−2}avg(χ'² − χ²).

χ is odd, so its Fourier series has only odd frequencies and avg(χ'²−χ²) = Σ_j(j²−1)|χ_j|² ≥ 0 (Wirtinger). By (6.4), P_{±1} = 0 and χ_j = −P_j/(j²−1) for |j| ≥ 3. Integrating over S²:

(6.6)  ∫_K h_{ΠT}(y)dy = 1 − (1/4π)∫_{S²} G(u)^{−2} Σ_{|j|≥3, j odd} |P_j(u)|²/(j²−1) du ≤ 1.

This proves (F) for K with ρ_K∈C^∞.

*General K.* Symmetric convex bodies with C^∞ radial function are dense in the Hausdorff metric. If K_i → K, then ρ_{K_i} → ρ_K uniformly, so A_{K_i} → A_K uniformly, IK_i → IK, T_i → T, |T_i|θ^⊥| → |T|θ^⊥| uniformly in θ, and by the polar formula of 6.1 ∫_{K_i}h_{ΠT_i} → ∫_K h_{ΠT}. So (F) holds for every K. ∎

### 6.7 Equality in (F) (not needed for (B1)–(B3))

(6.6) holds for every K = −K convex, with p, g', P defined a.e.: for K_i → K as above ρ_{K_i} are uniformly Lipschitz and ∇ρ_{K_i} → ∇ρ_K a.e. (convergence of gradients of convex functions, applied to the gauges), so P^{(i)} → P boundedly a.e. on the flag manifold, G_i → G, q_i → q for a.e. u, and Σ|P_j|²/(j²−1) is continuous in L²(C_u).

If ∫_K h_{ΠT} = 1, then for a.e. u we have P = 0 a.e. on C_u. The (−2)-homogeneous extension of g is ‖x‖_K^{−2}, so ⟨∇‖·‖_K(x),a(u)⟩ = 0 for a.e. x∈∂K∩u^⊥: the support plane of K at x is parallel to a(u). The support lines of K∩u^⊥ at a dense set of boundary points cut out K∩u^⊥, so K ⊂ (K∩u^⊥) + ℝa(u), i.e. the projection onto u^⊥ along a(u) = u + q̂(u) maps K into K. |q̂| is bounded, so by compactness every plane u^⊥ is the range of a linear projection of norm 1. By the theorem of Blaschke and Kakutani a three-dimensional normed space in which every two-dimensional subspace is the range of a projection of norm 1 is Euclidean. So K is an ellipsoid. Conversely, for L∈GL(3) we have I(LK) = |det L|L^{−T}IK, so (I(LK))° = |det L|^{−1}LT, Π(LT) = |det L|L^{−T}ΠT and ∫_{LK}h_{Π((I(LK))°)} = ∫_K h_{ΠT}. For the unit ball B, T = B/π, h_{ΠT}(y) = |y|/π and ∫_B|y|dy/π = 1. So every ellipsoid gives equality. ∎

### 6.8 Numerical control

`code_blind_A/identity_check.py` evaluates both sides of (6.6), the pointwise identity Q = 1 − div M − G^{−2}avg(χ'²−χ²) and ∫div M = 0 for 8 random even positive polynomials g of degree up to 10 (star bodies, not all convex) and one ellipsoid. All agree to 1e−14 (`identity_check.out`). The right side of (6.1) takes values between 0.892 and 0.986 there; for the ellipsoid it is 1 and the deficit is 3e−33.

`code_blind_A/direct_check.py` computes ∫_K h_{ΠT} for non-smooth bodies directly from the definition (areas of polygons with support numbers 1/A_K, no derivatives) and compares it with 1 minus the deficit in (6.6):

| K | from the definition | 1 − deficit (6.6) |
|---|---|---|
| ball | 1.0001 | 1.0000 |
| cube | 0.9574 | 0.9562 |
| octahedron | 0.9548 | 0.9565 |
| cylinder | 0.9773 | 0.9767 |
| double cone | 0.9785 | 0.9784 |
| K₀ of Theorem C | 0.9901 | 0.9894 |

The differences (at most 2e−3) are of the size of the quadrature error on these grids.

### 6.9 Consequences

(B1) and (B3) hold without any hypothesis: every solution of (1) in ℝ³ satisfies C ≥ ¾|K| with equality iff K is an ellipsoid, and Problem 5 has a positive answer in ℝ³ iff every solution satisfies C ≤ ¾|K|. With (B2): ¾|K| ≤ C < (9π²/128)^{1/3}|K|.

## 7. Imported theorems, checked in the sources

* R. C. James, *Inner products in normed linear spaces*, Bull. Amer. Math. Soc. 53 (1947), 559–566, Theorem 5 (read): "An inner product can be defined in a normed linear space T of three or more dimensions if and only if for any x∈T there is a hyperplane H through the origin with H ⊥ x", where x₀ ⊥ y means ‖x₀+ky‖ ≥ ‖x₀‖ for all k. This is the form used in §3.
* S. Kakutani, *Some characterizations of Euclidean space*, Jap. J. Math. 16 (1939), 93–97, Theorem 4 (read): a three-dimensional Minkowski space such that for each two-dimensional subspace G there is a projection onto G of norm 1 is Euclidean. Used only in §6.7.
* H. Iriyeh, M. Shibata, Duke Math. J. 169 (2020), 1077–1134, Theorem 1.1 (read): |K||K°| ≥ 32/3 for centrally symmetric convex bodies in ℝ³. Used in (B2).
* H. Busemann 1949 (IK is convex for convex K = −K) and 1953 (|IK| ≤ |IB_K|, |B_K| = |K|; for n ≥ 3 equality iff K is an ellipsoid centred at 0). I did not open the originals; the statements were checked in the introduction of E. Milman, S. Shabelman, A. Yehudayoff, Invent. Math. 241 (2025), 509–558, which refers to Theorem 8.1.10 and Corollary 9.4.5 of Gardner's book. For n = 3, |IB_K| = (4π/3)(πr²)³ with |K| = 4πr³/3, i.e. (3π²/4)|K|².

## 8. Literature and the deposit (searched after the proofs were saved, 00:27–00:30 PT)

* *(F).* At 00:28 PT a web search displayed the abstract and the first page of the deposit (DOI 10.5281/zenodo.25217521, posted 2026-12-15). Its Proposition 3 is exactly (F). My proof was in this report since 00:16 PT. According to its abstract the deposit averages a differential form along the section curves, gets a nonnegative remainder, and integrates along the other circles of the space of incident points and planes; this is the same type of argument as §6. **I could not read its proof:** the download was refused by the site (HTTP 403) and the page did not load in three further attempts. So the deposit's proof is not checked here; (F) rests on §6.
* *Theorem C.* Z. Mustafaev, *On minmax and maxmin inequalities for centered convex bodies* (Math. Inequal. Appl. 25 (2022), 903 ff.), calls the exact upper bound of (ω_n/(2ω_{n−1}))·min_u 2h_KA_K/|K| an open problem. Theorem C shows that for n = 3 this bound is larger than the value 1 of the ellipsoids.
* *(A1)–(A3), (B1)–(B3).* Not found in the papers that I saw (these, arXiv:2101.08384, and H. Martini, Z. Mustafaev, Math. Inequal. Appl. 18 (2015), paper 56). The search was short, so this is not a proof of novelty. No search result came from a copy of this repository.
