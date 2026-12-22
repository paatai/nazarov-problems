Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1)

## 1. Definitions

n ≥ 3 is an integer. A *convex body* in ℝⁿ is a compact convex set with nonempty interior. Throughout, K ⊂ ℝⁿ is an origin-symmetric convex body, K = −K. ⟨·,·⟩ and |·| are the Euclidean inner product and norm; |M| also denotes the volume of a set M in its own dimension.

- h_K(x) = max_{y∈K}⟨x,y⟩ is the support function, ‖x‖_K = min{t ≥ 0 : x ∈ tK} the gauge (so K = {‖·‖_K ≤ 1}), K° = {x : ⟨x,y⟩ ≤ 1 for all y ∈ K} the polar body.
- For u ∈ S^{n−1}: u^⊥ = {x : ⟨x,u⟩ = 0} and A_K(u) = |K ∩ u^⊥| (volume of dimension n−1).
- IK is the intersection body, the star body with radial function u ↦ A_K(u).
- ΠK is the projection body, the origin-symmetric convex body with support function h_{ΠK}(x) = |x|·|K|x^⊥| for x ≠ 0, where K|x^⊥ is the orthogonal projection of K onto x^⊥ and |K|x^⊥| its (n−1)-dimensional volume.
- *Ellipsoid* means a linear image of the unit ball, with centre 0.

**Equation (1).** K satisfies (1) with the constant C > 0 if h_K(u)·A_K(u) = C for all u ∈ S^{n−1}.

(Problem 5 of Busemann and Petty asks whether (1) implies that K is an ellipsoid. All ellipsoids satisfy (1).)

For a solution K of (1) put ψ(x) = h_{ΠK}(x) − C‖x‖_K, x ∈ ℝⁿ. This is an even function, positively homogeneous of degree 1, and a difference of two convex functions. So its second distributional derivatives ∂_i∂_jψ are locally finite signed Borel measures; D²ψ denotes the matrix of these measures.

## 2. Claims

**Theorem A** (every n ≥ 3). Let K satisfy (1) with the constant C.

(A1) Let x ∈ ∂K, let u be an outer unit normal of K at x, and let P_{x,u}(y) = y − (⟨y,u⟩/⟨x,u⟩)x be the projection of ℝⁿ onto u^⊥ along x. Then ψ(x) = h_K(u)·(|P_{x,u}K| − |K ∩ u^⊥|). Consequently ψ ≥ 0 on ℝⁿ.

(A2) For every F ∈ C^∞([0,∞)) that has compact support and is constant near 0, ∫_{ℝⁿ} F(‖x‖_K) dD²ψ(x) = 0 (a matrix equation). Consequently D²ψ(rK) = 0 for every r > 0.

(A3) The following are equivalent:
 (i) K is an ellipsoid;
 (ii) ψ = 0, that is, ΠK = C·K°;
 (iii) there is a positive definite symmetric matrix (m_{ij}) for which the signed measure Σ_{i,j} m_{ij}∂_i∂_jψ is nonnegative, or one for which it is nonpositive.
In particular K is an ellipsoid if ψ is convex (that is, if C·K° is a Minkowski summand of ΠK), and also if ψ is concave.

**Theorem B** (n = 3). Consider the statement

(F) for every origin-symmetric convex body K ⊂ ℝ³ and T = (IK)°, ∫_K h_{ΠT}(y) dy ≤ 1.

(B1) Let K ⊂ ℝ³ satisfy (1) with the constant C. If (F) holds, then C·(C − ¾|K|) ≥ ∫_K ψ(y) dy ≥ 0. Hence C ≥ ¾|K|, with equality if and only if K is an ellipsoid.
(B2) Let K ⊂ ℝ³ satisfy (1) with the constant C. Then C < (9π²/128)^{1/3}·|K| (without using (F)); note that (9π²/128)^{1/3} < 0.886.
(B3) Consequently, if (F) holds, then Problem 5 has a positive answer in ℝ³ if and only if every solution K ⊂ ℝ³ of (1) satisfies C ≤ ¾|K|.
(B4) (F) is true.

**Theorem C** (n = 3). Let K₀ ⊂ ℝ³ be the convex hull of the 38 points

(±40, ±40, ±40); all permutations of (±70, 0, 0); all permutations of (±53, ±27, ±27),

with all choices of signs. Then |K₀| = 965680 and

min_{u∈S²} h_{K₀}(u)·A_{K₀}(u) / |K₀| = 2191455/2921182 = 0.750194… > 3/4.

For every ellipsoid the quotient h_K(u)A_K(u)/|K| equals 3/4 for all u. So ellipsoids do not maximize min_u h_K(u)A_K(u)/|K| among the origin-symmetric convex bodies in ℝ³. (In terms of the full width 2h_K(u): min_u 2h_{K₀}(u)A_{K₀}(u)/|K₀| = 2191455/1460591 > 3/2.)

## 3. Published results that may be used without proof

1. R. C. James, *Inner products in normed linear spaces*, Bull. Amer. Math. Soc. 53 (1947), 559–566, Theorem 5: "An inner product can be defined in a normed linear space T of three or more dimensions if and only if for any x ∈ T there is a hyperplane H through the origin with H ⊥ x." Here y ⊥ x means ‖y + tx‖ ≥ ‖y‖ for all real t, and H ⊥ x means y ⊥ x for all y ∈ H.
2. Cauchy's projection formula: h_{ΠK}(x) = ½∫_{S^{n−1}}|⟨x,v⟩| dS_K(v), S_K the surface area measure of K.
3. H. Busemann, *A theorem on convex bodies of the Brunn–Minkowski type*, Proc. Nat. Acad. Sci. U.S.A. 35 (1949), 27–31: for an origin-symmetric convex body K ⊂ ℝⁿ, IK is convex; equivalently x ↦ |x|/A_K(x/|x|) (and 0 ↦ 0) is a norm.
4. H. Busemann, *Volume in terms of concurrent cross-sections*, Pacific J. Math. 3 (1953), 1–12: for a convex body K ⊂ ℝ³ with 0 in its interior, |IK| ≤ (3π²/4)|K|², with equality only for ellipsoids with centre 0.
5. H. Iriyeh, M. Shibata, *Symmetric Mahler's conjecture for the volume product in the 3-dimensional case*, Duke Math. J. 169 (2020), 1077–1134: |K|·|K°| ≥ 32/3 for every origin-symmetric convex body K ⊂ ℝ³.
6. C. M. Petty's projection inequality, and standard facts on convex functions, mixed volumes and differential forms.

(F) is stated as Proposition 3 in an unrefereed deposit: F. D. Fei, *The sixth Busemann–Petty problem in dimension three*, Zenodo, December 2026, DOI 10.5281/zenodo.25217521. (B1) and (B3) are to be checked with (F) as a hypothesis. (B4) is a separate task: prove (F), or find an error. Do not consult the deposit before you have tried.

## 4. What is not claimed

- Problem 5 itself is not solved; it is not claimed that solutions of (1) other than ellipsoids exist or do not exist.
- Nothing is claimed about the largest possible value of min_u h_K(u)A_K(u)/|K| in ℝ³, and nothing about this quantity in dimension n ≥ 4.
- (A3) does not say that (ii) or (iii) holds for all solutions.
