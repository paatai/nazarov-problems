Curated by Paata Ivanisvili

# Independent blind reconstruction of `blind_statements_A3.md` (N108: fixed points of the squared projection body operator near direct sums)

* Statements file: md5 `1110a67b0e85b3aadec9eac73c5677e0`, read 10:10 PT, 22 December 2026.
* Level 1. No hints file and no other file of the folder was opened (log in section 7).
* All proofs below are my own. Floating point tests of the identities: `code_blind_A3/` (not part of the proofs).

## 0. Verdicts

| claim | verdict | proof |
|---|---|---|
| E1 (splitting near a direct sum) | PROVED | section 5 (blow-up; uses E2 for the points close to the blocks and E3 for the other points), in a slightly stronger form: Q'_a is close to Q_a |
| E2 (strict growth, interpolated functionals) | PROVED | section 2 |
| E3 (uniform growth, one bad point) | PROVED | section 3 |
| E4 (planar bodies, ellipsoids, segments) | PROVED (for r = 3 relative to the second fact which may be used) | section 6, from E1 and the facts which may be used; the second fact is not in the two sources allowed at level 1, see Remark (b) there |

## 1. Notation and the equation for generating measures

All measures are finite, even and positive on R^m∖{0} with finite first moment. Two such measures are *equivalent*, ν ~ ν', if ∫Fdν = ∫Fdν' for all continuous F which are even and homogeneous of degree 1; every measure is equivalent to exactly one even measure on the sphere S^{m−1}. All integrals below are of this type. "det" on a dual space is the dual determinant; vectors which appear in absolute values only are determined up to sign.

For a measure ν on R^m, m ≥ 2, which is not supported in a hyperplane, let Z(ν) be the zonoid with support function h_{Z(ν)}(y) = ∫|y·x|dν(x), and let Φ_m(ν) be the image of ν^{m−1} under (x_2,…,x_m) ↦ det(·,x_2,…,x_m) ∈ (R^m)*. For m = 1 put Φ_1(ν) = the measure of mass 1 on {±1}. Since the projection of a zonotope Σ[−x_i,x_i] on y^⊥ has the volume (2^{m−1}/(m−1)!)Σ|det(y,x_{i_2},…,x_{i_m})|/|y|,
 h_{ΠZ(ν)} = (2^{m−1}/(m−1)!)·h_{Z(Φ_m(ν))}.  (1.1)
An even measure on the sphere is determined by its cosine transform (Aleksandrov). A solution Q is an origin-symmetric zonoid, Q = Z(ν), and so
 **Q = Z(ν) is a solution if and only if Φ_m(Φ_m(ν)) ~ λν for some λ > 0.**  (1.2)
Solutions are mapped to solutions by linear maps, because Π(TK) = |det T|T^{−⊤}ΠK. By the uniqueness of ν, Q has a segment summand if and only if ν is the sum of a measure on {±u} and a measure on a hyperplane which does not contain u, for some u; this is the condition excluded in E2 and E3. I say that ν *has a segment summand* in this case (for m = 1 every ν has one).

Let H_ν(p) = ∫|det(p,x_2,…,x_m)|dν^{m−1} (= h_{Z(Φ_m(ν))}(p), a norm; for m = 1: |p|) and Z_ν = ∫H_νdν = ∫|det(x_1,…,x_m)|dν^m > 0.

## 2. Proof of E2

**Lemma 1.** Let T_1,…,T_k, k ≥ 2, be independent real random variables with finite first moment and mean 0. Then E|T_1+…+T_k| ≥ max_iE|T_i|. If E|T_1+…+T_k| = E|T_i| for all i and this number is not 0, then k = 2 and there are a, b > 0 with T_1 ∈ {a,−b}, T_2 ∈ {−a,b} a.s.

*Proof.* Let R = T_2+…+T_k. By Jensen's inequality E|t+R| ≥ |t| for all real t, and the first statement follows. In the case of equality no T_i vanishes a.s., and for almost every value t of T_1: E|t+R| = |t|. If t > 0 this means t+R ≥ 0 a.s., if t < 0 then t+R ≤ 0 a.s., and t = 0 is impossible, since E|R| ≥ E|T_2| > 0. So with S = ΣT_i: sgn(T_1)S ≥ 0, and in the same way sgn(T_2)S ≥ 0 a.s. On the event {T_1 > 0 > T_2}, which has positive probability, S = 0, i.e. T_1+T_2 = −(T_3+…+T_k). The right side is independent of (T_1,T_2), so it is a.s. constant, and as its mean is 0 it is 0; so k = 2 (no T_i vanishes a.s.). On this event T_1 = −T_2, and T_1, T_2 are independent, so T_1 = a on {T_1 > 0} and T_2 = −a on {T_2 < 0}. The event {T_1 < 0 < T_2} gives the other values. ∎

**Configurations.** For (u_0,…,u_m) ∈ (S^{m−1})^{m+1} let D_i = det(u_0,…,û_i,…,u_m) (u_i omitted), and J = {i : D_i ≠ 0}. Then
 Σ_{i=0}^m(−1)^iD_iu_i = 0,  (2.1)
and if J ≠ ∅ this is, up to a factor, the only linear relation between u_0,…,u_m. So |J| ≥ 2, and |J| = 2 means that the two vectors are parallel. Let ℓ_0,…,ℓ_m be independent with law ω, independent of the u_i, and T_i = (−1)^iD_iℓ_i·u_i. For fixed u_0,…,u_m the T_i are independent with mean 0.

If D_0 ≠ 0 and ℓ'·u_i = ℓ_i·u_i for i = 1,…,m, then (2.1) gives D_0ℓ'·u_0 = −Σ_{i≥1}T_i. So with Z = Z_ν
 Z∫E|ℓ'·u|dν(u) = ∫1_{D_0≠0}E|Σ_{i≠0}T_i|dν^{m+1}, Z∫E|ℓ_1·u|dν(u) = ∫E|T_0|dν^{m+1}.
A permutation of the u_i permutes the coefficients of the relation (2.1), up to a common sign. So we can symmetrise over the index 0:
 (m+1)Z·(left side − right side of E2) = ∫(Σ_{j∈J}E|Σ_{i∈J∖{j}}T_i| − Σ_{j∈J}E|T_j|)dν^{m+1}.  (2.2)

**The integrand is ≥ 0.** Let α_i = E|T_i|, i ∈ J. If |J| = 2 the integrand is 0. If |J| ≥ 3, Lemma 1 gives E|Σ_{i∈J∖{j}}T_i| ≥ max_{i≠j}α_i, and if α_1 ≥ α_2 ≥ … are the numbers in decreasing order, Σ_jmax_{i≠j}α_i − Σ_jα_j = α_2+(|J|−1)α_1−Σα_j = Σ_{j≥3}(α_1−α_j) ≥ 0.

**If |J| ≥ 3, the integrand is 0 only if ℓ·u_i = 0 for ω-a.e. ℓ and all i ∈ J.** Equality implies α_j = α_1 for j ≥ 3, hence all α_i are equal to a number α, and E|Σ_{i∈J∖{j}}T_i| = α for all j ∈ J. Suppose α > 0. By Lemma 1 |J|−1 = 2, say J = {0,1,2} after renumbering, and there are a,b with T_1 ∈ {a,−b}, T_2 ∈ {−a,b} a.s. (all four values are attained). The pairs (2,0) and (0,1) give T_0 ∈ {a,−b} and T_0 ∈ {−a,b}. So a = b, i.e. |D_iℓ·u_i| = a for i ∈ J and ω-a.e. ℓ. Take one such ℓ. By (2.1) the sum of the three numbers (−1)^iD_iℓ·u_i ∈ {a,−a}, i ∈ J, is 0. This is impossible. So α = 0.

**Strict inequality.** Suppose that the two sides of E2 are equal. Let W = {u : ℓ·u = 0 for ω-a.e. ℓ}, a linear subspace. For ν^{m+1}-a.e. configuration with |J| ≥ 3 all u_i, i ∈ J, are in W. Suppose W ≠ R^m. As ν is not supported in a hyperplane, ν(R^m∖W) > 0. For ν-a.e. u_0 ∉ W the following holds for ν^m-a.e. basis (u_1,…,u_m): |J| = 2, i.e. u_0 = ±u_i for some i. Fix such a u_0. If ν({±u_0}) = 0, this is impossible (there are bases, i.e. Z > 0). So ν({±u_0}) > 0, and ν^m-a.e. basis contains one of the vectors ±u_0. So the measure ν restricted to the complement of {±u_0} has no bases: it is supported in a hyperplane G. G does not contain u_0, since ν is not supported in a hyperplane. So ν has a segment summand, a contradiction. Hence W = R^m, and ω = δ_0. ∎

*Remarks.* (a) The inequality with ≥ holds for every ν which is not supported in a hyperplane, also for m = 1. (b) By homogeneity everything holds for measures on R^m∖{0} in the sense of section 1. (c) If ν has the segment summand {±u} ∪ G and ℓ vanishes on G for ω-a.e. ℓ, then equality holds; so the hypothesis is necessary.

## 3. Proof of E3

Write H = H_ν, Z = Z_ν, and let 𝓔(p,y) be the left side of E3. For u_1,…,u_m and p let D = det(u_1,…,u_m), D_i = det(u_1,…,p,…,u_m) (p at the i-th place), so that Dp = ΣD_iu_i.

**Reduction to y = H(p).** The number min(y|D|,|D_i|H(u_i)) is non-decreasing in y, and divided by y it is non-increasing. So 𝓔(p,y) ≥ 𝓔(p,H(p)) for y ≥ H(p) and 𝓔(p,y) ≥ (y/H(p))𝓔(p,H(p)) for y ≤ H(p). So it is enough to find κ₁ > 0 with 𝓔(p,H(p)) ≥ (1+κ₁)ZH(p) for all p ≠ 0. Both sides are homogeneous of degree 1 and continuous in p; by compactness of the sphere it is enough to prove 𝓔(p,H(p)) > ZH(p) for each p ≠ 0.

**The inequality with ≥.** H is a norm, so |D|H(p) = H(Dp) ≤ Σ|D_i|H(u_i). Therefore
 Σ_imin(H(p)|D|,|D_i|H(u_i)) ≥ min(H(p)|D|,Σ_i|D_i|H(u_i)) = H(p)|D|.  (3.1)
Integration gives 𝓔(p,H(p)) ≥ H(p)∫|D|dν^m = H(p)Z. This holds for every ν which is not supported in a hyperplane, also for m = 1; I call it the **weak form of E3**: 𝓔(p,y) ≥ Z·min(y,H(p)) for all p, y.

**Equality.** Suppose that 𝓔(p,H(p)) = ZH(p) for some p ≠ 0. Then for ν^m-a.e. basis (u_1,…,u_m) there is equality in (3.1). Let p = Σc_iu_i (c_i = D_i/D). If one of the numbers |D_i|H(u_i) is ≥ H(p)|D|, all other D_i are 0. Otherwise the sum in (3.1) is Σ|D_i|H(u_i). In both cases
 H(p) = Σ_iH(c_iu_i).  (3.2)
Let A be the support of ν, A = −A. Both sides of (3.2) are continuous in (u_1,…,u_m) on the set D ≠ 0, so (3.2) holds for all bases of R^m which consist of elements of A ("A-bases"). Since H(z) = ∫|det(z,x_2,…,x_m)|dν^{m−1}, and by continuity again, (3.2) says: for every A-basis (u_i) and all x_2,…,x_m ∈ A,
 the numbers c_idet(u_i,x_2,…,x_m), i = 1,…,m, are all ≥ 0 or all ≤ 0.  (3.3)
For an A-basis B = (u_1,…,u_m) let I(B) = {i : c_i ≠ 0}. We may replace u_i by −u_i, and so we assume c_i > 0 for i ∈ I(B).

*Step 1. Let B be an A-basis, x = Σξ_ju_j ∈ A, and i ≠ j in I(B). Then ξ_iξ_j ≤ 0.* Let i = 1, j = 2. Apply (3.3) with x_2 = x, x_3 = u_3, …, x_m = u_m: det(u_1,x,u_3,…) = ξ_2D and det(u_2,x,u_3,…) = −ξ_1D have the same sign (in the weak sense). So −ξ_1ξ_2 ≥ 0.

*Step 2. In the situation of Step 1, at most one of the numbers ξ_i, i ∈ I(B), is different from 0.* Suppose ξ_1 > 0 > ξ_2, 1, 2 ∈ I(B) (by Step 1 this is the only other case, up to numbering). B' = (x,u_2,…,u_m) is an A-basis, and
 p = (c_1/ξ_1)x+(c_2−c_1ξ_2/ξ_1)u_2+…, u_1 = (1/ξ_1)x−(ξ_2/ξ_1)u_2−….
So in the basis B' the first two coordinates of p are positive, and the first two coordinates of u_1 ∈ A are positive. This contradicts Step 1 for B' and the vector u_1.

*Step 3. Let B be an A-basis with |I(B)| ≥ 2 and 1 ∈ I(B). Then every x ∈ A with ξ_1 ≠ 0 is parallel to u_1.* We may assume ξ_1 > 0. By Step 2, x = ξ_1u_1+Σ_{j∉I(B)}ξ_ju_j. Suppose ξ_k ≠ 0 for some k ∉ I(B). In the A-basis B' = (x,u_2,…,u_m)
 p = (c_1/ξ_1)x+Σ_{i∈I(B)∖{1}}c_iu_i−(c_1/ξ_1)Σ_{j∉I(B)}ξ_ju_j, u_1 = (1/ξ_1)x−(1/ξ_1)Σ_{j∉I(B)}ξ_ju_j.
The coordinates of p with respect to x and u_k are not 0, and the same is true for u_1 ∈ A. This contradicts Step 2 for B'.

*Conclusion.* If there is an A-basis with |I(B)| ≥ 2, Step 3 shows that A∖{±u_1} is contained in the hyperplane spanned by u_2,…,u_m, which does not contain u_1. So ν has a segment summand, a contradiction. Otherwise |I(B)| = 1 for all A-bases, so every A-basis contains a vector parallel to p. Then p/|p| ∈ A, and A∖{±p/|p|} contains no basis; it lies in a hyperplane, which does not contain p, since A spans R^m. Again ν has a segment summand, a contradiction. So 𝓔(p,H(p)) > ZH(p) for all p ≠ 0. ∎

*Remark.* If ν has a segment summand {±u} ∪ G, then 𝓔(u,H(u)) = ZH(u): every basis contains ±u exactly once. So the hypothesis is necessary.

## 4. The map Φ² at a direct sum, and one bad point

Let m, n ≥ 1, d = m+n, R^d = R^m⊕R^n; points of R^d are written x = (p,q). Let ν_1, ν_2 be measures on R^m, R^n which are not supported in hyperplanes, H_a = H_{ν_a}, Z_a = Z_{ν_a}, and let ν_L = ν_1+ν_2 on R^m ∪ R^n ⊂ R^d. For x_1,…,x_{d−1} ∈ R^d let ∧x_j be the functional det(·,x_1,…,x_{d−1}).

**Types.** For x_j ∈ R^m ∪ R^n, ∧x_j ≠ 0 is possible only in two cases. *Type 1:* m−1 of the vectors are in R^m and n in R^n; then ∧x_j = ±det_n(q_1,…,q_n)·det_m(·,p_2,…,p_m) ∈ (R^m)*. *Type 2:* m of them are in R^m and n−1 in R^n; then ∧x_j = ±det_m(p_1,…,p_m)·det_n(·,q_2,…,q_n) ∈ (R^n)*. With c_1 = C(d−1,n), c_2 = C(d−1,m) (binomial coefficients) this gives
 Φ_d(ν_L) = μ_1+μ_2, μ_1 = c_1Z_2Φ_m(ν_1) on (R^m)*, μ_2 = c_2Z_1Φ_n(ν_2) on (R^n)*.  (4.1)
The points of Φ_d²(ν) are w = ∧_iv_i, v_i = ∧_jx_{ij}, where the (d−1)² points x_{ij} are taken from ν.

**Lemma 2.** (i) Φ_d²(ν_L) = c·Φ_m²(ν_1)+c'·Φ_n²(ν_2) with constants c, c' > 0. (ii) If Φ_m²(ν_1) ~ λ_1ν_1 and Φ_n²(ν_2) ~ λ_2ν_2, then Φ_d²(ν_L) ~ Λν_L with Λ = c_1^mc_2^nZ_1^nZ_2^mλ_1λ_2.

*Proof.* (4.1) for μ_1+μ_2 gives Φ_d²(ν_L) = c_1Z_{μ_2}Φ_m(μ_1)+c_2Z_{μ_1}Φ_n(μ_2), with the constants Z_μ of section 1. Here Φ_m(μ_1) = (c_1Z_2)^{m−1}Φ_m²(ν_1) and Φ_n(μ_2) = (c_2Z_1)^{n−1}Φ_n²(ν_2). This is (i). In case (ii), Z_{Φ_m(ν_1)} = ∫∫|g·x|dΦ_m²(ν_1)(x)dΦ_m(ν_1)(g) = λ_1∫∫|g·p|dν_1(p)dΦ_m(ν_1)(g) = λ_1Z_1, so Z_{μ_1} = (c_1Z_2)^mλ_1Z_1 and Z_{μ_2} = (c_2Z_1)^nλ_2Z_2. Insert this. ∎

In particular direct sums of solutions are solutions, and if a solution K is a direct sum Q_1⊕Q_2 of bodies Q_1 ⊂ R^m, Q_2 ⊂ R^n, then Q_1 and Q_2 are solutions (Lemma 2 (i): Φ_m²(ν_1) and Φ_n²(ν_2) are multiples of ν_1, ν_2).

**The deviation.** Let
 F(p,q) = min(H_1(p)/Z_1, H_2(q)/Z_2), 𝒟(ν) = ∫F dν.
F is even, continuous, homogeneous of degree 1, and F = 0 exactly on R^m ∪ R^n.

**One bad point.** Let b = (p,q) ∈ R^d. Consider the configurations (x_{ij}) in which exactly one point x_{i₀j₀} is b, and the other points are in R^m ∪ R^n in such a way that among the other d−2 points of the tuple i₀ there are m−1 points of R^m and n−1 points of R^n, and among the other d−2 tuples there are m−1 of type 1 and n−1 of type 2. Let 𝒥(b) be the integral of F(w) over these configurations with respect to ν_L for all points different from b (summed over all i₀, j₀ and all distributions of the types).

**Lemma 3.** Let ν_1, ν_2 be as in Lemma 2 (ii), and let at least one of them have no segment summand. There is κ > 0 with 𝒥(b) ≥ (1+κ)ΛF(b) for all b ∈ R^d.

*Proof.* Let p_2,…,p_m and q_2,…,q_n be the other points of the tuple i₀, G = det_m(·,p_2,…,p_m), K = det_n(·,q_2,…,q_n). Expansion of the determinant det_d((y_1,y_2),(p,q),p_2,…,p_m,q_2,…,q_n) gives
 v_{i₀} = (±det_n(q,q_2,…,q_n)·G, ±det_m(p,p_2,…,p_m)·K).  (4.2)
Let g_2,…,g_m ∈ (R^m)* and k_2,…,k_n ∈ (R^n)* be the functionals of the other tuples, and W = det(·,g_2,…,g_m) ∈ R^m, Y = det(·,k_2,…,k_n) ∈ R^n. In the same way, with det(G,g_2,…,g_m) = G(W) = det_m(W,p_2,…,p_m) and det(K,k_2,…,k_n) = det_n(Y,q_2,…,q_n),
 w = (±det_m(p,p_2,…,p_m)·det_n(Y,q_2,…,q_n)·W, ±det_n(q,q_2,…,q_n)·det_m(W,p_2,…,p_m)·Y).  (4.3)
There are e = (d−1)·C(d−2,m−1) choices for i₀ and the types of the other tuples, and e choices for j₀ and the places of the p_i, q_i. The laws of the g_i and k_i (all arrangements inside the tuples included) are μ_1 and μ_2. So W has the law Φ_m(μ_1) ~ (c_1Z_2)^{m−1}λ_1ν_1 and Y has the law Φ_n(μ_2) ~ (c_2Z_1)^{n−1}λ_2ν_2. Hence 𝒥(b) = e²(c_1Z_2)^{m−1}(c_2Z_1)^{n−1}λ_1λ_2·J(b) with
 J(b) = ∫∫min( H_1(W)|det(p,p_2,…,p_m)||det(Y,q_2,…,q_n)|/Z_1, H_2(Y)|det(q,q_2,…,q_n)||det(W,p_2,…,p_m)|/Z_2 ) dν_1^m(W,p_2,…,p_m)dν_2^n(Y,q_2,…,q_n).

By the symmetry of the sum in E3, E3 (or its weak form, with κ₁ = 0) says: for y ≥ 0
 ∫min(y|det(W,p_2,…,p_m)|,|det(p,p_2,…,p_m)|H_1(W))dν_1^m ≥ ((1+κ₁)/m)Z_1min(y,H_1(p)),  (4.4)
and the same holds for (n,ν_2) with a constant κ₂. By assumption we can take κ₁ > 0 or κ₂ > 0, the other one being 0. Put a = |det(Y,q_2,…,q_n)|. For fixed (Y,q_2,…,q_n) with a > 0 use (4.4) with y = Z_1H_2(Y)|det(q,q_2,…,q_n)|/(Z_2a) and multiply by a/Z_1 (for a = 0 the integrand vanishes):
 J(b) ≥ ((1+κ₁)/m)∫min( Z_1H_2(Y)|det(q,q_2,…,q_n)|/Z_2, H_1(p)|det(Y,q_2,…,q_n)| )dν_2^n
  ≥ ((1+κ₁)/m)(Z_1/Z_2)·((1+κ₂)/n)Z_2·min(H_1(p)Z_2/Z_1,H_2(q)) = ((1+κ₁)(1+κ₂)/(mn))Z_1Z_2F(b).
Finally e = nc_1 = mc_2, so e²(c_1Z_2)^{m−1}(c_2Z_1)^{n−1}λ_1λ_2Z_1Z_2/(mn) = c_1^mc_2^nZ_2^mZ_1^nλ_1λ_2 = Λ. ∎

## 5. Proof of E1

**Theorem 4 (two blocks).** Let Q_1 ⊂ R^m and Q_2 ⊂ R^n be solutions, at least one of them without segment summand, L = Q_1⊕Q_2 ⊂ R^d. Let K_k be solutions in R^d with d(K_k,L) → 1. Then for all large k, K_k is a linear image of Q_{1,k}⊕Q_{2,k} with solutions Q_{1,k} → Q_1 in R^m and Q_{2,k} → Q_2 in R^n (in the Hausdorff metric).

**Theorem 4 implies E1, with the addition that Q'_a is as close to Q_a as we want.** Induction on s; s = 1 is trivial (Q'_1 = K). For s ≥ 2 number the bodies so that Q_1 has no segment summand. L' = Q_2⊕…⊕Q_s is a solution (Lemma 2). By Theorem 4 (and an argument by contradiction with sequences) a solution K which is sufficiently close to L is a linear image of Q'_1⊕K', where the solutions Q'_1, K' are close to Q_1, L'. By the induction hypothesis K' is a linear image of Q'_2⊕…⊕Q'_s. ∎

**Proof of Theorem 4.**

**5.1. Preparation.** Let ν_1, ν_2 be the generating measures of Q_1, Q_2 on the unit spheres of R^m, R^n, and ν_L = ν_1+ν_2 the one of L. By (1.2) and Lemma 2, Φ_m²(ν_1) ~ λ_1ν_1, Φ_n²(ν_2) ~ λ_2ν_2, Φ_d²(ν_L) ~ Λν_L. The bodies K_k and L are origin-symmetric, and after linear transformations K_k → L. Let ν^k be the generating measure of K_k on S^{d−1}. The masses are bounded, and the cosine transform determines an even measure; so ν^k → ν_L weakly. For a linear map T, Z(Tν) = TZ(ν). F, 𝒟 are as in section 4 (defined with ν_1, ν_2, so they do not depend on k).

*Normalisation.* For α ∈ Hom(R^n,R^m), β ∈ Hom(R^m,R^n) let N(α,β)(p,q) = (p+αq,q+βp), and 𝒰 = {N(α,β) : |α| ≤ ½, |β| ≤ ½}, a compact set of invertible maps. Let N(α_k,β_k) ∈ 𝒰 be a map for which 𝒟(Nν^k) is minimal, N ∈ 𝒰. Then α_k → 0, β_k → 0: if N(α,β) is a limit point, then 𝒟(N(α,β)ν_L) ≤ lim 𝒟(ν^k) = 𝒟(ν_L) = 0, so F(p,βp) = 0 for ν_1-a.e. p and F(αq,q) = 0 for ν_2-a.e. q; so βp = 0 ν_1-a.e., hence β = 0, and α = 0. We replace K_k by N(α_k,β_k)K_k and ν^k by the generating measure of this body on S^{d−1}. Again ν^k → ν_L. Put D_k = 𝒟(ν^k) → 0. The minimality gives: for fixed α, β and every sequence ε_k → 0
 𝒟(N(ε_kα,ε_kβ)ν^k) ≥ (1−o(1))D_k.  (5.1)
Indeed N(ε_kα,ε_kβ)N(α_k,β_k) = diag(1+ε_kαβ_k,1+ε_kβα_k)·N(α'_k,β'_k) with α'_k = (1+ε_kαβ_k)^{−1}(α_k+ε_kα) → 0 and β'_k = (1+ε_kβα_k)^{−1}(β_k+ε_kβ) → 0, the second factor is in 𝒰 for large k, and F(Mp,M'q) ≥ (1−o(1))F(p,q) if M, M' → 1, because H_1, H_2 are norms.

*The equation.* Φ_d²(ν^k) ~ λ_kν^k, and λ_k → Λ, since ∫|x|dΦ_d²(ν^k) → ∫|x|dΦ_d²(ν_L) (the integral of a continuous function with respect to a product of the measures ν^k).

*The case D_k = 0.* Then ν^k is supported in R^m ∪ R^n, so K_k = Q_{1,k}⊕Q_{2,k}, where Q_{1,k}, Q_{2,k} are generated by the restrictions of ν^k; they converge to Q_1, Q_2, and they are solutions by Lemma 2. This is the assertion. **So we suppose that D_k > 0 for infinitely many k, pass to this subsequence, and derive a contradiction.** We pass to further subsequences without changing the notation. C denotes constants which do not depend on k.

**5.2. Points near the blocks.** Let ρ_k be the image of the measure |p|dν^k on {|q| ≤ |p|} under (p,q) ↦ (p/|p|,q/(D_k|p|)) ∈ S^{m−1}×R^n, and ρ'_k the image of |q|dν^k on {|p| < |q|} under (p,q) ↦ (p/(D_k|q|),q/|q|) ∈ R^m×S^{n−1}. On {|q| ≤ |p|} we have F(p,q) ≥ |q|/C. So ∫|t|dρ_k(p̂,t) = D_k^{−1}∫_{|q|≤|p|}|q|dν^k ≤ C, and in the same way ∫|s|dρ'_k(s,q̂) ≤ C. So these measures are tight, and after passing to a subsequence ρ_k → ρ and ρ'_k → ρ' weakly, ∫|t|dρ ≤ C, ∫|s|dρ' ≤ C. The marginal of ρ on S^{m−1} is ν_1, and the marginal of ρ' on S^{n−1} is ν_2, because ν^k → ν_L and {|p| = |q|} is a null set of ν_L.

I use the following form of Fatou's lemma: if σ_k → σ weakly (on a complete separable metric space), g_k ≥ 0 are Borel functions and liminf g_k(z_k) ≥ g(z) whenever z_k → z, then liminf∫g_kdσ_k ≥ ∫g dσ (Skorokhod's representation and Fatou's lemma). Products of weakly convergent measures converge weakly.

**5.3. A fixed point equation for ρ.** Let (p_1,t_1),…,(p_m,t_m) be random points with the law proportional to |det(p_1,…,p_m)|dρ^m, and let B ∈ Hom(R^m,R^n) be the random linear map with Bp_i = t_i, i = 1,…,m. Let B_1,…,B_n be independent copies of B and, independent of them, (k_1,…,k_n) with the law proportional to |det(k_1,…,k_n)|dν̃_2^n, where ν̃_2 = Φ_n(ν_2) on (R^n)*. Let B' be the random linear map with k_j∘B' = k_j∘B_j, j = 1,…,n. Let ρ⁺ be the image of ν_1⊗law(B') under (p,B') ↦ (p,B'p).

**Lemma 5.** ρ = ρ⁺.

*Proof.* Let f ≥ 0 be a bounded continuous function on S^{m−1}×R^n, f(−p,−t) = f(p,t). Put f_k(p,q) = |p|f(p/|p|,q/(D_k|p|)) if |q| ≤ |p|, and f_k = 0 otherwise; f_k is even and homogeneous of degree 1. Then
 ∫f dρ_k = ∫f_kdν^k = λ_k^{−1}∫f_k(w)∏dν^k(x_{ij}), w = ∧_i∧_jx_{ij}.
We get a lower bound if we integrate only over the *main configurations of type 1*: m−1 tuples (x_{ij})_j consist of m−1 points of {|q| ≤ |p|} and n points of {|p| < |q|} (type 1), and n tuples consist of m points of {|q| ≤ |p|} and n−1 points of {|p| < |q|} (type 2). f_k(w) is homogeneous of degree 1 in each x_{ij}; so we may write x_{ij} = (p̂_{ij},D_kt_{ij}) with the measure ρ_k in the first case, x_{ij} = (D_ks_{ij},q̂_{ij}) with the measure ρ'_k in the second case. Let these variables converge to limits (p̂_{ij},t_{ij}), (s_{ij},q̂_{ij}), and let w⁰ ∈ R^m be the vector w for the points (p̂_{ij},0), (0,q̂_{ij}). Then w → w⁰. Suppose w⁰ ≠ 0. Then for each tuple i of type 2 the m vectors p̂_{ij} are a basis of R^m, and v_i = (v_{i1},v_{i2}) vanishes on its vectors x_{ij} = (p̂_{ij},D_kt_{ij}). So v_{i1} = −D_kv_{i2}∘B_i^{(k)}, where B_i^{(k)} is the linear map with p̂_{ij} ↦ t_{ij}; B_i^{(k)} converges to the corresponding map B_i of the limit configuration, and v_{i2} → k_i := ±det(p̂_{ij})_j·K_i, K_i = det_n(·,q̂_{ij}) (n−1 vectors). As v_i(w) = 0, w = (w_1,w_2) satisfies v_{i2}(w_2) = D_kv_{i2}(B_i^{(k)}w_1) for the n tuples i of type 2. Since w⁰ ≠ 0, the k_i are a basis of (R^n)*. So w_2/D_k → B'w⁰, where k_i∘B' = k_i∘B_i for these n indices, and f_k(w) → |w⁰|f(w⁰/|w⁰|,B'w⁰/|w⁰|). By Fatou's lemma
 ∫f dρ ≥ Λ^{−1}Σ∫_{w⁰≠0}|w⁰|f(w⁰/|w⁰|,B'w⁰/|w⁰|)∏dρ∏dρ',  (5.2)
the sum is over the arrangements of the types. Here w⁰ = ±det(k_i)_i·W, where W = det(·,g's) comes from the m−1 tuples of type 1, and |det(k_i)_i| = ∏_i|det(p̂_{ij})_j|·|det(K_i)_i|. So with respect to the measure |w⁰|∏dρ∏dρ' the following are independent: W, whose law has the direction part Φ_m(μ_1) ~ const·ν_1; the n families (p̂_{ij},t_{ij})_j with the densities |det(p̂_{ij})_j|; and the family (K_i)_i with the density |det(K_i)_i| with respect to ν̃_2^n. (The marginals of ρ, ρ' are ν_1, ν_2.) So the right side of (5.2) is const·∫f dρ⁺. The constant is 1: for f = 1 the sum in (5.2) is the integral of |x| over the part of Φ_d²(ν_L) in R^m, i.e. Λν_1(S^{m−1}), and ρ⁺ has the mass ν_1(S^{m−1}). So ∫f dρ ≥ ∫f dρ⁺ for all these f, and both measures have the same mass. Hence ρ = ρ⁺ (both are even). ∎

**5.4. Linear regime: rigidity by E2.** By Lemma 5 there is a probability measure ω on Hom(R^m,R^n) (the law of B') such that ρ is the law of (p,B'p), p ~ ν_1 independent of B' ~ ω. Since ∫|t|dρ < ∞ and ν_1 is not supported in a hyperplane, E|B'| < ∞. Let β = E B'.

**Lemma 6.** ω = δ_β. So t = βp for ρ-a.e. (p,t). In the same way there is α ∈ Hom(R^n,R^m) with s = αq for ρ'-a.e. (s,q).

*Proof.* By the definition of B and by Lemma 5, Bp_i = X_ip_i (i = 1,…,m), where X_1,…,X_m ~ ω are independent, independent of (p_1,…,p_m), and (p_1,…,p_m) has the law proportional to |det|dν_1^m. Put X̃_i = X_i−β, B̃ = B−β, B̃_j = B_j−β, B̃' = B'−β. Then B̃p_i = X̃_ip_i and k_j∘B̃' = k_j∘B̃_j, and E X̃_i = 0.

(a) Let k ∈ (R^n)*. The functionals ℓ_i = k∘X̃_i on R^m are independent, identically distributed, integrable, with mean 0, and ℓ' = k∘B̃ satisfies ℓ'(p_i) = ℓ_i(p_i). By E2 for ν_1 (Remark (a) in section 2 for the weak inequality)
 ∫E|k(B̃p)|dν_1(p) ≥ ∫E|k(X̃_1p)|dν_1(p),
and if ν_1 has no segment summand, the inequality is strict unless k∘X̃_1 = 0 a.s.

(b) From det(p_1,…,p_m)B̃p = Σ_idet(p_1,…,p,…,p_m)X̃_ip_i (p at the i-th place) we get E|B̃p| < ∞, and E B̃p = 0 (take first the expectation with respect to the X̃_i). Let p ∈ R^m. The vectors B̃_jp ∈ R^n, regarded as functionals on (R^n)*, are independent copies of B̃p, and k_j(B̃'p) = k_j(B̃_jp), j = 1,…,n. By E2 for the measure ν̃_2 on (R^n)*, which is not supported in a hyperplane,
 ∫E|k(B̃'p)|dν̃_2(k) ≥ ∫E|k(B̃p)|dν̃_2(k),
and if ν̃_2 has no segment summand, the inequality is strict unless B̃p = 0 a.s.

For a random X ∈ Hom(R^m,R^n) let S(X) = ∫∫E|k(Xp)|dν_1(p)dν̃_2(k); S(X) = 0 only if X = 0 a.s. By (b) and (a), S(B̃') ≥ S(B̃) ≥ S(X̃_1), and S(X̃_1) = S(B̃') < ∞, since X_1 and B' have the same law ω. So there is equality in both places. Suppose ω ≠ δ_β; then S(B̃) = S(X̃_1) > 0. If ν_1 has no segment summand, (a) is strict for a set of functionals k of positive ν̃_2-measure (all k for which k∘X̃_1 is not a.s. 0), a contradiction. If ν_2 has no segment summand, then ν̃_2 has none: otherwise (R^n)* = ⟨u⟩⊕G with ν̃_2 supported in ⟨u⟩ ∪ G, and by (4.1) λ_2ν_2 ~ Φ_n(ν̃_2) would have a segment summand (n ≥ 2, because for n = 1 every measure has a segment summand). So (b) is strict for a set of points p of positive ν_1-measure, a contradiction.

The assertion on ρ' follows by exchanging the two blocks. ∎

**5.5. The other points carry almost all of the deviation.** By Lemma 6, limsup_k∫_{|t|≤R}|t−βp|dρ_k ≤ ∫_{|t|≤R}|t−βp|dρ = 0 for every R, and the same holds for ρ'_k. So there are R_k → ∞ with R_kD_k → 0 and
 ∫_{|t|≤R_k}|t−βp|dρ_k → 0, ∫_{|s|≤R_k}|s−αq|dρ'_k → 0.  (5.3)
Let N_k = {|q| ≤ R_kD_k|p|}, N'_k = {|p| ≤ R_kD_k|q|} and E_k = R^d∖(N_k ∪ N'_k). For large k, R_kD_k < 1 and N_k ∩ N'_k = {0}. Let S_k = N(−D_kα,−D_kβ), S_k(p,q) = (p−D_kαq,q−D_kβp). On N_k, F(S_kx) ≤ C|q−D_kβp|, so ∫_{N_k}F(S_kx)dν^k ≤ CD_k∫_{|t|≤R_k}|t−βp|dρ_k = o(D_k), and the same holds for N'_k. On E_k we have |p| > R_kD_k|q| and |q| > R_kD_k|p|, so |D_kαq| ≤ |α||p|/R_k, |D_kβp| ≤ |β||q|/R_k and F(S_kx) ≤ (1+C/R_k)F(x). By (5.1)
 (1−o(1))D_k ≤ 𝒟(S_kν^k) ≤ o(D_k)+(1+o(1))∫_{E_k}F dν^k.
Since ∫_{E_k}F dν^k ≤ D_k,
 ∫_{E_k}F dν^k = (1−o(1))D_k.  (5.4)

**5.6. Contradiction by E3.** For b ∈ E_k let 𝒥_k(b) be the integral of F(w) over the configurations of Lemma 3, where "point of R^m" is replaced by "point of N_k", "point of R^n" by "point of N'_k", and ν_L by ν^k. The configurations with exactly one point in E_k and all other points in N_k ∪ N'_k are only a part of all configurations, so
 λ_kD_k = 𝒟(Φ_d²(ν^k)) ≥ ∫_{E_k}𝒥_k(b)dν^k(b).  (5.5)

**Lemma 7.** liminf_kinf_{b∈E_k}𝒥_k(b)/F(b) ≥ (1+κ)Λ, with κ > 0 from Lemma 3.

With (5.4) and (5.5) this gives λ_kD_k ≥ (1−o(1))(1+κ)ΛD_k, and k → ∞ gives Λ ≥ (1+κ)Λ, a contradiction. This proves Theorem 4. ∎

*Proof of Lemma 7.* Take b_k = (|p_k|p̂_k,|q_k|q̂_k) ∈ E_k for which the quotient is at most its infimum plus 1/k, and pass to a subsequence for which p̂_k → p̂, q̂_k → q̂ (unit vectors) and r_k = |q_k|/|p_k| → r ∈ [0,∞]. Since F(w) is homogeneous of degree 1 in every point, we may write the other points as (p̂_{ij},D_kt_{ij}) with the measure ρ_k restricted to |t| ≤ R_k, and (D_ks_{ij},q̂_{ij}) with the measure ρ'_k restricted to |s| ≤ R_k; these restricted measures converge weakly to ρ and ρ' because R_k → ∞. Let the variables (p̂_{ij},t_{ij}), (s_{ij},q̂_{ij}) converge. I claim that then, with vectors ŵ_1 ∈ R^m, ŵ_2 ∈ R^n,
 w = (|p_k|(ŵ_1+o(1)),|q_k|(ŵ_2+o(1))),
 ŵ_1 = ±det_m(p̂,p_2,…,p_m)det_n(Y,q_2,…,q_n)W, ŵ_2 = ±det_n(q̂,q_2,…,q_n)det_m(W,p_2,…,p_m)Y,  (5.6)
where W, Y, p_i, q_i are formed as in the proof of Lemma 3 from the limits (p̂_{ij},0), (0,q̂_{ij}).

*The tuple i₀.* v_{i₀} = (v_1,v_2), and for z ∈ R^m, v_1(z) = ±det_d((z,0),b_k,x_2,…,x_{d−1}). Expand the determinant with respect to all points into components in R^m and in R^n. In a non-zero term m of the d vectors contribute their R^m-component and n their R^n-component. If b_k contributes (0,q_k), then the term without a factor D_k is ±det_m(z,p_2,…,p_m)det_n(q_k,q_2,…,q_n), and the other terms are O(D_k)|q_k||z|. If b_k contributes (p_k,0), then z and p_k use two of the m places in R^m, so that at least one of the m−1 points of N_k contributes its R^n-component D_kt_{ij}; these terms are O(D_k)|p_k||z| = O(1/R_k)|q_k||z|, because b_k ∈ E_k. So v_1 = |q_k|(v̂_1+o(1)) with v̂_1 = ±det_n(q̂,q_2,…,q_n)G, and in the same way v_2 = |p_k|(v̂_2+o(1)) with v̂_2 = ±det_m(p̂,p_2,…,p_m)K.

*The other tuples.* For a tuple of type 1, v_i = (g_i+o(1),O(D_k)), and for a tuple of type 2, v_i = (O(D_k),k_i+o(1)). Expand w = ∧v_i in the same way. In w_1 the terms with v_2 give ±det(v_2,k_2,…,k_n)W+o(|p_k|), and the terms with v_1 contain a factor D_k, so that they are O(D_k|q_k|) = O(|p_k|/R_k). In the same way for w_2. This is (5.6).

Let η_a = H_a/Z_a, A = η_1(ŵ_1), A' = η_1(p̂) > 0, U = η_2(ŵ_2), U' = η_2(q̂) > 0. Then F(w)/F(b_k) = min(η_1(ŵ_1+o(1)),r_kη_2(ŵ_2+o(1)))/min(η_1(p̂_k),r_kη_2(q̂_k)), and its liminf is at least

* min(A,rU)/min(A',rU') if 0 < r < ∞;
* 1_{A>0}U/U' if r = 0 (divide numerator and denominator by r_k; for A = 0 the bound 0 is trivial);
* 1_{U>0}A/A' if r = ∞.

These limit functions depend only on the p̂_{ij}, q̂_{ij}, whose laws are ν_1, ν_2. By Fatou's lemma (sum over all arrangements), if 0 < r < ∞,
 liminf 𝒥_k(b_k)/F(b_k) ≥ 𝒥(p̂,rq̂)/F(p̂,rq̂) ≥ (1+κ)Λ
by Lemma 3. For r = 0 the lower bound is Σ∫1_{A>0}U/U' = lim_{r↓0}Σ∫min(A/r,U)/U' = lim_{r↓0}𝒥(p̂,rq̂)/F(p̂,rq̂) ≥ (1+κ)Λ (monotone convergence; min(A,rU) belongs to 𝒥(p̂,rq̂) by (4.3)). The case r = ∞ is the same with exchanged blocks. ∎

*Remarks.* (a) The hypothesis on the segment summands is necessary: for Q_1 = Q_2 = [−1,1], L is a square, and all origin-symmetric planar bodies are solutions. (b) The proof is by contradiction and gives no value of ε. (c) The linear regime (points at distance O(D_k) from the blocks) is excluded by the strict inequality E2 alone, because the limit law ω is an exact fixed point; the uniform constant is needed only in E3.

## 6. Proof of E4

**The blocks.** For C = −C ⊂ R², vol_1(C|u^⊥) is the width of C in the direction orthogonal to u, i.e. ΠC = 2𝐉C, where 𝐉 is the rotation by π/2, and Π²C = 4𝐉²C = 4C. So every origin-symmetric planar convex body is a solution, and conversely, since ΠQ is always origin-symmetric, every solution in R² is origin-symmetric. Balls are solutions, hence also ellipsoids with centre o. Direct sums of solutions are solutions (Lemma 2, or the formula for Π(K⊕M)); in particular [−1,1]^r is a solution. A planar body has a segment summand if and only if it is a parallelogram; so C_i has none. An ellipsoid E_j ⊂ R³ is strictly convex, so it is not a linear image of M⊕[−1,1]. So among the solutions C_1,…,C_k, E_1,…,E_t, [−1,1]^r at most the last one (r ≥ 1) has a segment summand.

**Conclusion.** Let K be a solution close to L. By E1 in the form proved in section 5, K is a linear image of C'_1⊕…⊕C'_k⊕E'_1⊕…⊕E'_t⊕P, where C'_i ⊂ R², E'_j ⊂ R³ and P ⊂ R^r are solutions which are as close to C_i, E_j and [−1,1]^r as we want. C'_i is a planar body. E'_j is a solution in R³ close to an ellipsoid, so it is an ellipsoid (first fact that may be used). If r = 0 there is no P; if r = 1, P is a segment; if r = 2, P is a planar body; if r = 3, P is a solution in R³ close to a cube, so it is a linear image of C×[−1,1] with C = −C ⊂ R² (second fact). In all cases K is a linear image of a direct sum of planar bodies, three-dimensional ellipsoids and segments. ∎

*Remarks.* (a) Conversely all these direct sums are solutions. (b) *What the proof uses.* For t = 0 and r ≤ 2 nothing is used except E1. The first fact (solutions in R³ near an ellipsoid) is needed for t ≥ 1; it is Theorem 7 (b) of the verified paper `paper/projection-body-fixed-points-3d`. The second fact (solutions in R³ near a parallelepiped) is needed only for r = 3. **I found it in neither of the two sources which I was allowed to read:** the paper proves that a solution in R³ is a prism or strictly convex and smooth, and the sheet N108 says "We do not know whether strictly convex solutions can be close to a parallelepiped" and proves the result only near prisms whose base is not a parallelogram. I used the fact because the statements file allows it, and I did not check it. So E4 is proved without reservation for r ≤ 2, and for r = 3 relative to this fact. (c) The method of section 5 does not give the second fact: in every decomposition of a parallelepiped into two or three blocks all blocks have a segment summand, and E2, E3 are not strict there. (d) The closeness of the blocks is used in the proof of E4, and it is not contained in the wording of E1. It would be better to state E1 with the addition "and Q'_a is close to Q_a"; the proof in section 5 gives this. (e) For r ≥ 4 the same argument reduces the question to the solutions in R^r near the cube [−1,1]^r.

## 7. Sources, tests, log

**Imported theorems.** (1) An even finite measure on S^{m−1} is determined by its cosine transform (Aleksandrov; see R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed., section 3.5). (2) The volume formula for zonotopes. (3) Skorokhod's representation theorem and the weak convergence of products of weakly convergent finite measures on complete separable metric spaces. (4) The facts listed in the statements file: every solution is an origin-symmetric zonoid; Π(K⊕M) = |M|ΠK⊕|K|ΠM (not used, it is also contained in Lemma 2); for E4 the two facts in R³ discussed in Remark (b) of section 6. The first of them is Theorem 7 (b) of the verified paper; its hypothesis is only closeness in the Banach–Mazur distance, which is what E4 needs.

**Literature** (four searches, made after sections 1–6 were written). I found no source which contains E1, E2, E3 or E4. Known are: W. Weil (Arch. Math. 22 (1971)): the polytopes with Π²K homothetic to K are the linear images of products of segments and symmetric polygons; C. Saroglou, A. Zvavitch (J. Funct. Anal. 272 (2017)) and M. Ivaki (Mathematika 64 (2018)): ellipsoids are locally unique near the ball under regularity assumptions; O. Ortega-Moreno, F. Schuster (Adv. Math. 392 (2021)): the same for more general Minkowski valuations. The recent work on Petty's inequality concerns the minimisers of |ΠK||K|^{1−d} and does not classify solutions near direct sums. The connection between E|det| and zonoids is due to R. Vitale (Ann. Appl. Probab. 1 (1991)); E2 and E3 are not in the papers on random determinants which I found.

**Tests** (`code_blind_A3/`, floating point, exact enumeration of discrete measures). `test_E2_E3.py`: E2 and E3 for random discrete measures in dimensions 2, 3, 4 (all quotients > 1), and the equality cases: for a hexagon plus a segment and ω on the line of the segment E2 is an equality, and E3 is an equality at the direction of the segment. `test_two_step.py`: the constant Λ of Lemma 2 (agreement to 9 digits); the growth of 𝒟 for one bad point: factor ≥ 4/3 for a hexagon plus a segment, exactly 1 for a square plus a segment (the excluded case); the same in R⁴; growth of small deviations with mean 0 by factors 1.12–1.21.

**Log (Pacific times, 22 December 2026).** 10:10 statements file read; 10:21 tests; 10:22–10:26 sections 1–6 written, at level 1; only after this I read the sheet N108 and the introduction of the verified paper. 10:28–10:29 literature search; no result came from a copy of this repository. No hints file was asked for or opened, no forbidden file was opened, no git command was used.
