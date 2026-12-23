Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target `busemann-petty-8-revolution` (problems N113, N112, N108)

Completed on Monday 21 December 2026, 16:10 PT. Read for this report: the common rules file for blind reconstructions, the brief `blind_statements_A.md`,
`targets/ROLES.md`, the three problem sheets, and the literature (kept in /tmp). Nothing else in the repository was opened; no git history, no
keyword search of the repository. All proofs below are my own.

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| **P1** (P8, revolution, n ≥ 3) | **VALID** | Theorem A with q = 1. No regularity, no closeness to the ball. |
| **P2** (P5, revolution, n ≥ 3) | **VALID** | Theorem B with q = 1. All n ≥ 3 including n = 3 and all odd n; no regularity. |
| **P3** (volume product inequality for P8 solutions, n ≥ 2) | **VALID** | Section 5: Minkowski + Hölder; equality case by the Petty / Marini–De Philippis theorem. |
| **P4(a)** (P8, O(p)×O(q)) | **VALID** | Theorem A, all p, q ≥ 1. |
| **P4(b)** (P5, O(p)×O(q), p, q ≥ 2) | **VALID**; the regularity hypothesis is superfluous | Theorem B, all p, q ≥ 1 with p+q ≥ 3, without smoothness or curvature assumptions. |
| **P5** (Π²K = cK, revolution) | **VALID** | Theorem C. The "consequently" part holds for every n ≥ 3, not only for n = 3. |
| **P6** (literature) | **Correct as far as I can tell for P1, P2 (odd n), P4, P5; not correct in substance for P3** | Section 6: P3 is the case M = (IK)° of a printed inequality for Petty's curvature image. |

**Corrections and strengthenings.**
1. P4(b): the hypothesis "∂K is C² with positive Gauss curvature" can be deleted.
2. P5, second sentence: for every n ≥ 3 the convex bodies of revolution in ℝⁿ with Π²K = cK are exactly the centred ellipsoids of
   revolution and the centred circular cylinders. The cylinder part is three lines (4.2).
3. P6 for P3: P3 follows at once from the known fact that the curvature image operator increases the volume product (Lutwak 1986 in
   substance; written out in Ivaki, Mathematika 66 (2020), §1). It should be credited as a corollary.
4. P1/P4(a) also hold for n = 2 for bodies symmetric about two orthogonal axes (consistent with Petty's planar theorem). The proof of
   P2/P4(b) uses n ≥ 3 at one identified place (Remark after Theorem B), as it must because of the Radon curves.

**Route in a few lines: extremal eccentricity.** At a boundary point of the meridian with outer normal angle φ (measured from the axis) and
coordinates (x,z), the number κ = (x/z)cot φ is the squared axis ratio of the concentric coaxial ellipsoid tangent to K there. The map
diag(I,c) multiplies κ by c⁻², so one can normalise sup κ = 1. Then h_K is monotone in φ, so ρ_K is monotone in the polar angle, so
section volumes and projection volumes are monotone. The equation expresses the nonnegative quantity "1−κ" at one normal angle through a
strictly positive average of a nonnegative quantity over a whole range of directions (P5, P2), or ties it to a monotone curvature function
(P8). Where κ = 1 the average is 0, and the body is a ball. The three problems differ only in the averaging formula and in the proof that
sup κ < ∞. No crossing counts, no total positivity, no parity of n.

---

## 1. Preliminaries

**Notation.** ω_m = volume of the unit ball of ℝ^m; F(K,u) = support set of K in direction u; V(K[n−1],L) = (1/n)∫h_L dS_K.

**1.1 Linear maps.** Extend h_K, A_K, f_K homogeneously with degrees 1, −1, −(n+1). Then h_{TK}(u) = h_K(Tᵗu);
A_{TK}(u) = |det T| A_K(Tᵗu), because A_K(u) = ∫_K δ(x·u)dx; and if S_K = f_Kσ then S_{TK} = f_{TK}σ with f_{TK}(u) = |det T|² f_K(Tᵗu), because
area vectors transform by |det T|T^{-t} and v ↦ Tᵗv/|Tᵗv| has Jacobian |det T||Tᵗv|^{-n} on the sphere. Also Π(TK) = |det T|T^{-t}ΠK. Hence
(P8), (P5), (P2) are GL(n)-invariant, with the new constants C|det T|^{1−n}, C|det T|, c|det T|^{n−2}.

**1.2 Bodies of type (p,q).** Let p,q ≥ 1, n = p+q ≥ 2, and let K ⊂ ℝ^p×ℝ^q be a convex body invariant under O(p)×O(q). Then K = −K.
An origin-symmetric body of revolution about ℝe_n, n ≥ 3, is of type (n−1,1): SO(n−1) is transitive on the spheres of ℝ^{n−1}, so
K = {|x| ≤ r(z)}, and (x,z)∈K ⇒ (−x,−z)∈K ⇒ (x,−z)∈K.
The meridian M = {(s,t)∈ℝ²: (sξ,tη)∈K} does not depend on the unit vectors ξ∈ℝ^p, η∈ℝ^q; it is a planar convex body symmetric about both axes.
Q = max s and P = max t on M; (Q,0),(0,P)∈∂M.

*Normals.* A unit vector is u = (sin φ ξ, cos φ η), φ∈[0,π/2]; φ is its normal angle. Since sin φ x·ξ+cos φ y·η ≤ sin φ|x|+cos φ|y|, we have
h(φ) := h_K(u) = h_M(sin φ,cos φ). For φ∈(0,π/2) the set F(M,φ) lies in the closed first quadrant; it is one point iff h is differentiable at φ, and
then the point is (x,z) = h(sin φ,cos φ)+h'(cos φ,−sin φ). In that case put λ = x/sin φ, μ = z/cos φ, κ = λ/μ = (x/z)cot φ. Then

(1.1)  h = λ sin²φ+μ cos²φ,  h' = x cos φ−z sin φ = sin φ cos φ (λ−μ).

x is nondecreasing and z is nonincreasing in φ. For the ellipse s²/e²+t²/d² = 1: λ = e²/h, μ = d²/h, κ ≡ e²/d².
If λ = μ on (0,π/2), then h' = 0 and K is a centred ball.

*Normalisation.* D_c = diag(I_p,cI_q) maps a boundary point (x,z) of M with normal direction (sin φ,cos φ) to (x,cz) with normal direction
(sin φ,cos φ/c). So the normal angle φ_c of the image satisfies tan φ_c = c tan φ, and

(1.2)  κ_{D_cK}(φ_c) = c⁻²κ_K(φ).

If 0 < sup_{(0,π/2)}κ_K < ∞, we can choose c with sup κ_{D_cK} = 1.

*Directions.* A unit vector is ω = (sin ψ ξ,cos ψ η), ψ∈[0,π/2]; put v = cos²ψ = |ω_q|², where ω_q is the ℝ^q-component, and g(v) := ρ_K(ω)^{n−1}.
Let X(ψ) = ρ(ψ)(sin ψ,cos ψ)∈∂M. The function ρ is Lipschitz and positive, so g is continuous on [0,1], locally Lipschitz on (0,1), and
|g'(v)| ≤ C_K(v(1−v))^{-1/2}. If ρ is differentiable at ψ∈(0,π/2) and φ∈[0,π/2] is an outer normal angle of M at X(ψ), then
X'(ψ)·(sin φ,cos φ) = 0, i.e. ρ' = −ρ tan(φ−ψ), i.e.

(1.3)  g'(v) = (n−1)ρ^{n−1} tan(φ−ψ)/(2 sin ψ cos ψ).

*Sections.* u^⊥ = ξ^⊥⊕η^⊥⊕ℝ(cos φ ξ,−sin φ η). Write a unit vector of u^⊥ as a+b+c(cos φ ξ,−sin φ η) with (a,b,c)∈S^{n−2} ⊂ ℝ^{p−1}×ℝ^{q−1}×ℝ. Its
ℝ^q-component has squared length |b|²+c²sin²φ. Hence

(1.4)  A(φ) := A_K(u) = (1/(n−1)) ∫_{S^{n−2}} g(|b|²+c²sin²φ) dσ(a,b,c).

(If p = 1 or q = 1, the variable a or b is absent.)

**Lemma 1.** Let K be of type (p,q). Suppose that F(M,φ) is one point for every φ∈[0,π/2) and that z > 0 and λ ≤ μ on (0,π/2). Then h is
nonincreasing in φ; every outer normal angle φ∈[0,π/2] of M at X(ψ), ψ∈(0,π/2), satisfies φ ≥ ψ; g' ≥ 0 a.e. and g is nondecreasing; and A is
nondecreasing in φ.

*Proof.* (1.1) gives h' ≤ 0. Let φ be a normal angle at X(ψ). φ = 0 is impossible because F(M,0) = {(0,P)}. If φ = π/2 there is nothing to show.
Otherwise X(ψ) = (x(φ),z(φ)), so tan ψ = x/z = κ tan φ ≤ tan φ. Now (1.3) gives g' ≥ 0 a.e., and (1.4) is monotone in sin²φ. ∎

---

## 2. Problem 8: proof of P1 and P4(a)

**Theorem A.** Let p,q ≥ 1, n = p+q ≥ 2, and let K be a convex body of type (p,q) with S_K = C A_K^{n+1}σ, C > 0. Then K is an ellipsoid.

*Step 1: regularity.* f := C A^{n+1} is a positive continuous function of φ∈[0,π/2]. The map (s,t,ξ,η) ↦ (sξ,tη) from (∂M∩{s,t>0})×S^{p−1}×S^{q−1} to ∂K is
injective, its image is ∂K up to an H^{n−1}-null set, its Jacobian is s^{p−1}t^{q−1}, and a normal angle of M at (s,t) is a normal angle of K at (sξ,tη). In
the same coordinates dσ = sin^{p−1}φ cos^{q−1}φ dφ dξ dη. So (P8) says, for Borel sets B ⊂ [0,π/2],

(2.1)  ∫_{(s,t)∈∂M, s,t>0, normal angle in B} s^{p−1}t^{q−1} dH¹ = ∫_B f(φ) sin^{p−1}φ cos^{q−1}φ dφ.

The right side has no atoms. So M has no edge with normal angle in [0,π/2], endpoints included (no facet at φ = 0, no vertical segment at φ = π/2).
Thus x,z are continuous on [0,π/2], x(0) = 0, z(0) = P, x(π/2) = Q, z(π/2) = 0. If x = 0 on [0,φ_1], φ_1 > 0, then the left side of (2.1) is 0 for B = (0,φ_1) and
the right side is not. So x > 0 on (0,π/2], and likewise z > 0 on [0,π/2). With dx = cos φ dS_M, dz = −sin φ dS_M, (2.1) says that S_M has on
(0,π/2) the continuous positive density

(2.2)  R = f/(λ^{p−1}μ^{q−1}),  x' = R cos φ,  z' = −R sin φ,

and therefore

(2.3)  (x^p)' = p f μ^{1−q} sin^{p−1}φ cos φ,  (z^q)' = −q f λ^{1−p} cos^{q−1}φ sin φ.

As φ→0 we have μ→P, and as φ→π/2 we have λ→Q. Comparing (2.3) with (sin^pφ)' and (cos^qφ)' (l'Hôpital),

(2.4)  λ(0)^p = f(0)P^{1−q} > 0,  μ(π/2)^q = f(π/2)Q^{1−p} > 0.

So λ, μ, κ extend to positive continuous functions on [0,π/2], and they are C¹ on (0,π/2).

*Step 2: normalisation.* (P8) is invariant under D_c. By (1.2) we may assume max_{[0,π/2]}κ = 1 = κ(φ_0). Put a = λ(φ_0) = μ(φ_0) = h(φ_0). By Lemma 1,
h is nonincreasing and A is nondecreasing, so **f = CA^{n+1} is nondecreasing.** By (1.1), λ ≤ h ≤ μ.

*Step 3: f(φ_0) = a^{n−1}.* If φ_0 = 0, then a = P and (2.4) gives f(0) = a^pP^{q−1} = a^{n−1}. If φ_0 = π/2, then a = Q and (2.4) gives the same. If φ_0∈(0,π/2), then
κ'(φ_0) = 0. By (2.2), λ' = cot φ (R−λ) and μ' = tan φ (μ−R). So cot φ_0 (R−a) = tan φ_0 (a−R), hence R(φ_0) = a and f(φ_0) = a^{p−1}a^{q−1}a.

*Step 4: comparison with the ball aB.*
On (φ_0,π/2): f ≥ a^{n−1} and λ ≤ h ≤ h(φ_0) = a. By (2.3), (z^q)' ≤ −q a^q cos^{q−1}φ sin φ = (a^q cos^qφ)'. Both z^q and a^q cos^qφ are equal to a^q cos^qφ_0 at φ_0 and to
0 at π/2. So they coincide on [φ_0,π/2]: z = a cos φ, R = −z'/sin φ = a, x' = a cos φ, and x = a sin φ because this holds at φ_0.
On (0,φ_0): f ≤ a^{n−1} and μ ≥ h ≥ h(φ_0) = a. By (2.3), (x^p)' ≤ p a^p sin^{p−1}φ cos φ = (a^p sin^pφ)'. Both x^p and a^p sin^pφ vanish at 0 and agree at φ_0. So
x = a sin φ on [0,φ_0], R = a, z' = −a sin φ, and z = a cos φ because this holds at φ_0.
Hence the normalised K is aB, and the original K is an ellipsoid. ∎

P1 is (p,q) = (n−1,1); P4(a) is the general case.

**Second proof of the main step for q = 1 (independent check).** For q = 1, (2.3) says that λ^{n−1}(φ) = sin^{1−n}φ ∫_0^φ (n−1) f sin^{n−2} cos is a weighted mean of f
over (0,φ). If f is nondecreasing, then λ^{n−1} ≤ f and λ' = λ^{2−n}cot φ (f−λ^{n−1}) ≥ 0. From z = ∫_φ^{π/2} tan t dx(t) and x = λ sin t one gets
z = λ cos φ+∫_φ^{π/2} λ'(t) sec t dt, i.e. 1/κ(φ)−1 = (λ(φ)cos φ)^{-1} ∫_φ^{π/2} λ'(t) sec t dt. If κ(φ_j)→1 and φ_j→φ_0 < π/2, then λ' = 0 on (φ_0,π/2), so f equals its own mean
there and, being nondecreasing, is constant. If φ_0 = π/2, the right side tends to Q^{1−n}(f(π/2)−Q^{n−1}), so f(π/2) equals the mean of f over (0,π/2) and again f is constant.

---

## 3. Problem 5: proof of P2 and P4(b), without regularity

**Theorem B.** Let p,q ≥ 1, p+q ≥ 3, and let K be a convex body of type (p,q) with h_K A_K = C, C > 0. Then K is an ellipsoid.

The hypothesis is symmetric in the two factors, so we assume **p ≥ 2** (for bodies of revolution p = n−1 ≥ 2, q = 1).

*Step 1: M has no edge with normal angle in (0,π/2).* Claim: A is differentiable on (0,π/2) and

(3.1)  A'(φ) = (2 sin φ cos φ/(n−1)) ∫_{S^{n−2}} c² g'(|b|²+c²sin²φ) dσ.

Let s = sin²φ∈[s_1,s_2] ⊂ (0,1) and w(s) = |b|²+c²s, c ≠ 0. Then w ≥ c²s_1 and 1−w = |a|²+c²(1−s) ≥ c²(1−s_2). So
|∂_s g(w(s))| ≤ C_K c²(w(1−w))^{-1/2} ≤ C_K(s_1(1−s_2))^{-1/2}, and the difference quotients of s ↦ g(w(s)) are uniformly bounded. For fixed s, w is a nonconstant
polynomial on the connected sphere S^{n−2} (n−2 ≥ 1; w = 0 at |a| = 1 and w = s at |c| = 1), so preimages of null sets are null and g is differentiable
at w for a.e. (a,b,c). Dominated convergence gives (3.1). So h = C/A is differentiable at every φ∈(0,π/2); every F(M,φ), φ∈(0,π/2), is one point, and x,z,λ,μ
are continuous on (0,π/2).

*Step 2: μ ≥ μ_0 > 0 on (0,π/2).* Let r(t) = max{s: (s,t)∈M}. The linear map (x_⊥,y) ↦ (x_⊥−cot φ (y·η)ξ, y) from ℝ^{p−1}×ℝ^q onto u^⊥ has Jacobian 1/sin φ. So

(3.2)  sin φ A(φ) = ω_{p−1} G(cot²φ),  G(τ) = ∫_{|y|≤P} (r(|y|)²−τ(y·η)²)_+^{(p−1)/2} dy.

Since r is continuous at 0 and r(0) = Q > 0, there is δ∈(0,P) with r(t)²−t² ≥ δ for 0 ≤ t ≤ δ. Let 0 ≤ τ_1 < τ_2 ≤ 1. For |y| ≤ δ the two values of
r²−τ_i(y·η)² lie in [δ,Q²], and by the mean value theorem (exponent (p−1)/2 > 0) the integrand decreases by at least c_δ(τ_2−τ_1)(y·η)²; for other y it does not
increase. So G(τ_1)−G(τ_2) ≥ c_1(τ_2−τ_1) with c_1 > 0. Hence H := h/sin φ = C/(ω_{p−1}G), as a function of τ = cot²φ∈(0,1], satisfies H(τ_2)−H(τ_1) ≥ c_2(τ_2−τ_1), c_2 > 0.
But d(h/sin φ)/dφ = −z/sin²φ and dτ/dφ = −2 cot φ/sin²φ, so dH/dτ = z/(2 cot φ) = μ sin φ/2. Thus μ ≥ 2c_2 on [π/4,π/2). For φ ≤ π/4,
μ ≥ z(φ) ≥ z(π/4) = μ(π/4)cos(π/4) > 0.

*Step 3: λ ≤ λ_1 < ∞ on (0,π/2).* First: **g' ≥ −C_2 a.e. on (0,1).** By (1.3), g'(v) < 0 needs a normal angle φ < ψ at X(ψ), and then
−g' = (n−1)ρ^{n−1}tan(ψ−φ)/(2 sin ψ cos ψ). Since tan(ψ−φ) ≤ tan ψ, −g'(v) ≤ (n−1)ρ^{n−1}/(2v), which is bounded for v ≥ v_0, for any fixed v_0 > 0. Let v be small. Then φ ≠ 0, because
X(ψ)∈F(M,0) means ρ cos ψ = P, i.e. v ≥ P²/max ρ². So φ∈(0,π/2) and max ρ·cos ψ ≥ ρ cos ψ = z = μ(φ)cos φ ≥ μ_0 cos φ. Hence cos φ ≤ C cos ψ, and for v ≤ v_0
small, sin φ and sin ψ are ≥ √3/2. With tan(ψ−φ) ≤ cot φ we get −g'(v) ≤ C cot φ/cos ψ ≤ C' cos φ/cos ψ ≤ C''. This proves the bound.
Now (3.1) gives A' ≥ −C_3 sin φ cos φ, so h' = −CA'/A² ≤ C_4 sin φ cos φ and x = h sin φ+h' cos φ ≤ C_5 sin φ.

So sup κ < ∞. Also sup κ > 0, because x(φ)→Q as φ→π/2; and x(φ)→0 as φ→0, so F(M,0) = {(0,P)}. D_cK satisfies (P5) too, so Steps 1–3 hold for it. By (1.2) we
may assume **sup κ = 1.** Lemma 1 applies: g' ≥ 0 a.e.

*Step 4: the identity.* From h' = −(h/A)A', (1.1) and (3.1), for every φ∈(0,π/2),

(3.3)  μ(φ)−λ(φ) = (2h/((n−1)A)) ∫_{S^{n−2}} c² g'(|b|²+c²sin²φ) dσ,  g' ≥ 0.

Take φ_j with κ(φ_j)→1. Then (μ−λ)(φ_j) = λ(1/κ−1)(φ_j)→0, because λ ≤ λ_1. As h/A is bounded below, the integrals in (3.3) tend to 0 along φ_j. Pass to a
subsequence φ_j→φ_0∈[0,π/2] and put s_j = sin²φ_j, s_0 = sin²φ_0.

*Step 5a: q ≥ 2.* On S^{n−2} the vector (|a|²,|b|²,c²) has a positive continuous density on the open simplex (Dirichlet with parameters (p−1)/2, (q−1)/2, 1/2 > 0).
Let 0 < ε < 1/4 and s∈[0,1]. If c²∈(ε/4,ε/2) and w = |b|²+c²s∈(ε,1−ε), then |b|² ≥ ε/2 and |a|² = 1−w−c²(1−s) ≥ ε/2. So the density is bounded below there, and
∫c²g'(|b|²+c²s)dσ ≥ c_ε∫_ε^{1−ε}g'(w)dw = c_ε(g(1−ε)−g(ε)) with c_ε > 0 independent of s. Along φ_j this tends to 0. So g(1−ε) = g(ε) for all ε, g is constant, and K is a ball.

*Step 5b: q = 1.* Now b is absent, and w = c² has a positive continuous density on (0,1), because n−2 ≥ 1. So for s∈(0,1), ε∈(0,1/2),

(3.4)  ∫_{S^{n−2}} c²g'(c²s)dσ ≥ m_ε∫_ε^{1−ε}g'(ws)dw = (m_ε/s)[g((1−ε)s)−g(εs)] ≥ 0,  m_ε > 0.

(i) φ_0 = π/2. Then g(1−ε) = g(ε) for all ε, so g is constant and K is a ball. This uses only that *there are φ_j→π/2 with κ(φ_j)→1.*
(ii) 0 < φ_0 < π/2. Then g((1−ε)s_0) = g(εs_0) for all ε, so g is constant on [0,s_0]. So ∂M is a circular arc of some radius a centred at 0 for polar angles
ψ∈[π/2−φ_0,π/2]. For φ∈(π/2−φ_0,π/2) the point a(sin φ,cos φ) has normal angle φ; since F(M,φ) is one point, it is the support point, and κ(φ) = 1. So (i) applies.
(iii) φ_0 = 0. By (3.4) with ε = 1/4 the mean of g' ≥ 0 over (s_j/4,3s_j/4) tends to 0. Choose there a point v_j at which ρ is differentiable and g'(v_j) is at most this
mean. Let ψ_j = arccos √v_j→π/2 and let φ'_j ≥ ψ_j be an outer normal angle at X(ψ_j) (Lemma 1). By (1.3), tan(φ'_j−ψ_j) ≤ C g'(v_j) cos ψ_j = o(π/2−ψ_j). Hence φ'_j < π/2 for
large j, φ'_j→π/2, (π/2−φ'_j)/(π/2−ψ_j)→1, and κ(φ'_j) = tan ψ_j cot φ'_j = tan(π/2−φ'_j)/tan(π/2−ψ_j)→1. So (i) applies.

In all cases the normalised K is a ball, and the original K is an ellipsoid. ∎

P2 is (p,q) = (n−1,1). P4(b) is p,q ≥ 2. If one assumes C² and positive curvature there, Steps 1–3 are immediate and Step 5a finishes.

**Remark (where n ≥ 3 is used).** For n = 2 the sphere S^{n−2} is {c = ±1}, and (3.3) says that μ−λ is a positive factor times g'(sin²φ). Then κ(φ_0) = 1 only gives κ = 1 at one
conjugate point and nothing propagates. This is the Radon curve phenomenon. For n ≥ 3 the distribution of c² has full support in [0,1].

---

## 4. Π²K = cK: proof of P5

**Theorem C.** Let n ≥ 3.
(a) A strictly convex body of revolution K ⊂ ℝⁿ with Π²K = cK, c > 0, is an ellipsoid.
(b) A convex body of revolution K ⊂ ℝⁿ with Π²K = cK that is not strictly convex is a centred circular cylinder {|x| ≤ Q, |z| ≤ P}. Conversely, centred ellipsoids and
these cylinders satisfy Π²K = cK (and ΠK = TK for some T∈GL(n)).
(c) If K ⊂ ℝⁿ is a convex body with ΠK = TK, T∈GL(n), then Π²K = cK for some c > 0.

So for every n ≥ 3 (P5 states n = 3) the convex bodies of revolution with (P2), and those with ΠK = TK, are exactly the centred ellipsoids of revolution and
the centred circular cylinders.

K = c⁻¹Π²K is origin-symmetric, so K and L := ΠK are of type (n−1,1), and ΠL = cK. Write x_K,z_K,λ_K,μ_K,κ_K,Q_K,P_K, etc.
Cauchy's formula: h_{ΠN}(u) = |N|u^⊥| = ½∫|u·w|dS_N(w).

**4.1 Faces.** For N of type (n−1,1) let r_N ≥ 0 be the radius of the ball F(N,e_n), and H_N ≥ 0 the half-length of the vertical segment F(N,e_1). The support function of
F(ΠN,u) is the directional derivative h'_{ΠN}(u;w) = ½∫_{u·v≠0}sgn(u·v)(v·w)dS_N(v)+½∫_{u^⊥}|v·w|dS_N(v). The second term is even in w, so F(ΠN,u) is one point iff it
vanishes for all w, i.e. iff S_N(u^⊥) = 0. On S^{n−1}∖{±e_n} the measure S_N is a mixture of uniform measures on the latitude spheres {(sin θ ω,cos θ): ω∈S^{n−2}}, and if u is not
vertical, u^⊥ meets each of them in a null set (n−2 ≥ 1). So only the equator (for u = ±e_n) and the poles (for u horizontal) can contribute, with
S_N(equator) = |S^{n−2}|Q_N^{n−2}·2H_N and S_N({±e_n}) = 2ω_{n−1}r_N^{n−1}. Therefore, using ∫_{S^{n−2}}|ω_1|dσ = 2ω_{n−2},

(4.1)  ΠN is strictly convex ⟺ r_N = H_N = 0;  r_{ΠN} = 2ω_{n−2}Q_N^{n−2}H_N;  H_{ΠN} = ω_{n−1}r_N^{n−1}.

Also P_{ΠN} = |N|e_n^⊥| = ω_{n−1}Q_N^{n−1} and Q_{ΠN} = |N|e_1^⊥| = 2ω_{n−2}∫_0^{P_N}r_N(z)^{n−2}dz, where r_N(z) is the radius of N at height z.

**4.2 Proof of (b) and (c).** Let K not be strictly convex. Since K = c⁻¹ΠL, (4.1) gives r_L > 0 or H_L > 0, i.e. H_K > 0 or r_K > 0.
*Case r_K > 0.* H_L = ω_{n−1}r_K^{n−1} and r_K = c⁻¹2ω_{n−2}Q_L^{n−2}H_L give c = 2ω_{n−2}ω_{n−1}Q_L^{n−2}r_K^{n−2}. With P_K = c⁻¹ω_{n−1}Q_L^{n−1} this yields 2ω_{n−2}P_K r_K^{n−2} = Q_L. On the
other hand Q_L = 2ω_{n−2}∫_0^{P_K}r_K(z)^{n−2}dz ≥ 2ω_{n−2}P_K r_K^{n−2}, because r_K(z) ≥ r_K(P_K) = r_K. So equality holds, r_K(z) = r_K for all z∈[0,P_K], and K is a cylinder.
*Case r_K = 0, H_K > 0.* Then r_L = 2ω_{n−2}Q_K^{n−2}H_K > 0 and Π²L = Π(cK) = c^{n−1}L. By the first case L is a cylinder. Then S_L lives on the equator and the poles, so K = c⁻¹ΠL is a
cylinder and r_K > 0, a contradiction: this case does not occur.
*Converse.* Π maps the cylinder with radius Q and half-height H to the one with (2ω_{n−2}Q^{n−2}H, ω_{n−1}Q^{n−1}); this is a diagonal image, and Π² multiplies both Q and H by
ω_{n−1}(2ω_{n−2})^{n−1}Q^{(n−1)(n−2)}H^{n−2}. For ellipsoids use 1.1.
*(c)* By Fubini V(K[n−1],ΠN) = V(N[n−1],ΠK). With N = ΠK and Minkowski's inequality, |ΠK|^n = V(K[n−1],Π²K)^n ≥ |K|^{n−1}|Π²K|, with equality iff K and Π²K are homothetic. If
ΠK = TK, then |Π²K| = |ΠTK| = |det T|^{n−1}|ΠK| and |ΠK| = |det T||K|, so equality holds. K = T⁻¹ΠK is origin-symmetric, so Π²K = cK. ∎(b),(c)

**4.3 Strictly convex solutions: formulas and smoothness.** From now on K is strictly convex. By (4.1), L is strictly convex; and K = c⁻¹ΠL. The functions x,z of K and of L are
continuous on [0,π/2], x(0) = 0, z(π/2) = 0. Projection to e_n^⊥ gives ∫_{w_n>0, θ(w)∈B}w_n dS_K(w) = ω_{n−1}∫_B d(x_K^{n−1}) for Borel B ⊂ [0,π/2), where θ(w) is the normal angle. The
support point of L at u is ∇h_L(u) = ½∫sgn(u·w)w dS_K(w). For u_φ = (sin φ e_1,cos φ) and w = (sin θ ω,cos θ) we have u_φ·w = sin φ sin θ (ω_1+cot φ cot θ). Average over
ω∈S^{n−2} (uniform) and put π(t) = P(|ω_1| < t), e(t) = E[ω_1; ω_1 > t]; so e(t) = 0 for t ≥ 1 and e(t) = e(0)(1−t²)^{(n−2)/2} on [0,1]. For 0 < φ < π/2,

(4.2)  z_L(φ) = ω_{n−1}∫π(cot φ cot θ) d(x_K^{n−1})(θ),
(4.3)  x_L(φ) = 2ω_{n−1}∫e(cot φ cot θ) tan θ d(x_K^{n−1})(θ),  where tan θ d(x_K^{n−1}) = (n−1)x_K^{n−2}|dz_K|,

and the same formulas hold with (K,L) replaced by (L,cK). (Check: K = B gives x_L = ω_{n−1}sin φ, z_L = ω_{n−1}cos φ.)

*K and L are C¹.* The measure d(x_K^{n−1}) has no atoms and is not zero, and π > 0 on (0,∞). So z_L > 0 on [0,π/2), and likewise z_K > 0 on [0,π/2). Hence x_K(θ) < Q_K for θ < π/2 (otherwise M_K
contains a vertical segment), and d(x_K^{n−1}) charges every interval (θ_1,π/2). For φ_1 < φ_2 the integrand of (4.3) does not decrease from φ_1 to φ_2, and it strictly increases for
θ∈(π/2−φ_2,π/2). So x_L is positive and strictly increasing on (0,π/2). The outer normals at a boundary point X of L are the N with ∇h_L(N) = X; by the symmetries they are determined
by X and by a closed interval of normal angles φ with (x_L,z_L)(φ) fixed, and this interval is one point (for X on the axis or on the equator use x_L > 0 on (0,π/2], z_L > 0 on
[0,π/2)). So L has unique normals, i.e. L is C¹. The same holds for K.

**4.4 sup κ_L < ∞.** *Lower bound for μ_L.* We have c_0 min(1,t) ≤ π(t) ≤ C min(1,t) with c_0 > 0. For φ∈[π/4,π/2), min(1,cot φ cot θ) ≥ cot φ min(1,cot θ), so by (4.2)
z_L ≥ c_1 cot φ with c_1 > 0, and μ_L ≥ c_1. For φ ≤ π/4, μ_L ≥ z_L(φ) ≥ z_L(π/4) > 0.
*Upper bound for λ_L.* Put X = x_L; X is nondecreasing and X(0+) = 0. By (4.3), X(φ) ≤ C_1∫_{θ>π/2−φ}|dz_K| = C_1 z_K(π/2−φ). By (4.2) for the pair (L,cK),
z_K(π/2−φ) ≤ C_2∫min(1,tan φ cot θ)d(X^{n−1})(θ) = C_2 tan φ∫_φ^{π/2}X(θ)^{n−1}sin⁻²θ dθ (integration by parts; the boundary terms vanish). So

(4.4)  Y(φ) := X(φ)/tan φ ≤ C_3∫_φ^{π/2}X(θ)^{n−1}sin⁻²θ dθ.

For θ ≤ r ≤ π/4, X^{n−1}sin⁻²θ = X^{n−2}Y/(sin θ cos θ) ≤ 2X(r)^{n−2}Y(θ)/θ. Since n ≥ 3 and X(0+) = 0, we can fix r with ε := 2C_3X(r)^{n−2} ≤ 1/4. Then
Y(φ) ≤ C_r+ε∫_φ^rY(θ)dθ/θ for φ ≤ r, and Gronwall's inequality in the variable log(r/φ) gives Y(φ) ≤ C_r(r/φ)^{1/4}, i.e. X(φ) ≤ Cφ^{3/4}. So X^{n−1}sin⁻²θ ≤ Cθ^{3(n−1)/4−2} ≤ Cθ^{-1/2} near
0 is integrable, and (4.4) gives X ≤ C tan φ near 0. Hence λ_L is bounded on (0,π/2), and sup κ_L < ∞. (Here strict convexity is used quantitatively; for the cylinder X(0+) > 0.)

*Reduction.* L is a strictly convex body of revolution with Π²L = c^{n−1}L, and K = c⁻¹ΠL is an ellipsoid if L is. So we rename L as K. Then we apply some D_t, which preserves strict
convexity, the C¹ property and (P2). So we may assume **sup κ_K = 1**, i.e. λ_K ≤ μ_K, and again L = ΠK, ΠL = cK, with K and L strictly convex and C¹.

**4.5 Derivative inequalities.** For N strictly convex of type (n−1,1) and v∈[0,1] let h̃_N(v) be the value of h_N at the normal angle arccos √v, i.e. for unit u with u_n² = v. By (1.1), h̃_N is
C¹ on (0,1) and h̃_N'(v) = ½(μ_N−λ_N). Let N_φ ⊂ ℝ^{n−1} be the projection N|u_φ^⊥ in the orthonormal basis (cos φ e_1−sin φ e_n, e_2,…,e_{n−1}). A unit vector y has n-th
coordinate −y_1 sin φ, so h_{N_φ}(y) = h̃_N(y_1²sin²φ), and h_{ΠN}(u_φ) = |N_φ|.

**Lemma 2.** Let N be strictly convex of type (n−1,1), N* := ΠN, 0 < φ < π/2, and write [v] for the value at the normal angle arccos √v.
(i) If μ_N ≥ λ_N on (0,π/2), then (λ_{N*}−μ_{N*})(φ) ≥ (1/(n−1))∫_{S^{n−2}}y_1²(μ_N−λ_N)[y_1²sin²φ]dS_{N_φ}(y).
(ii) If μ_N ≤ λ_N on (0,π/2), then (μ_{N*}−λ_{N*})(φ) ≥ (1/(n−1))∫_{S^{n−2}}y_1²(λ_N−μ_N)[y_1²sin²φ]dS_{N_φ}(y).

*Proof.* N* is strictly convex by (4.1), so h_{N*} is differentiable. (i) h̃_N is nondecreasing, so N_φ ⊂ N_{φ'} for φ < φ'. By monotonicity of mixed volumes |N_{φ'}| ≥ V(N_φ[n−2],N_{φ'}), so
|N_{φ'}|−|N_φ| ≥ (1/(n−1))∫(h_{N_{φ'}}−h_{N_φ})dS_{N_φ}. Divide by φ'−φ and let φ'↓φ; by Fatou's lemma (the integrands are ≥ 0)
h_{N*}'(φ) ≥ (1/(n−1))∫h̃_N'(y_1²sin²φ)·2y_1²sin φ cos φ dS_{N_φ}(y). Insert (1.1) and h̃_N' = ½(μ_N−λ_N). (ii) is the same with φ'↑φ, because then N_{φ'} ⊃ N_φ. ∎

**Lemma 3.** Let N be strictly convex, C¹, of type (n−1,1). Then S_{N_φ} has full support on S^{n−2} for every φ∈[0,π/2], and φ ↦ S_{N_φ} is weakly continuous on [0,π/2].

*Proof.* A normal y of N_φ at a point is a normal of N at any preimage of the point, so N_φ has unique normals. Its Gauss map is continuous and onto, so the preimage of a nonempty open set is a
nonempty open subset of ∂N_φ and has positive area. h_{N_φ}(y) is continuous in φ uniformly in y, so N_φ is continuous in the Hausdorff metric and S_{N_φ} is weakly continuous. ∎

Put D_K = μ_K−λ_K ≥ 0. Lemma 2(i) with N = K gives D_L := λ_L−μ_L ≥ 0. Then Lemma 2(ii) with N = L, N* = cK applies. So for 0 < φ < π/2

(4.5)  D_L(φ) ≥ (1/(n−1))∫y_1²D_K[y_1²sin²φ]dS_{K_φ}(y),  c D_K(φ) ≥ (1/(n−1))∫y_1²D_L[y_1²sin²φ]dS_{L_φ}(y).

**Claim.** If φ_j→φ_0∈(0,π/2] and D_K(φ_j)→0, then D_L[v] = 0 for all v∈(0,sin²φ_0). The same holds with K and L interchanged.
*Proof.* Let χ ≥ 0 be continuous with compact support in {y∈S^{n−2}: 0 < y_1² < 1}. D_L[·] is continuous on (0,1), so χy_1²D_L[y_1²sin²φ_j]→χy_1²D_L[y_1²sin²φ_0] uniformly. With (4.5) and weak
convergence, ∫χy_1²D_L[y_1²sin²φ_0]dS_{L_{φ_0}} = 0. Full support gives D_L[y_1²sin²φ_0] = 0 whenever 0 < y_1² < 1. ∎

**4.6 End of the proof of (a).** Take φ_j→φ_0∈[0,π/2] with κ_K(φ_j)→1. λ_K is bounded (λ_K ≤ Q_K/sin φ and λ_K ≤ μ_K ≤ P_K/cos φ), so D_K(φ_j) = λ_K(1/κ_K−1)(φ_j)→0.
*φ_0 > 0.* By the Claim, D_L = 0 at all normal angles in (π/2−φ_0,π/2). Take φ'_j→π/2 there. The Claim with K,L interchanged and φ_0 = π/2 gives D_K[v] = 0 for all v∈(0,1). So h_K' = 0 and K is a ball.
*φ_0 = 0.* By (4.5), ∫y_1²D_L[y_1²sin²φ_j]dS_{L_{φ_j}}→0. On the open set U = {1/4 < y_1² < 3/4} we have liminf S_{L_{φ_j}}(U) ≥ S_{L_0}(U) > 0. So there are y^{(j)}∈U with D_L→0 at the normal angles
arccos(|y_1^{(j)}|sin φ_j)→π/2. The Claim with K,L interchanged gives again D_K = 0 on (0,π/2), and K is a ball.
Undoing the reductions, the original K is an ellipsoid. ∎

---

## 5. The volume product inequality: proof of P3

Let n ≥ 2, let K be an origin-symmetric convex body with (P8), and L = IK, ρ_L = A_K. L is convex by Busemann's theorem (for n = 2, IK is 2K rotated by 90°), so h_{L°} = 1/ρ_L.

*Minkowski.* V(K[n−1],L°) = (1/n)∫ρ_L⁻¹·Cρ_L^{n+1}dσ = C|L|. So C^n|L|^n ≥ |K|^{n−1}|L°|.
*Hölder.* ρ_L^n = (h_Kρ_L^{n+1})^{n/(n+1)}(h_K^{-n})^{1/(n+1)}. With n|K| = ∫h_K dS_K = C∫h_Kρ_L^{n+1}dσ and n|K°| = ∫h_K^{-n}dσ we get |L|^{n+1} ≤ (|K|/C)^n|K°|.
Together |K|^{n−1}|L°||L|^{-n} ≤ C^n ≤ |K|^n|K°||L|^{-n−1}, i.e. **|L||L°| ≤ |K||K°|.**

*Equality* forces equality in Hölder's inequality: h_Kρ_L^{n+1} is proportional to h_K^{-n}, i.e. A_K = c_1/h_K (so K also satisfies (P5)). Then S_K = C'h_K^{-(n+1)}σ with a positive continuous density, and K is
an ellipsoid by [MDP, Theorem 1.1]: *if a convex body K ⊂ ℝ^N possesses a curvature function f_K (a positive continuous density of S_K) and f_K = c_K h_K^{-N-1} for some constant c_K > 0, then K is an ellipsoid.*
Its hypotheses are exactly what we have. Conversely, for a centred ellipsoid IK = c_1K°, and both products are ω_n². ∎

*Remarks.* Only S_K = Cρ_L^{n+1}σ with L convex was used, not L = IK. By Theorem A the inequality is an equality for bodies of type (p,q), so P3 carries information only about hypothetical solutions
without such symmetry. If |IK||(IK)°| ≥ |K||K°| holds for all K (conjecture on the N112 sheet), P3 solves Problem 8.

---

## 6. Literature (P6), searched 21 December 2026

Searches: arXiv listings up to December 2026 for "Busemann-Petty", "intersection body", "projection body", "curvature image", "bodies of revolution", "characterization of ellipsoids"; preprint repositories for
"Busemann-Petty", "intersection body", "projection body" (2026); the works citing [ANRY], [I18], [SZ], [MSY], [I20], [MDP] in an open citation index; web searches for each claim. Abstracts were read for all candidates, and the relevant parts of the papers named below.

- **P1, P4(a) (Problem 8).** Known: the planar case (Petty 1955, Theorem 5.6, as quoted in [ANRY]) and the local theorem near the ball ([ANRY], the Theorem in §1). For the different equation
  f_K = c h_K^{-n-1}, Petty 1985 treated bodies of revolution (as reported in [MDP], §1). I found no global result on Problem 8 for any symmetry class. **Nothing found in print.**
- **P2 for odd n, P4(b) (Problem 5).** [MSY], §9, say that Problem 5 is open for n ≥ 3 and that they do not see how to extend their method. A preprint of 4 December 2026 (DOI 10.5281/zenodo.24842078) still calls
  the global question open for d ≥ 3. Even n for bodies of revolution is on the N112 sheet of this project. **Nothing found in print for odd n or for O(p)×O(q).**
- *Adjacent, not implying P1 or P2:* an unrefereed preprint of 15 December 2026 (DOI 10.5281/zenodo.25217520) proves |K|²|(IK)°| ≤ 64/27 in ℝ³ with equality only for ellipsoids (the sixth Busemann–Petty problem for
  n = 3). For a solution of (P5) in ℝ³ it gives C ≥ (3/4)|K|, while Busemann's intersection inequality gives C³ ≤ π³|K|²/(ω_3|K°|); by the Blaschke–Santaló inequality the two bounds are compatible, so
  Problem 5 is not decided by it.
- **P5.** Weil 1971: polytopes. Local theorems: [SZ], [I18], Ortega-Moreno–Schuster 2021 (arXiv:2104.11552). Mielke-Sulz (arXiv:2609.13517, Theorem 6.1) proves Petty's conjectured projection inequality for bodies of
  revolution with equality only for ellipsoids. This classifies *minimisers*, not fixed points (the cylinder is a fixed point), and the paper does not claim a classification of fixed points. The 2026 papers on Petty's
  polar projection problem (arXiv:2611.17926, and an unrefereed preprint on the fixed points of K ↦ (ΠK)° and of its square) treat different equations. The reduction (c) is known (Schneider; Saroglou,
  arXiv:1409.4347, §2). arXiv:2510.26381 and arXiv:2611.23812 concern intersection-type operators only. **Nothing found in print.**
- **P3 is contained in print in substance.** For a convex body M with Santaló point 0 let ΛM be the curvature image, f_{ΛM} = (|M|/|M*|)h_M^{-(n+1)}. [I20], §1 (attributing the observations to Lutwak,
  J. Differential Geom. 23 (1986), 1–13) displays |M||M*| ≤ (|ΛM|/|M|)^{n−1}|ΛM||(ΛM)*| and |ΛM| ≤ |M|, and concludes that Λ strictly increases the volume product unless M is an origin-centred ellipsoid (with
  [MDP] for the equality case). Take M = (IK)°. Then h_M = 1/A_K, and (P8) says exactly that K is a dilate of ΛM (uniqueness in Minkowski's problem; both bodies are origin-symmetric). So the printed inequality
  reads |(IK)°||IK| ≤ |K||K°|, with the same equality case. I did not find it formulated for Problem 8, but it is a one-line corollary.

**Sources.** [ANRY] Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021), arXiv:2101.08384. [I18] Ivaki, Mathematika 64 (2018), arXiv:1610.03796. [I20] Ivaki, *Iterations of curvature images*, Mathematika 66 (2020),
640–648, arXiv:1911.04534. [MDP] Marini, De Philippis, *A note on Petty's theorem*, Kodai Math. J. 37 (2014), 586–594. [MSY] Milman, Shabelman, Yehudayoff, Invent. Math. 241 (2025), arXiv:2408.08171. [SZ] Saroglou, Zvavitch,
J. Funct. Anal. 272 (2017), arXiv:1511.03381.

**Imported results used in Sections 1–5.** Checked in a source: [MDP, Theorem 1.1]; Busemann's convexity theorem (K origin-symmetric and convex ⇒ IK convex; as stated in [MSY], §1); Minkowski's first inequality with its
equality case (as stated in arXiv:1409.4347, §2); weak continuity of S_K under Hausdorff convergence ([MDP], (2.3)). Textbook facts used from memory: monotonicity of mixed volumes, Cauchy's projection formula, the formula
h_{F(K,u)} = h_K'(u;·), differentiability of h_K at u iff F(K,u) is one point, uniqueness in Minkowski's problem (only in Section 6).

---

## 7. Checks

**Special and degenerate cases.** Ellipsoids: κ is constant and all inequalities are equalities. n = 2: Theorem A survives, Theorem B fails exactly at the propagation step (Radon curves). Double cone: κ = ∞ near the
equator; for (P5) this is excluded by Step 2 (h = Q sin φ near the equator would make sin φ·A(φ) constant there, but G is strictly decreasing). Cylinder: excluded for (P5) by Steps 2–3 and for (P8) by (2.1); for (P2) it is the
genuine second family, and (4.4) shows why strictly convex solutions stay away from it. So the claims are neither vacuous nor trivial.

**Points I attacked in my own proofs.** (1) n = 3, where the density of c² is singular at 1: Step 1 of Theorem B has a bound that is uniform in (a,b,c). (2) sup κ attained only in the limit at the pole or at the equator:
φ_0∈{0,π/2} in Theorem A, cases (i) and (iii) of Step 5b, and 4.6. (3) Corners of M: (1.3) holds for every outer normal at a point where ρ is differentiable. (4) Full support of S_{N_φ} needs C¹, which is proved in 4.3, not
assumed. (5) Finiteness of sup κ without smoothness: Steps 2–3 of Theorem B, and 4.4. (6) Fatou and the factor 1/(n−1) in Lemma 2 are only lower bounds; the exact first variation has no such factor, which is irrelevant here.

**Numerics (`code_blind_A/`, evidence only).** `check_identities.py`: (1.1), (1.3), (1.4), (3.1), (3.2) for q = 1, n = 3, 4, 5, 7 on non-ellipsoidal bodies, agreement to 6–8 digits. `check_pq.py`: (1.4), (2.2), (3.1) for
(p,q) = (2,2), (2,3), (3,2). `check_projection.py`: (4.2), (4.3), Lemma 2(i) and the cylinder constants for n = 3. `check_P3.py`: |L||L°| ≤ |K||K°| for S_K = ρ_L^{n+1}σ on 12 examples (n = 3, 5). `iterate.py`: the
iterations K ↦ (IK)°, K ↦ Λ((IK)°), K ↦ Π²K, started at bodies of revolution far from ellipsoids (n = 3, 5), converge to ellipsoids: after 40 steps sup κ/inf κ on
[0.05, π/2−0.05] falls from 8–7800 to 1.0000–1.0024 in all 18 runs. This agrees with the mechanism: for bodies of revolution sup κ does not increase and inf κ does not decrease under these maps.

## 8. Final verdict

P1, P2, P3, P4, P5: **VALID**, each with a complete proof above; no step is missing. P6: correct as far as I can tell for P1, P2 (odd n), P4 and P5; **for P3 the novelty claim should be withdrawn.**
