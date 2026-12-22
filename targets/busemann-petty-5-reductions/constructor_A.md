Curated by Paata Ivanisvili

# N112, the fifth Busemann–Petty problem: three reductions

**Problem:** N112 (sheet `problems/N112-the-fifth-busemann-petty-problem/`), Problem 5 of Busemann and Petty (1956).
**Working time:** 21 December 2026, 23:27 PT to the time in `MAIN_READY.txt`. Constructor A of `targets/busemann-petty-5-reductions/`.

**STATUS: PARTIAL (the statements below are proved; not yet audited).** The problem itself stays open. Proved are: (A) in every dimension n ≥ 3, exact identities for a solution K and the equivalence "K is an ellipsoid ⇔ ΠK = C·K° ⇔ the function ψ = h_{ΠK} − C‖·‖_K is sub- or superharmonic for some Euclidean structure"; this makes item (a) of the sheet independent of an unrefereed preprint. (B) In ℝ³ every solution satisfies ¾ ≤ C/|K| < 0.886, with equality on the left only for ellipsoids, so Problem 5 in ℝ³ is equivalent to C ≤ ¾|K|; the main input is an inequality of F. D. Fei (unrefereed deposit), whose proof is written out here with all details and with credit. (C) The hoped-for general inequality min_u h_K(u)|K∩u^⊥| ≤ ¾|K| in ℝ³, which would finish the proof, is false: an explicit polytope with 38 vertices, checked by hand and in exact arithmetic. Not claimed: any solution of Problem 5, anything about the maximin problem in dimension n ≥ 4.

## 0. Claims

> **Notation.** n ≥ 3; K = −K ⊂ ℝⁿ is a convex body (compact, convex, nonempty interior); h_K support function, ‖·‖_K gauge, K° polar body, |·| volume in the respective dimension and Euclidean norm; A_K(u) = |K ∩ u^⊥| for u ∈ S^{n−1}; IK the intersection body (radial function A_K); ΠK the projection body, h_{ΠK}(x) = |x|·|K|x^⊥|. *Ellipsoid* = linear image of the unit ball.
> **Equation (1):** h_K(u)·A_K(u) = C for all u ∈ S^{n−1}. For a solution K put ψ = h_{ΠK} − C‖·‖_K.
>
> **Theorem A** (n ≥ 3). Let K satisfy (1).
> (A1) If x ∈ ∂K, u is an outer unit normal at x and P_{x,u}y = y − (⟨y,u⟩/⟨x,u⟩)x, then ψ(x) = h_K(u)(|P_{x,u}K| − |K∩u^⊥|). So ψ ≥ 0.
> (A2) ∫F(‖x‖_K)dD²ψ(x) = 0 for every F ∈ C^∞([0,∞)) with compact support that is constant near 0. So D²ψ(rK) = 0 for every r > 0.
> (A3) Equivalent are: (i) K is an ellipsoid; (ii) ψ = 0, i.e. ΠK = C·K°; (iii) for some positive definite symmetric matrix (m_{ij}) the signed measure Σm_{ij}∂_i∂_jψ is ≥ 0, or ≤ 0. In particular K is an ellipsoid if ψ is convex (C·K° is a Minkowski summand of ΠK) or concave.
>
> **Theorem B** (n = 3). (F): for every origin-symmetric convex body K ⊂ ℝ³ and T = (IK)°, ∫_K h_{ΠT}(y)dy ≤ 1.
> (B1) If K ⊂ ℝ³ satisfies (1) and (F) holds, then C(C − ¾|K|) ≥ ∫_Kψ ≥ 0; hence C ≥ ¾|K|, with equality iff K is an ellipsoid.
> (B2) If K ⊂ ℝ³ satisfies (1), then C < (9π²/128)^{1/3}|K| < 0.886|K|.
> (B3) If (F) holds, Problem 5 has a positive answer in ℝ³ iff C ≤ ¾|K| for every solution K ⊂ ℝ³ of (1).
> (B4) (F) is true [F. D. Fei, Proposition 3].
>
> **Theorem C** (n = 3). Let K₀ = conv{(±40,±40,±40), all permutations of (±70,0,0), all permutations of (±53,±27,±27)}. Then |K₀| = 965680 and min_u h_{K₀}(u)A_{K₀}(u)/|K₀| = 2191455/2921182 = 0.750194… > ¾. For ellipsoids the quotient is ¾ for all u. So ellipsoids do not maximize min_u h_K(u)A_K(u)/|K| in ℝ³.

**Claim ledger.**

| Claim | Status |
|---|---|
| (A1), (A2) | [proved], Sections 1.2, 1.3 |
| (A3) | [proved], Section 1.4; uses James's theorem (1947) |
| (B1), (B3) | [proved] with (F) as hypothesis, Section 2 |
| (B2) | [proved], Section 2; uses Busemann (1953) and Iriyeh–Shibata (2020) |
| (B4) = (F) | [proved], Section 3; this is Fei's proof, rewritten with all steps |
| Theorem C | [proved], Section 4 (by hand); also certified in exact rational arithmetic (`code_A/exact_certificate.py`) |

---

## 1. Theorem A

### 1.1. Preparations

*Ellipsoids solve (1), and ψ = 0 for them.* For the unit ball B, h = 1, A_B = κ_{n−1} (volume of the unit ball of ℝ^{n−1}), so C = κ_{n−1}, h_{ΠB}(x) = κ_{n−1}|x| and ψ = 0. Let T ∈ GL(n), K = TB, and w ∈ ℝⁿ∖{0}. Then h_K(w) = |T*w|. The volume |K∩w^⊥| is computed from B∩(T*w)^⊥ = T^{−1}(K∩w^⊥): for a linear bijection T and a hyperplane with normal T*w one has |T(M)| = |det T|·(|w|/|T*w|)·|M| for M ⊂ (T*w)^⊥. (Take a cylinder over M with height in the direction of any vector e: |M|·|⟨e,T*w⟩|/|T*w| is its volume, and the image has the volume |T(M)|·|⟨Te,w⟩|/|w|, with ⟨Te,w⟩ = ⟨e,T*w⟩.) So |K∩w^⊥| = |det T|κ_{n−1}|w|/|T*w|, and for |w| = 1, h_K(w)A_K(w) = |det T|κ_{n−1} = C. Moreover, for every convex body K and every vector x, h_{ΠK}(x) = |x|·|K|x^⊥| = |K+[0,x]| − |K| (integrate over the lines parallel to x: each line that meets K meets K+[0,x] in a segment that is longer by |x|). Hence h_{Π(TB)}(x) = |det T|·(|B+[0,T^{−1}x]| − |B|) = |det T|·h_{ΠB}(T^{−1}x) = |det T|κ_{n−1}|T^{−1}x| = C‖x‖_{TB}, that is ψ = 0.

*Regularity.* h_{ΠK} and ‖·‖_K are convex, even and positively homogeneous of degree 1 (h_{ΠK} by Cauchy's formula below). So ψ is a continuous difference of convex functions; its second distributional derivatives are locally finite signed Borel measures. For ℋ^{n−1}-almost every q ∈ ∂K there is exactly one outer unit normal ν(q); S_K is the image of ℋ^{n−1}⌞∂K under ν (surface area measure).

*Cauchy's formula:* h_{ΠK}(x) = |x|·|K|x^⊥| = ½∫_{S^{n−1}}|⟨x,v⟩|dS_K(v).

### 1.2. Proof of (A1)

Let x ∈ ∂K and u an outer unit normal at x; then ⟨x,u⟩ = h_K(u) > 0. The orthogonal projection p onto x^⊥ satisfies p = p∘P_{x,u}, because y − P_{x,u}y is a multiple of x. So p maps P_{x,u}K ⊂ u^⊥ onto K|x^⊥, and p: u^⊥ → x^⊥ is a linear bijection that multiplies (n−1)-dimensional volumes by |⟨u,x/|x|⟩| = ⟨x,u⟩/|x|, the cosine of the angle between the two hyperplanes. Hence

h_{ΠK}(x) = |x|·|K|x^⊥| = ⟨x,u⟩·|P_{x,u}K| = h_K(u)·|P_{x,u}K|.

Since ‖x‖_K = 1 and C = h_K(u)|K∩u^⊥|, this gives the formula. As P_{x,u} is the identity on u^⊥, K∩u^⊥ ⊂ P_{x,u}K, so ψ(x) ≥ 0. By homogeneity ψ ≥ 0 on ℝⁿ. ∎

### 1.3. Proof of (A2)

Let F be as in (A2) and c_F = −∫₀^∞F'(r)r^{n−1}dr.

*Step 1.* ∫F(‖x‖_K)dD²h_{ΠK}(x) = c_F∫_{S^{n−1}}v⊗v·A_K(v)dS_K(v).
For a unit vector v the distribution D²|⟨x,v⟩| equals 2v⊗v·ℋ^{n−1}⌞v^⊥ (in the variable s = ⟨x,v⟩ the second derivative of |s| is 2δ₀). By Cauchy's formula and Fubini, for φ ∈ C_c^∞(ℝⁿ),
∫φ dD²h_{ΠK} = ∫_{S^{n−1}}v⊗v(∫_{v^⊥}φ dℋ^{n−1})dS_K(v).
Both sides are continuous in φ with respect to uniform convergence with supports in a fixed compact set, so the formula holds for φ(x) = F(‖x‖_K), which is continuous with compact support. As |rK∩v^⊥| = r^{n−1}A_K(v),
∫_{v^⊥}F(‖x‖_K)dℋ^{n−1} = A_K(v)∫₀^∞F(r)(n−1)r^{n−2}dr = c_F·A_K(v).

*Step 2.* ∫F(‖x‖_K)dD²‖·‖_K = c_F∫_{S^{n−1}}(v⊗v/h_K(v))dS_K(v).
Let g = ‖·‖_K, a Lipschitz function. For φ ∈ C_c^∞, ∫φ d∂_i∂_jg = −∫∂_iφ ∂_jg dx. This extends to Lipschitz functions φ with compact support by mollification (φ_ε → φ uniformly with supports in a fixed compact set, ∇φ_ε → ∇φ almost everywhere and boundedly). With φ = F(g), ∇φ = F'(g)∇g almost everywhere, so
∫F(g)dD²g = −∫F'(g)∇g⊗∇g dx.
∇g is homogeneous of degree 0. If q ∈ ∂K has the unique normal ν(q), then g is differentiable at q and ∇g(q) = ν(q)/h_K(ν(q)). [g = h_{K°}, and ∇h_{K°}(q) is the unique point z of K° with ⟨z,q⟩ = 1; the point ν/h_K(ν) belongs to K° and satisfies ⟨ν,q⟩/h_K(ν) = 1.] With the polar formula ∫G(x)dx = ∫₀^∞r^{n−1}∫_{∂K}G(rq)⟨q,ν(q)⟩dℋ^{n−1}(q)dr and ⟨q,ν(q)⟩ = h_K(ν(q)) we get
−∫F'(g)∇g⊗∇g dx = c_F∫_{∂K}(ν⊗ν/h_K(ν)²)h_K(ν)dℋ^{n−1} = c_F∫(v⊗v/h_K(v))dS_K(v).

*Step 3.* By (1), A_K(v) = C/h_K(v). Subtracting C times Step 2 from Step 1 gives (A2).

*The second statement.* Let r > 0 and let F_j be admissible with 0 ≤ F_j ≤ 1, F_j = 1 on [0,r], F_j = 0 on [r+1/j,∞). Then F_j(‖x‖_K) → 1_{rK}(x) for every x, and all these functions are bounded by 1_{(r+1)K}, which is integrable for the total variations |∂_i∂_jψ|. By dominated convergence D²ψ(rK) = 0. ∎

(Steps 1 and 2 hold for every K = −K; (1) is used only in Step 3.)

### 1.4. Proof of (A3)

(i) ⇒ (ii): Section 1.1. (ii) ⇒ (iii): the measure is 0.

(iii) ⇒ (ii): Let M = (m_{ij}) be positive definite and let μ = Σm_{ij}∂_i∂_jψ be nonnegative. (If it is nonpositive, replace ψ by −ψ in the following argument; it uses only (A2) and that ψ is continuous, even and homogeneous of degree 1.) By (A2) μ(rK) = 0 for all r > 0. So μ = 0. Let S = M^{1/2} and ψ̃ = ψ∘S. Then Δψ̃ = Σ_{i,j}(SS*)_{ij}(∂_i∂_jψ)∘S = 0 in the sense of distributions. So ψ̃ is a harmonic function on ℝⁿ with |ψ̃(x)| ≤ c|x|, and by Liouville's theorem it is affine. It is even, hence constant, and ψ̃(0) = 0. So ψ = 0.

(ii) ⇒ (i): Let ψ = 0, let x ∈ ∂K and let u be an outer unit normal at x. By (A1) |P_{x,u}K| = |K∩u^⊥|. Both sets are convex bodies in u^⊥ and the second one is contained in the first one, so P_{x,u}K = K∩u^⊥. Let y ∈ u^⊥, t ∈ ℝ and s = ‖y+tx‖_K. If s > 0, then (y+tx)/s ∈ K and P_{x,u}((y+tx)/s) = y/s ∈ K, that is ‖y‖_K ≤ s; if s = 0, then y = −tx, and y ∈ u^⊥, ⟨x,u⟩ ≠ 0 give t = 0, y = 0. So
‖y + tx‖_K ≥ ‖y‖_K for all y ∈ u^⊥ and t ∈ ℝ. (1.1)
In the notation of James this is H ⊥ x with the hyperplane H = u^⊥. By homogeneity such a hyperplane exists for every x ∈ ℝⁿ∖{0} (and any hyperplane will do for x = 0). James's Theorem 5 [R. C. James, *Inner products in normed linear spaces*, Bull. Amer. Math. Soc. 53 (1947), 559–566] says: "An inner product can be defined in a normed linear space T of three or more dimensions if and only if for any x ∈ T there is a hyperplane H through the origin with H ⊥ x", where y ⊥ x means ‖y+tx‖ ≥ ‖y‖ for all t. We apply it to T = (ℝⁿ,‖·‖_K), n ≥ 3. So ‖·‖_K comes from an inner product, and K is an ellipsoid.

*The special cases.* If ψ is convex, then for every ξ ∈ ℝⁿ the measure Σξ_iξ_j∂_i∂_jψ is nonnegative; adding this up over an orthonormal basis gives Δψ ≥ 0, which is (iii) with M = I. If ψ is concave, Δψ ≤ 0. Finally ψ is convex if and only if C·K° is a Minkowski summand of ΠK: a convex function that is positively homogeneous of degree 1 is the support function of a compact convex set N, and h_{ΠK} = C·h_{K°} + h_N means ΠK = C·K° + N; conversely ψ = h_N is convex. ∎

---

## 2. Theorem B, parts (B1)–(B3)

Let K ⊂ ℝ³ satisfy (1).

**(B1).** For u ∈ S², h_{(IK)°}(u) = 1/ρ_{IK}(u) = 1/A_K(u) = h_K(u)/C. (IK is convex by Busemann's theorem, so (IK)° is a convex body whose support function is the gauge of IK. In the present case convexity is clear without it: ρ_{IK} = C/h_K = C·ρ_{K°}, so IK = C·K°.) Hence T = (IK)° = C^{−1}K and h_{ΠT} = C^{−2}h_{ΠK}. (F) gives ∫_Kh_{ΠK} ≤ C². Since ∫_K‖y‖_Kdy = ∫₀¹r·3r²dr·|K| = ¾|K|, we get

C² ≥ ∫_Kh_{ΠK} = ∫_Kψ + ¾C|K|,

which is the inequality in (B1); ψ ≥ 0 by (A1). So C ≥ ¾|K|. If C = ¾|K|, then ∫_Kψ = 0; ψ is continuous and nonnegative, so ψ = 0 on K, and by homogeneity everywhere. By (A3) K is an ellipsoid. Conversely for ellipsoids C = ¾|K|: for the unit ball C = π = ¾·(4π/3), and both sides are multiplied by |det T| under a linear map T (Section 1.1).

**(B2).** By the above IK = C·K°, so |IK| = C³|K°|. Busemann's intersection inequality in ℝ³ [H. Busemann, *Volume in terms of concurrent cross-sections*, Pacific J. Math. 3 (1953), 1–12] is |IK| ≤ (3π²/4)|K|², with equality only for ellipsoids centred at 0. (The constant: |IB| = (4π/3)π³ and |B|² = 16π²/9, quotient 3π²/4.) With |K||K°| ≥ 32/3 [H. Iriyeh, M. Shibata, Duke Math. J. 169 (2020), 1077–1134] we get

C³ ≤ (3π²/4)·|K|²/|K°| = (3π²/4)·|K|³/(|K||K°|) ≤ (3π²/4)(3/32)|K|³ = (9π²/128)|K|³.

If the first inequality is an equality, K is an ellipsoid and |K||K°| = (4π/3)² > 32/3, so the second one is strict. Hence C³ < (9π²/128)|K|³. Numerically 9π²/128 = 0.69396… and its cube root is 0.88535….

**(B3).** If every solution K ⊂ ℝ³ has C ≤ ¾|K|, then C = ¾|K| by (B1), and K is an ellipsoid. If the answer to Problem 5 in ℝ³ is positive, every solution is an ellipsoid and has C = ¾|K|. ∎

---

## 3. Proof of (F)

This is the proof of Proposition 3 in F. D. Fei, *The sixth Busemann–Petty problem in dimension three* (Zenodo, December 2026, DOI 10.5281/zenodo.25217521, unrefereed). The idea (the two circle fibrations of the space of incident points and planes, averaging of a one-form, and Wirtinger's inequality for antiperiodic functions) is entirely his. I write all steps with vectors in ℝ³ and add the details that the deposit leaves to the reader.

### 3.1. Reduction to smooth bodies

Let K = −K ⊂ ℝ³ with gauge p. For j ∈ ℕ let χ_j ≥ 0 be a smooth function on SO(3) with integral 1 (Haar measure) and support in the ball of radius 1/j about the identity, and p_j(x) = ∫p(gx)χ_j(g)dg. Then p_j is even, convex, positively homogeneous of degree 1 and positive for x ≠ 0; and p_j is C^∞ on ℝ³∖{0}, because for a fixed unit vector e and h ∈ SO(3), p_j(he) = ∫p(g'e)χ_j(g'h^{−1})dg' depends smoothly on h, and h ↦ he is a submersion onto S². Moreover p_j → p uniformly on S². So the bodies K_j = {p_j ≤ 1} satisfy (1−ε_j)K ⊂ K_j ⊂ (1+ε_j)K with ε_j → 0. Then A_{K_j} → A_K uniformly on S², so the support functions 1/A_{K_j} (on S²) of T_j = (IK_j)° converge uniformly to that of T, hence T_j → T in the Hausdorff metric and h_{ΠT_j} → h_{ΠT} uniformly on S². As ∫_Kh_{ΠT}(y)dy = ¼∫_{S²}ρ_K(u)⁴h_{ΠT}(u)du, the integrals converge. **So it suffices to prove (F) if p is C^∞ on ℝ³∖{0}.** From now on we assume this.

### 3.2. The manifold and the frame

For z ≠ 0 let H(z) = |z|/A_K(z/|z|), H(0) = 0. This is the gauge of L = IK and the support function of T = L°; it is convex by Busemann's theorem, and C^∞ on ℝ³∖{0}, since A_K(u) = ½∫p(e)^{−2}de over the unit circle in u^⊥. Let

M = {(z,y) ∈ ℝ³×ℝ³ : H(z) = 1, p(y) = 1, ⟨z,y⟩ = 0}.

The map (z,y) ↦ (z/|z|,y/|y|) is a bijection of M onto the manifold of orthonormal pairs, and with smooth inverse; so M is a compact connected 3-manifold without boundary. At (z,y) ∈ M put

x = ∇H(z), v = ∇p(y), a = ⟨v,x⟩, t = z×v, s = x×y.

By Euler's identity ⟨z,x⟩ = 1 and ⟨v,y⟩ = 1. We use (A×B)·(C×D) = (A·C)(B·D) − (A·D)(B·C). So ⟨s,t⟩ = ⟨x,z⟩⟨y,v⟩ − ⟨x,v⟩⟨y,z⟩ = 1, that is det(x,y,t) = 1. Also ⟨s,x⟩ = ⟨s,y⟩ = ⟨t,z⟩ = ⟨t,v⟩ = 0. Hence the dual basis of (x,y,t) is (z, v−az, s).

A pair (ż,ẏ) is tangent to M iff ⟨x,ż⟩ = 0, ⟨v,ẏ⟩ = 0, ⟨ż,y⟩ + ⟨z,ẏ⟩ = 0. The vector fields

U = (0,t), V = (s,0), Z = (v−az, ay−x)

satisfy these equations: ⟨v,t⟩ = ⟨z,t⟩ = 0; ⟨x,s⟩ = ⟨s,y⟩ = 0; ⟨x,v−az⟩ = a−a = 0, ⟨v,ay−x⟩ = a−a = 0, ⟨v−az,y⟩ + ⟨z,ay−x⟩ = 1 − 1 = 0. Consider the one-forms on M

ω = ⟨s,dy⟩, η = ⟨t,dz⟩, α = ⟨y,dz⟩ = −⟨z,dy⟩.

Then ω(U) = 1, ω(V) = 0, ω(Z) = ⟨s,ay−x⟩ = 0; η(U) = 0, η(V) = ⟨t,s⟩ = 1, η(Z) = ⟨t,v−az⟩ = 0; α(U) = 0, α(V) = ⟨y,s⟩ = 0, α(Z) = ⟨y,v−az⟩ = 1. So (ω,η,α) is the coframe dual to the frame (U,V,Z). We orient M by Ω = ω∧η∧α and write Ω also for the positive measure that it defines.

**The orbits of U.** Along an orbit z is constant and ẏ = t = z×∇p(y); y runs on the closed convex curve {y ∈ z^⊥ : p(y) = 1}. The vector y×ẏ is a multiple of z, and ⟨x,y×ẏ⟩ = det(x,y,t) = 1 = ⟨x,z⟩, so
y×ẏ = z. (3.1)
So the radius vector sweeps the area |z|/2 per unit of time, always in the same direction, and the period of the orbit is |K∩z^⊥|/(|z|/2) = 2A_K(z/|z|)/|z| = 2/H(z) = 2. *All orbits of U are closed and have the period 2.* Since ∇p is odd, −y(τ) is a solution of the same equation on the same curve; so −y(τ) = y(τ+τ₀) with 0 < τ₀ < 2 and 2τ₀ ∈ 2ℤ, that is
y(τ+1) = −y(τ). (3.2)

**The orbits of V.** Here y is constant and ż = s = x×y; z runs on {z ∈ y^⊥ : H(z) = 1}. The vector z×ż is a multiple of y, and ⟨v,z×ż⟩ = det(v,z,s) = ⟨v×z,s⟩ = −⟨t,s⟩ = −1 = −⟨v,y⟩, so
z×ż = −y. (3.3)

**Disintegration.** For a body D with 0 in its interior and smooth boundary let ν_D be the measure on ∂D with ν_D(E) = 3|{rq : q ∈ E, 0 ≤ r ≤ 1}|; for a positively oriented parametrization it is |det(q,·,·)|. The differential of (z,y) ↦ y maps U, V, Z to t, 0, ay−x, and |det(y,t,ay−x)| = |det(x,y,t)| = 1. The differential of (z,y) ↦ z maps them to 0, s, v−az, and |det(z,s,v−az)| = |det(z,s,v)| = |⟨v,z×s⟩| = 1 by (3.3). So for continuous G on M

∫_MG Ω = ∫_{∂K}(∮G dσ)dν_K(y) = ∫_{∂L}(∮G dτ)dν_L(z), (3.4)

where σ and τ denote the time along the orbits of V and U.

### 3.3. The integral of ω∧dω

We have dω(A,B) = ⟨As,By⟩ − ⟨Bs,Ay⟩ for tangent vectors A,B, where As denotes the derivative of s in the direction A. As Vy = 0 and Zy = ay−x, dω(V,Z) = ⟨Vs,ay−x⟩. Here Vs = (Vx)×y, so ⟨Vs,ay−x⟩ = −det(Vx,y,x) = det(x,y,Vx) = ⟨s,Vx⟩, and Vx = D²H(z)s. So

dω(V,Z) = ℓ := D²H(z)[s,s], ω∧dω = ℓΩ, (3.5)

the second equation because ω(U) = 1, ω(V) = ω(Z) = 0.

Fix y ∈ ∂K. For z ∈ y^⊥ the point X := x|y^⊥ (orthogonal projection of x = ∇H(z)) is the gradient at z of the restriction of H = h_T to y^⊥; so it is the boundary point of the planar convex body T|y^⊥ with outer normal z. Choose an orthonormal basis e₁,e₂ of y^⊥ with det(y,e₁,e₂) = |y|, and write z = |z|(cos θ·e₁ + sin θ·e₂). By (3.3) det(y,z,ż) = ⟨y,z×ż⟩ = −|y|², so θ is strictly decreasing along the orbit, and it decreases by 2π in one period. Let k(θ) = H(cos θe₁+sin θe₂), e_θ = cos θe₁+sin θe₂, e'_θ its derivative. Then X = k e_θ + k' e'_θ and dX/dθ = (k+k'')e'_θ. Hence

ℓ = det(x,y,Vx) = −det(y,x,Vx) = −det(y,X,VX) = −|y|·k(k+k'')·dθ/dσ,

∮ℓdσ = |y|∫₀^{2π}k(k+k'')dθ = 2|y|·|T|y^⊥| = 2h_{ΠT}(y). (3.6)

(The area of a planar convex body with C² support function k is ½∫k(k+k'')dθ, also if k+k'' has zeros.) By (3.4)–(3.6) ∫_Mω∧dω = 2∫_{∂K}h_{ΠT}dν_K. For a function h that is homogeneous of degree 1, ∫_Kh(y)dy = ∫₀¹r³dr∫_{∂K}h dν_K = ¼∫_{∂K}h dν_K. So

∫_Mω∧dω = 8∫_Kh_{ΠT}(y)dy. (3.7)

### 3.4. Averaging

Let φ_τ be the flow of U and β = ½∫₀²φ_τ^*ω dτ. By the periodicity β is invariant under the flow, L_Uβ = 0, and β(U) = 1, since φ_τ preserves U and ω(U) = 1. Hence ι_Udβ = L_Uβ − d(β(U)) = 0, and dβ is invariant; so dβ is the pullback of a two-form on ∂L under π₁(z,y) = z (π₁ is a circle bundle whose fibres are the U-orbits).

**Lemma 1.** ∫_Mβ∧dβ = 8.
*Proof.* Let M₀, U₀, ω₀, β₀ be the objects for the unit ball B. There H₀(z) = |z|/π, x = z/(π|z|), v = y (|y| = 1), so a = ⟨v,x⟩ = 0. By (3.10) below (with a = 0) ω₀ is invariant, so β₀ = ω₀. By (3.7) with T = π^{−1}B, h_{ΠT}(y) = |y|·π·π^{−2} = |y|/π, we get ∫β₀∧dβ₀ = 8∫_B|y|/π dy = 8·π/π = 8. Let Φ: M → M₀, Φ(z,y) = (πz/|z|,y/|y|). It maps the fibre over z diffeomorphically onto the fibre over πz/|z|; it preserves the orientation of the fibres given by U and U₀, because both are described by (3.1). It covers the radial diffeomorphism ∂L → ∂(πB), which preserves the orientation as boundary; and in both cases the frame (V,Z), projected to the base, has det(z,s,v−az) = det(z,s,v) = −1. So Φ preserves the orientations given by Ω and Ω₀. Put β₁ = Φ^*β₀. Then dβ₁ = π₁^*κ₁ for a two-form κ₁ on ∂L, and the integral of β₁ over every fibre is 2, as is that of β. For any two one-forms on M

β∧dβ − β₁∧dβ₁ = (β−β₁)∧(dβ+dβ₁) + d((β−β₁)∧β₁). (3.8)

[Check: d((β−β₁)∧β₁) = d(β∧β₁) = dβ∧β₁ − β∧dβ₁ and dβ∧β₁ = β₁∧dβ, while (β−β₁)∧(dβ+dβ₁) = β∧dβ + β∧dβ₁ − β₁∧dβ − β₁∧dβ₁. Add.] By Stokes the last term has integral 0. The first one is (β−β₁)∧π₁^*κ, and its integral is 0 by integration along the fibres, because ∮(β−β₁) = 0. So ∫_Mβ∧dβ = ∫_Mβ₁∧dβ₁ = ∫_{M₀}β₀∧dβ₀ = 8. ∎

### 3.5. Derivatives along U

Let k := D²p(y)[t,t] ≥ 0 (from here on k denotes this function on M). We have Uz = 0, Ux = 0, Uy = t, Uv = D²p(y)t. By homogeneity D²p(y)y = 0, so ⟨Uv,y⟩ = 0, and ⟨Uv,t⟩ = k. In the basis (z,v−az,s), dual to (x,y,t), Uv = ⟨Uv,x⟩z + ⟨Uv,y⟩(v−az) + ⟨Uv,t⟩s = ⟨Uv,x⟩z + ks. Therefore Ut = z×Uv = k z×(x×y) = k(x⟨z,y⟩ − y⟨z,x⟩) = −ky, and

U²y = −ky. (3.9)

Moreover Us = x×t = x×(z×v) = z⟨x,v⟩ − v⟨x,z⟩ = az − v. Now

L_Uα = ⟨Uy,dz⟩ = η; L_Uη = ⟨Ut,dz⟩ = −kα; L_Uω = ⟨Us,dy⟩ + ⟨s,dt⟩ = −2aα. (3.10)

*Proof of the last one.* On M, ⟨v,dy⟩ = dp(y) = 0 and ⟨z,dy⟩ = −α, so ⟨Us,dy⟩ = −aα. As dt = dz×v + z×dv, ⟨s,dt⟩ = ⟨v×s,dz⟩ + ⟨s×z,dv⟩. Here v×s = v×(x×y) = x⟨v,y⟩ − y⟨v,x⟩ = x − ay, and ⟨x,dz⟩ = dH(z) = 0, so the first term is −aα. And s×z = −z×(x×y) = −(x⟨z,y⟩ − y⟨z,x⟩) = y, while ⟨y,dv⟩ = d⟨y,v⟩ − ⟨v,dy⟩ = 0. So the second term vanishes. ∎

Since (β−ω)(U) = 0, there are smooth functions f, g on M with β = ω + fη + gα. By (3.10), L_Uβ = −2aα + (Uf)η − kfα + (Ug)α + gη = 0. Hence

g = −Uf, −U²f − kf = 2a. (3.11)

The map φ₁ is (z,y) ↦ (z,−y) by (3.2). It changes the signs of y, v, t, s, a and leaves z, x fixed. So φ₁^*ω = ω, φ₁^*η = −η, φ₁^*α = −α, and φ₁^*β = β gives f(z,−y) = −f(z,y).

### 3.6. The comparison

As in (3.8), β∧dβ − ω∧dω = (β−ω)∧(dβ+dω) + d((β−ω)∧ω). The last term has integral 0. (β−ω)∧dβ = 0, because both factors are annihilated by U and M has dimension 3. So

∫_Mβ∧dβ − ∫_Mω∧dω = ∫_M(β−ω)∧dω.

By (3.10) and ω(U) = 1, ι_Udω = L_Uω = −2aα, so dω(U,V) = 0 and dω(U,Z) = −2a. With β−ω = fη+gα we get ((β−ω)∧dω)(U,V,Z) = −f·dω(U,Z) + g·dω(U,V) = 2af. By (3.11) and (3.4), integrating by parts on the closed U-orbits,

∫_Mβ∧dβ − ∫_Mω∧dω = ∫_M2af Ω = ∫_M(−U²f−kf)f Ω = ∫_{∂L}(∮[(Uf)² − kf²]dτ)dν_L(z). (3.12)

**Lemma 2.** For every z ∈ ∂L, ∮[(Uf)² − kf²]dτ ≥ 0.
*Proof.* On z^⊥ consider the area form [A,B] := ⟨x,A×B⟩, i.e. A×B = [A,B]z. Choose linear coordinates on z^⊥ in which it is the standard area form of ℝ², and write y = R·(cos θ, sin θ) in these coordinates. By (3.1) [y,ẏ] = 1, that is R²θ̇ = 1, dτ = R²dθ. The radial component of (3.9) is R̈ − Rθ̇² = −kR, so R̈ + kR = R^{−3}. Write f = RΨ with a function Ψ of θ and ' = d/dθ. As Ψ̇ = Ψ'R^{−2} and Ψ̈ = Ψ''R^{−4} − 2ṘΨ'R^{−3},

f̈ + kf = (R̈+kR)Ψ + 2ṘΨ̇ + RΨ̈ = R^{−3}Ψ + 2ṘR^{−2}Ψ' + R^{−3}Ψ'' − 2ṘR^{−2}Ψ' = R^{−3}(Ψ''+Ψ).

Hence ∮[(Uf)²−kf²]dτ = −∮f(f̈+kf)dτ = −∫₀^{2π}RΨ·R^{−3}(Ψ''+Ψ)R²dθ = ∫₀^{2π}(Ψ'²−Ψ²)dθ. The curve is symmetric, so R(θ+π) = R(θ), and f(z,−y) = −f(z,y) gives Ψ(θ+π) = −Ψ(θ). So the Fourier series of Ψ contains only odd frequencies, and ∫Ψ'² ≥ ∫Ψ². ∎

By (3.7), Lemma 1, (3.12) and Lemma 2, 8 − 8∫_Kh_{ΠT} ≥ 0. This proves (F). ∎

**Remark (exact form for smooth solutions).** If K ⊂ ℝ³ satisfies (1) and has a gauge that is smooth outside 0, then (3.7), (3.12), Lemma 1 and the computation in (B1) give
C(C − ¾|K|) = ∫_Kψ(y)dy + (C²/8)∫_M[(Uf)² − kf²]Ω,
a sum of two nonnegative terms.

---

## 4. Theorem C

### 4.1. The family

Let 0 < q < p < 1, m = 1 − q/p ∈ (0,1), a = 2 − q, and

P = P_{p,q} = {x ∈ ℝ³ : |x_i| + |x_j| ≤ 2 and |x_i| + m|x_j| ≤ a for all i ≠ j}. (4.1)

This is a convex polytope that is invariant under all permutations and sign changes of the coordinates. We use the relations

2 − a = q = (1−m)p, 1 + m ≤ a, 2m ≤ a. (4.2)

(1+m = 2−q/p ≤ 2−q, and 2m = 2−2q/p ≤ 2−q, because p < 1.)

**Lemma 3.** P is the convex hull of the points (±1,±1,±1), the permutations of (±a,0,0) and the permutations of (±(2−p),±p,±p).
*Proof.* By symmetry P is the union of the images, under the group of permutations and sign changes, of Q = P∩{x₁ ≥ x₂ ≥ x₃ ≥ 0}. On {x₁ ≥ x₂ ≥ x₃ ≥ 0} all inequalities in (4.1) follow from x₁+x₂ ≤ 2 and x₁+mx₂ ≤ a: the other sums x_i+x_j are at most x₁+x₂, and x_i+mx_j ≤ x₁+mx₂ for i ≠ j (if i = 1 because x_j ≤ x₂; if i ≥ 2, then x_i + mx_j ≤ x₂ + mx₁ ≤ x₁ + mx₂, as (1−m)(x₁−x₂) ≥ 0). So Q = {(x₁,x₂,x₃) : (x₁,x₂) ∈ Q', 0 ≤ x₃ ≤ x₂}, where Q' = {x₁ ≥ x₂ ≥ 0, x₁+x₂ ≤ 2, x₁+mx₂ ≤ a}. The lines x₁+x₂ = 2 and x₁+mx₂ = a meet where (1−m)x₂ = 2−a = q, i.e. in (2−p,p). As a < 2 and 1+m ≤ a, Q' is the quadrilateral with the vertices (0,0), (a,0), (2−p,p), (1,1). So Q is the convex hull of (0,0,0), (a,0,0), (2−p,p,0), (2−p,p,p), (1,1,0), (1,1,1). The points (2−p,p,0), (1,1,0), (0,0,0) are midpoints of (2−p,p,±p), (1,1,±1), (±a,0,0). ∎

For p = 27/40, q = 1/4 we have a = 7/4, 2−p = 53/40, and 40·P is the body K₀ of Theorem C.

**Lemma 4.** |P| = 16 − 8p²q.
*Proof.* D = {|x_i|+|x_j| ≤ 2 for i ≠ j} is the union of the cube [−1,1]³ and of six pyramids over its faces with height 1 (over the face x₁ = 1: |x₂|,|x₃| ≤ 2−x₁, 1 ≤ x₁ ≤ 2); if two coordinates had absolute value > 1, their sum would exceed 2. So |D| = 8 + 6·(4/3) = 16. The set D∖P is the union of the six sets E_{±i} = {x ∈ D : ±x_i > 0, |x_i| + mμ_i > a}, μ_i the maximum of the absolute values of the other two coordinates. On E_{±i}: a − mμ_i < |x_i| ≤ 2 − μ_i, so (1−m)μ_i < 2 − a = (1−m)p, μ_i < p, and |x_i| > a − mp = 2 − p > 1. Hence the six sets are pairwise disjoint. Conversely, if μ_i < p and a − mμ_i < |x_i| ≤ 2−μ_i, then x ∈ D (the sum of the other two absolute values is < 2p < 2). So with μ = max(|x₂|,|x₃|)
|E_{+1}| = ∫_{[−p,p]²}(2−μ−a+mμ)dx₂dx₃ = ∫_{[−p,p]²}(q − (q/p)μ)dx₂dx₃ = 4p²q − (q/p)∫₀^pμ·8μdμ = 4p²q − (8/3)p²q = (4/3)p²q.
So |P| = 16 − 6·(4/3)p²q. ∎

### 4.2. Reduction to facet normals

**Lemma 5.** Let K = −K ⊂ ℝ³ be a polytope. Then min_{u∈S²}h_K(u)A_K(u) is attained at the unit normal of a facet.
*Proof.* Let N(w) = |w|/A_K(w/|w|) for w ≠ 0 and N(0) = 0; by Busemann's theorem N is a norm. For u ∈ S² and c > 0, h_K(cu)/N(cu) = h_K(u)A_K(u). So we have to maximize N/h_K on ℝ³∖{0}. ℝ³ is the union of the normal cones N_e = {w : h_K(w) = ⟨e,w⟩} of the vertices e of K. The set S_e = {w ∈ N_e : ⟨e,w⟩ = 1} is a compact convex polygon (N_e is a closed convex polyhedral cone and ⟨e,w⟩ = h_K(w) > 0 on N_e∖{0}), its vertices lie on the extreme rays of N_e, and these are spanned by the outer normals of the facets that contain e. On S_e the function N/h_K = N is convex, so its maximum over S_e is attained at a vertex. ∎

By (4.1) every facet of P has a normal of one of the forms (up to permutations and signs, under which P, h_P and A_P are invariant)

w₁ = (1,1,0), w₂ = (1,m,0).

### 4.3. The two values

h_P(w₁) = 2 (attained at (1,1,1)) and h_P(w₂) = a (attained at (a,0,0)), by (4.1).

*The section with w^⊥, w = (1,c,0), c ∈ {1,m}.* Its points are (−cs,s,z). The projection to the coordinates (s,z) multiplies areas by 1/√(1+c²). By symmetry it is enough to look at s,z ≥ 0 and to multiply the area by 4. The inequalities (4.1) for (cs,s,z) are:
 (1+c)s ≤ 2; cs+z ≤ 2; s+z ≤ 2; cs+ms ≤ a; s+mcs ≤ a; cs+mz ≤ a; z+mcs ≤ a; s+mz ≤ a; z+ms ≤ a.
*Case c = 1.* The list reduces to s ≤ 1, s+z ≤ 2, (1+m)s ≤ a (implied by s ≤ 1 and (4.2)), s+mz ≤ a, z+ms ≤ a.
*Case c = m.* The list is: (1+m)s ≤ 2; (1+m²)s ≤ a; s+z ≤ 2 (it implies ms+z ≤ 2); s+mz ≤ a (it implies ms+mz ≤ a); z+ms ≤ a (it implies z+m²s ≤ a); and 2ms ≤ a, which is implied by (1+m²)s ≤ a.
So in both cases the conditions are 0 ≤ s ≤ Y and z ≤ min(2−s, a−ms, (a−s)/m) with

Y = 1 for c = 1, Y = min(2/(1+m), a/(1+m²)) for c = m.

By (4.2): a−ms ≤ 2−s ⟺ (1−m)s ≤ 2−a = (1−m)p ⟺ s ≤ p. And 2−s ≤ (a−s)/m ⟺ (1−m)s ≤ a−2m = (1−m)(2−p) ⟺ s ≤ 2−p. [a − 2m = 2 − q − 2 + 2q/p = (q/p)(2−p).] For s ≤ p we have a−ms ≤ 2−s ≤ (a−s)/m, as p < 2−p. **Assume p ≤ Y ≤ 2−p** (this holds for c = 1). Then the upper bound for z is a−ms on [0,p] and 2−s on [p,Y], and the quarter has the area

∫₀^p(a−ms)ds + ∫_p^Y(2−s)ds = ap − ½mp² + 2(Y−p) − ½(Y²−p²) = 2Y − ½Y² − ½pq,

because ap = 2p − pq and mp² = p² − pq. Hence |P∩w^⊥| = √(1+c²)·4·(2Y−½Y²−½pq) = 2√(1+c²)(4Y−Y²−pq), and with h_P(w/|w|) = h_P(w)/√(1+c²)

h_P(u)A_P(u) = 2h_P(w)(4Y − Y² − pq), u = w/|w|. (4.3)

*Values.* For w₁: 2·2·(3−pq), and division by 16−8p²q gives

h_PA_P/|P| = (3−pq)/(4−2p²q), which is > ¾ if and only if p > 2/3 (4.4)

(4(3−pq) > 3(4−2p²q) ⟺ 6p²q > 4pq). For w₂:

h_PA_P/|P| = (2−q)(4Y−Y²−pq)/(8−4p²q). (4.5)

### 4.4. The numbers

p = 27/40, q = 1/4: q/p = 10/27, m = 17/27, a = 7/4, 2/(1+m) = 54/44 = 27/22, a/(1+m²) = (7/4)(729/1018) = 5103/4072 > 27/22 (5103·22 = 112266 > 109944 = 27·4072). So Y = 27/22, and p = 0.675 ≤ Y = 1.227… ≤ 1.325 = 2−p. Further pq = 27/160, p²q = 729/6400.

- |P| = 16 − 729/800 = 12071/800, so |K₀| = 40³·12071/800 = 80·12071 = 965680.
- (4.4): (3 − 27/160)/(4 − 729/3200) = (453/160)/(12071/3200) = 9060/12071 = 0.750559….
- (4.5): 4Y−Y²−pq = 54/11 − 729/484 − 27/160 = (95040 − 29160 − 3267)/19360 = 62613/19360, and 8 − 4p²q = 12071/1600; so the value is (7/4)(62613/19360)(1600/12071) = (7·62613·1600)/(4·19360·12071) = 701265600/934778240 = 2191455/2921182 = 0.750194….

Check of the last reduction: 2191455·320 = 701265600 and 2921182·320 = 934778240. Finally 4·2191455 = 8765820 > 8763546 = 3·2921182, so the value exceeds ¾, and it is smaller than 9060/12071 (cross products: 2191455·12071 = 26453053305 < 26465908920 = 9060·2921182). The quotient h_KA_K/|K| does not change under dilations. By Lemma 5 the minimum for K₀ is 2191455/2921182. For ellipsoids h_KA_K = C = ¾|K| (Section 2). ∎

---

## 5. What this means for the sheet N112, and what stays open

*Verbatim question* ([ANRY21], Problem 5): "If for an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, we have h_K(θ)vol_{n−1}(K∩θ^⊥) = C ∀θ ∈ S^{n−1}, where the constant C is independent of θ, must K be an ellipsoid?" **It is not answered here.**

- *Item (a) of "Two reductions" on the sheet* used Zhang's preprint (arXiv:2611.17926) for "ΠK = CK° ⇒ ellipsoid". Theorem A does not need it, because for a solution of (1) the constants match and James's theorem applies at once. New in Theorem A are the formula (A1), the matrix identity (A2) and the criterion (iii).
- *Item (b)* becomes unconditional once Section 3 has been checked, and it now comes with the stronger inequality C(C−¾|K|) ≥ ∫_Kψ and the upper bound (B2).
- *Theorem C* closes a natural way to finish the proof in ℝ³: the inequality C ≤ ¾|K| needed in (B3) does not follow from a general inequality for all symmetric bodies. A proof must use (1) for all u, not only max or min.

*Open:* the problem itself. In ℝ³: is C ≤ ¾|K| for solutions? In every dimension: is ψ = 0 for solutions? The largest value of min_uh_KA_K/|K| in ℝ³ is unknown.

*Match check for Theorem C.* H. Martini, Z. Mustafaev, S. M. Zarbaliev (Aequationes Math. 99 (2025), 1143–1152, Section 1) call the maximal value of min_u λ_{d−1}(K∩u^⊥)λ₁(K|l_u)/λ(K) "a challenging open problem" and add: "It is reasonable to conjecture that the ellipsoid is the answer to this question as well." With λ₁(K|l_u) = 2h_K(u) Theorem C refutes this for d = 3. It also contradicts Theorem 4 of H. Martini, Z. Mustafaev, *Estimates on inner and outer radii of unit balls in normed spaces*, Colloq. Math. 123 (2011), 211–217, for d = 3: "Let B be the unit ball of a Minkowski space with d ≥ 3. Then there exists a direction u ∈ S^{d−1} such that λ_{d−1}(B∩u^⊥)λ₁(B|l_u)/λ(B) ≤ 2ε_{d−1}/ε_d" (for d = 3 the right-hand side is 2π/(4π/3) = 3/2), and Corollary 5 there (r(B) ≤ 1 for the Busemann measure). The proof in that paper is applied to B° with the normalization λ(B°) = ε_d and uses the Blaschke–Santaló inequality; at the end it uses that the normalized Holmes–Thompson isoperimetrix of B° equals the one without normalization, which needs λ(B) = ε_d. The two normalizations are compatible only if λ(B)λ(B°) = ε_d², i.e. for ellipsoids. What the argument does give is Lutwak's inequality min_uh_KA_K ≤ ε_{d−1}ε_d/|K°| (E. Lutwak, J. Math. Anal. Appl. 176 (1993), 148–155), which is Theorem 3 of the paper of 2025.

## 6. Literature

*Read:* Fei's deposit (complete); Zhang, arXiv:2611.17926 (complete); Martini–Mustafaev 2011 (complete); Martini–Mustafaev–Zarbaliev 2025 (introduction and Theorem 3); James 1947 (Theorem 5 and its proof); the sheet N112 and the papers quoted there.
*Searched (21 December 2026):* arXiv API ("isoperimetrix" 3 hits, "Radon curves" 18, "characterization of ellipsoids" 25, "Busemann–Petty problems" 40), works that cite the source papers, all postings of 14–22 December 2026 in 19 categories, Zenodo and figshare for December 2026.

*Verdicts.*
- (A1) is elementary; the inclusion CK° ⊂ ΠK, i.e. ψ ≥ 0, was known (it is on the sheet). (ii) ⇒ (i): the last step, P_{x,u}K = K∩u^⊥ ⇒ ellipsoid by James's theorem, is the last step of Zhang's proof of the stronger statement "ΠK = λK° for some λ ⇒ ellipsoid"; the scalar identity ∫A_KdS_K = λ∫h_K^{−1}dS_K in his first step is the trace of the identity that is behind (A2). (A2) in matrix form and the criterion (iii): NEW AS FAR AS WE CAN TELL, but short.
- (B4) is Fei's theorem. (B1) and (B3) are short consequences that he does not state (he treats Problem 6): NEW AS FAR AS WE CAN TELL. (B2): a combination of two known inequalities.
- Theorem C: NEW AS FAR AS WE CAN TELL.

## 7. Sanity checks

1. (A1) for the cube [−1,1]³ (not a solution; the formula h_{ΠK}(x) = h_K(u)|P_{x,u}K| holds for all bodies): x = (1,1,1), u = e₁: P_{x,u}K is the hexagon {(y₂−y₁,y₃−y₁)} with area 12, and h_{ΠK}(1,1,1) = 4(1+1+1) = 12.
2. (F), numerically (`code_A/check_F.py`, output `check_F.txt`; quadrature in floating point, not a proof): ∫_Kh_{Π(IK)°} = 1.00000 for an ellipsoid, 0.965 (cube), 0.959 (octahedron), 0.991 (K₀ of Theorem C), 0.990 (ℓ₄ ball), 0.965 (a random polytope with 18 facets), 0.967 (cylinder).
3. Theorem C: `code_A/exact_certificate.py` (rational arithmetic; output `exact_certificate.txt`) builds K₀ from the 38 points: 36 facets (12 hexagons and 24 triangles), 72 edges, every edge in exactly two facets, volume 965680, the values 9060/12071 (12 facets) and 2191455/2921182 (24 facets). The convex hull routine is used only to propose the facets; that each proposed plane supports K₀ and that the surface is closed is checked exactly.
4. For q → 0 (the rhombic dodecahedron D) both (4.4) and (4.5) tend to ¾ (Y = 1): D is a second body with min_u h_KA_K/|K| = ¾, as noted by Martini and Mustafaev (2011, Remark after Corollary 5: r(D) = 1).

## 8. Steps an auditor should attack hardest

1. (A2), Step 2: the formula for ∇g on ∂K, the polar formula, and that F(g) may be used as a test function.
2. (A3), (iii) ⇒ (ii): only one positive definite M is needed; ψ even and homogeneous of degree 1.
3. Section 3: the signs in (3.5), (3.6), (3.10), the orientation in Lemma 1, and the role of symmetry in Lemma 2.
4. Lemma 5 (the use of Busemann's theorem) and the case c = m in Section 4.3 (list of the active inequalities, condition p ≤ Y ≤ 2−p).
5. The statement about the error in the paper of 2011 (Section 5): Theorem C itself does not depend on it.

## 9. Proposed text for the sheet

```latex
\item[(ix)] \emph{Reductions.} Let $K$ satisfy (1) with the constant $C$ and put
$\psi=h_{\Pi K}-C\|\cdot\|_K$. (a) For $x\in\partial K$ with outer unit normal $u$, $\psi(x)=h_K(u)\,(|P_{x,u}K|-|K\cap u^\perp|)\ge0$,
where $P_{x,u}$ is the projection onto $u^\perp$ along $x$; moreover $\int F(\|x\|_K)\,dD^2\psi=0$ for all test functions $F$,
so $D^2\psi(rK)=0$ for all $r>0$. The following are equivalent: $K$ is an ellipsoid; $\psi=0$, i.e.\ $\Pi K=C\,K^\circ$;
$\sum m_{ij}\partial_i\partial_j\psi$ has a constant sign for some positive definite matrix $(m_{ij})$. (b) In $\R^3$,
$C(C-\frac34|K|)\ge\int_K\psi\ge0$, so $\frac34\le C/|K|<(9\pi^2/128)^{1/3}<0.886$, with equality on the left only for ellipsoids;
hence Problem~5 in $\R^3$ is equivalent to $C\le\frac34|K|$ for all solutions. The proof uses Fei's inequality
$\int_Kh_{\Pi(IK)^\circ}\le1$ \cite{Fei26}, whose proof has been checked. (c) The inequality
$\min_uh_K(u)|K\cap u^\perp|\le\frac34|K|$ is false for general symmetric bodies in $\R^3$: for the convex hull of
$(\pm40,\pm40,\pm40)$ and all permutations of $(\pm70,0,0)$ and $(\pm53,\pm27,\pm27)$ the minimum is
$\frac{2191455}{2921182}|K|$. This refutes, for $d=3$, a conjecture in \cite[\S1]{MMZ25} and Theorem~4 of \cite{MM11}.
```

Novelty and credit for the sheet: (a) is short and uses James's theorem; the last step is that of Zhang \cite{Zha26}; (b) rests on Fei's Proposition 3; (c) is new as far as we can tell.
Bibliography entries to add: [MM11] H. Martini, Z. Mustafaev, *Estimates on inner and outer radii of unit balls in normed spaces*, Colloq. Math. 123 (2011), 211–217, DOI 10.4064/cm123-2-5. [Jam47] R. C. James, *Inner products in normed linear spaces*, Bull. Amer. Math. Soc. 53 (1947), 559–566, DOI 10.1090/S0002-9904-1947-08831-5. [Bus53] H. Busemann, *Volume in terms of concurrent cross-sections*, Pacific J. Math. 3 (1953), 1–12. [IS20] H. Iriyeh, M. Shibata, *Symmetric Mahler's conjecture for the volume product in the 3-dimensional case*, Duke Math. J. 169 (2020), 1077–1134, DOI 10.1215/00127094-2019-0072. [Lut93a] E. Lutwak, *A minimax inequality for inscribed cones*, J. Math. Anal. Appl. 176 (1993), 148–155, DOI 10.1006/jmaa.1993.1205.

---

## Errata after the audit (22 December 2026, 00:30 PT; the text above is unchanged, md5 of the audited text 3443450b81a223a15113c9b6a61c394a)

No proof changes. Numbers S1–S3, m1–m4 refer to `audit_hostile_A.md`.

1. *(S1; Sections 0, 5, 6, 9.)* That ψ ≥ 0, with ψ = 0 only for ellipsoids, is **known**: for every origin-symmetric convex body IK ⊂ ΠK (Petty, thesis 1952; Martini), and for n ≥ 3 equality holds only for ellipsoids (H. Martini, *On inner quermasses of convex bodies*, Arch. Math. 52 (1989), 402–406; quoted in Z. Mustafaev, J. Inequal. Pure Appl. Math. 7 (2006), Art. 19, (4.3)). So (i) ⇔ (ii) is not a contribution of this file, and item (a) of the sheet did not need Zhang's preprint.
2. *(S2; Sections 0, 4, 5.)* Theorem C answers, for d = 3, a printed question: Z. Mustafaev, loc. cit., Problem 5.2 a), and H. Martini, Z. Mustafaev, J. Inequal. Appl. 2010, Art. 697954, Problem 5 ("Our guess is that such a body does not exist."). It also answers Problem 5.1 of the paper of 2006 with no. The false Theorem 4 of the paper of 2011 is used in Proposition 7 of Colloq. Math. 127 (2012), 133–142.
3. *(S3; Sections 5, 6.)* Related: E. Badalov, figshare, 2 December 2026, DOI 10.6084/m9.figshare.35184340 (unrefereed): bodies in ℝ³ whose unit sphere has a Busemann area below 4π. Theorem C implies such a statement (for K₀ the area is (466640/116723)π), but not conversely.
4. *(m1; Section 1.)* ψ ≥ 0, (A2) and the equivalences (A3) use (1) only for S_K-almost all directions. They hold, for example, for the cube [−1,1]³ with C = 4, where ψ ≠ 0. So these facts alone cannot give ψ = 0.
5. *(m2, m3.)* Theorem 4 of the paper of 2011 together with Fei's theorem would settle Problem 5 in ℝ³; Theorem C shows that this argument fails. That the rhombic dodecahedron is an equality case goes back to A. C. Thompson, Geom. Dedicata 46 (1993), 215–231.
6. *(m4.)* Section 9 is replaced by the text on the sheet N112, items (ix) and (x).
