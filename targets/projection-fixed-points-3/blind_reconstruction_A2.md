Curated by Paata Ivanisvili

# N108, partial result A2: blind reconstruction of the proofs

Start time: Tue Dec 29 10:30:42 PM PST 2026

**Level: 1.** Besides the statements file I read only files that it allows: in the sheet the statement, "Previous results", the beginning of "Our progress" and the single lines that contain "ellipsoid" or "of revolution" (so I saw the statement of item (ix), not its proof); in the first part `constructor_A.md` the claims, 3.1–3.2 and 4.1–4.2; of its `AUDIT.md` only the headings. I did not open `constructor_A2.md`, any audit of it, or the other files of the first part.

**Result.** All eleven statements are proved as stated (Claim 3 is conditional on (W) in the statement itself). No constant was changed; no level 2 request.

## Status table

| Claim | Status | Level |
|---|---|---|
| Lemma 9.1 | PROVED | 1 |
| Claim 7 | PROVED | 1 |
| Claim 8 | PROVED | 1 |
| Corollary 7a | PROVED | 1 |
| Claim 10 | PROVED | 1 |
| Claim 1 | PROVED | 1 |
| Claim 2 | PROVED | 1 |
| Claim 4 | PROVED | 1 |
| Claim 5 | PROVED | 1 |
| Claim 6 | PROVED | 1 |
| Claim 3 | PROVED (conditional on (W), as stated) | 1 |

Skeleton saved: Tue Dec 29 10:36:45 PM PST 2026. Report completed: Tue Dec 29 10:48:00 PM PST 2026.

## Simple tests made before the proofs

(d = 3, small scripts, not part of any proof.) Lemma 9.1 for K = B, c = π³ and three functions v (v = y₃; v = y₃³+y₁²y₃; v = 1+y₁+y₃|y₃+y₁|): Monte Carlo derivative 76.50/57.37/57.39 against c∫v a dm = 76.49/57.38/57.34 (error about 0.03–0.1). Claims 4 and 5(a) for random symmetric polytopes: equal up to the quadrature error (≤ 2·10⁻⁵ relative). Claim 1 for random polytopes: equal up to 3·10⁻⁵. Claims 5(b) and 6 for prisms over regular 2m-gons (these are solutions with P = 8): smallest eigenvalue of the kernel ≥ −4·10⁻¹⁴, 3E a = 8, min V(K,E,E)/|K| = 1.209, …, 1.116 ≥ ρ = 1.0262, min V(K,K,E)/|K| = 1.241, …, 1.145 ≥ ρ² = 1.0531. No contradiction was found.

## 0. Conventions and tools

**0.1 Normalization of volume.** Π²K = cK uses the Euclidean volume. In Lemma 9.1 and Claims 7, 8 the volume on H is the one with vol_d = vol_H ⊗ ds, s = a(y). For A ∈ GL(d): Π(AK) = |det A|A^{−T}ΠK, Π²(AK) = |det A|^{d−2}AΠ²K; so A𝒦_+^d = 𝒦_+^d, linear images of solutions are solutions, and for |det A| = 1 the constant c is the same. We can choose A with det A = 1 that maps H to e_d^⊥ and e to e_d. *So we may assume H = e^⊥, |e| = 1, a(y) = y·e.* Linear forms are written X = (x,ω) := xa + ω, x ∈ ℝ, ω ∈ H* (ω(e) = 0); S(H*) is the unit sphere of H*, dim H* = d−1 ≥ 2.

**0.2 Regularity.** (First part, 4.1.) If M ∈ 𝒦_+^d then ΠM ∈ 𝒦_+^d, h_{ΠM} ∈ C²(ℝ^d∖0), and D²h_{ΠM}(n) is positive definite on n^⊥. If K ∈ 𝒦_+^d is a solution, apply this to M = ΠK: h_K = c^{−1}h_{Π(ΠK)} ∈ C², D²h_K(n)|_{n^⊥} > 0. So K and ΠK are of class "C²₊": ∂K is a C² hypersurface of positive curvature, every X ≠ 0 is the outer normal at exactly one point, ∇h_K(X), and every boundary point has one normal direction. Also c = |ΠK|/|K| (first part, 4.1).

**0.3 Sections.** Let K be a solution in 𝒦_+^d, |s| < h, ω ∈ S(H*). Let y(s,ω) = q + se be the (unique, by strict convexity) point where ω attains its maximum on K_s. The hyperplane {a = s} meets int K, so the normal cone of K_s at q is the projection to H* of the normal cone (a ray) of K at y; hence the normal of K at y is a positive multiple of exactly one form X(s,ω) = (x(s,ω),ω). Then for every s′ and q′ ∈ K_{s′}: xs′ + ω(q′) ≤ xs + ω(q), i.e. h_{K_{s′}}(ω) ≤ h_{K_s}(ω) − x·(s′−s). So −x is a supergradient of the concave function s ↦ h_{K_s}(ω). Conversely, every supergradient −x̃ gives in the same way a normal (x̃,ω) of K at y, so x̃ = x. Therefore the function is differentiable and

 x(s,ω) = −∂_s h_{K_s}(ω). (0.1)

A form (x,ω) is not parallel to a, so its boundary point is not one of the two poles (the points of height ±h). So (s,ω) ↦ y(s,ω) ↦ (x,ω) are bijections (−h,h)×S(H*) → ∂K∖{poles} → ℝ×S(H*); the second one is a homeomorphism (0.2), the first one too (y ↦ (a(y), normalized H*-part of the normal) is continuous, and y(s,ω) is continuous because K_s depends continuously on s and is strictly convex). In particular x(s,ω) is continuous, and s ↦ x(s,ω) is an increasing bijection of (−h,h) onto ℝ.

**0.4 The measure m.** For Borel g ≥ 0 on (ℝ^d)*∖0, homogeneous of degree 1: ∫g dS_K = ∫g(X)dm. Indeed let ν = (ν₀,ν_H) be the unit normal of ∂K. The function a on ∂K has a tangential gradient of length |ν_H|, so by the coarea formula dℋ^{d−1} = |ν_H|^{−1}dℋ^{d−2}ds off the poles, and g(ν)|ν_H|^{−1} = g(X) as X = ν/|ν_H|. Consequences: ∫|X|dm < ∞; h_{ΠK}(y) = ½∫|y·X|dm; m{X(p) = 0} = 0 for every p ≠ 0 in ℝ^d (S_K has a density); m is positive on nonempty open subsets of (−h,h)×S(H*); ∫ω dS_{K_s}(ω) = 0 for every s.

**0.5 Zonoids.** Let X_i : (Y_i,m_i) → (ℝ^d)* be integrable, Z_i the zonoid with h_{Z_i}(y) = ½∫|X_i·y|dm_i. Then V(Z_1,…,Z_d) = (1/d!)∫|det(X_1,…,X_d)|dm_1⋯dm_d. (For finite sums this is the polarized formula |Σ[−X_i/2,X_i/2]| = Σ_{i_1<…<i_d}|det(X_{i_1},…,X_{i_d})| of the volume of a zonotope; the general case follows by approximation; Weil, McMullen, Shephard.) Since h_{ΠZ}(X₀) = |X₀|·|Z|X₀^⊥| = d·V(Z,…,Z,[−X₀/2,X₀/2]),

 h_{ΠZ}(X₀) = (1/(d−1)!) ∫|det(X₀,X_2,…,X_d)|dm^{d−1}. (0.2)

**0.6 Mixed projection bodies (d = 3).** h_{Π(A,B)}(u) = ½∫|u·x|dS(A,B;x), ΠA = Π(A,A), and

 V(C,D,Π(A,B)) = V(A,B,Π(C,D)) = (1/6)∬|x·y|dS(A,B;x)dS(C,D;y). (0.3)

So |ΠL| = V(ΠL,ΠL,ΠL) = V(L,L,Π²L). A, B may be differences of support functions; then Π(A,B) is one too. For a function g we write g also in place of the body; V(A,B,g) = ⅓∫g dS(A,B). For a solution K with N = ΠK: ΠN = cK, |N| = c|K|, c = P(K)|K|. For ellipsoids: ΠB = πB, P(B) = 3π²/4, Π(TB) = π|det T|T^{−T}B; so E ↦ ΠE is a bijection of the set of centred ellipsoids, |ΠE| = P(B)|E|², Π²E = c_E E, c_E = |ΠE|/|E| = P(B)|E|.

**0.7 Quadratic inequalities (d = 3).** Alexandrov–Fenchel: V(A,D,C)² ≥ V(A,A,C)V(D,D,C). *Let C be a convex body with interior points.*

(AF1) *If g = h_A − h_D and V(C,C,g) = 0, then V(C,g,g) ≤ 0.* Proof: replace A, D by A+tC, D+tC; g does not change. With α_t = V(C,A+tC,A+tC), δ_t = V(C,D+tC,D+tC) the inequality gives V(C,g,g) ≤ α_t + δ_t − 2√(α_tδ_t) = (√α_t−√δ_t)². As V(C,C,A) = V(C,C,D) =: v, both roots are t|C|^{1/2} + v|C|^{−1/2} + O(1/t); let t → ∞. ∎

(AF2) *If C = −C is of class C²₊, g ∈ C² is even, V(C,C,g) = 0 and V(C,g,g) = 0, then g = 0.* Proof: (every even C² function is a difference of support functions: h_C + εg is one for small ε.) By (AF1) the form −V(C,·,·) is ≥ 0 on the space {V(C,C,φ) = 0}, so by Cauchy–Schwarz V(C,g,φ) = 0 for φ in it; also V(C,g,h_C) = 0. So ∫φ s(C,g)dx = 0 for all even φ ∈ C², where the density s(C,g)(x) is the mixed discriminant of D²h_C(x), D²g(x) on x^⊥, a continuous even function. So s(C,g) = 0. At each x choose coordinates in x^⊥ with D²h_C = Id: then tr D²g = 0, so det D²g ≤ 0 with equality only for D²g = 0. Hence s(g,g) ≤ 0, and ∫h_C s(g,g)dx = 3V(C,g,g) = 0 with h_C > 0 gives s(g,g) = 0, D²g = 0 on x^⊥ for all x; g is linear, and even, so g = 0. ∎

**0.8 Minimizing ellipsoids (d = 3).** (i) *For a body L with interior points, V(L,L,E) has exactly one minimizer E among the centred ellipsoids with |E| = |B|.* Write E = TB, T symmetric positive definite, det T = 1; V(L,L,E) = ⅓∫|Tx|dS_L(x). If e is a unit eigenvector of the largest eigenvalue ‖T‖, then |Tx| ≥ ‖T‖|x·e|, and ∫|x·e|dS_L ≥ δ_L > 0; so V → ∞ as ‖T‖ → ∞, and a minimum exists. If T₁ ≠ T₂ were two minimizers, T = ½(T₁+T₂) has ∫|Tx|dS_L ≤ the minimal value and det T > 1 (Minkowski's determinant inequality is strict as T₁, T₂ are not proportional), and T/(det T)^{1/3} would be better. (ii) *V(L,E,E) has a minimizer, |E| = |B|*: if rB ⊂ L, V(L,E,E) ≥ rV(B,E,E) ≥ r(|B|V(E,B,B))^{1/2} → ∞ as diam E → ∞. *It is unique if L = ΠM*: V(ΠM,E,E) = V(M,M,ΠE) by (0.3); use (i) for M and the bijection E ↦ ΠE.
(iii) Both minimizing values, divided by the powers of |L| in the definitions, are the functionals 𝔰, 𝔴; as (1−ε)L ⊂ L′ ⊂ (1+ε)L changes all mixed volumes by factors between (1−ε)³ and (1+ε)³, *𝔰, 𝔴, 𝔱 and P are continuous*. In 𝔱 a minimum exists as well, since both factors tend to ∞ as diam E → ∞ with |E| = |B|.

## 1. Lemma 9.1 — PROVED (level 1)

Let X_i = X(y_i), v_i = v(y_i) for y_1,…,y_d ∈ ∂K (up to the m-null set of poles). S_t is the measure of the vectors X + t·v·a, that is, for g homogeneous of degree 1, ∫g dS_t = ∫g(X+tva)dm. The vectors are integrable: ∫|X+tva|dm ≤ ∫|X|dm + |t||a|∫|v|dm < ∞. Let Z_t be the zonoid with the support function ½∫|x·(X+tva)|dm; Z_0 = ΠK by 0.4.

**Convexity.** By 0.5, |Z_t| = (1/d!)∫|det(X_1+tv_1a,…,X_d+tv_da)|dm^d. A determinant with two columns proportional to a vanishes, so

 det(X_1+tv_1a,…,X_d+tv_da) = D₀ + tD₁, D₀ = det(X_1,…,X_d), D₁ = Σ_i v_i det(X_1,…,a,…,X_d) (a in place i). (1.1)

For fixed (y_i), |D₀+tD₁| is a convex function of t; |D₀| ≤ ∏|X_i| and |D₁| ≤ Σ_i|v_i||a|∏_{j≠i}|X_j| are m^d-integrable. So φ(t) := |Z_t| = (1/d!)∫|D₀+tD₁|dm^d is finite and convex on ℝ.

**Derivative at 0.** D₀ ≠ 0 for m^d-almost all (y_i): the direction of X has a law that is absolutely continuous (0.4), so a.s. X_{i+1} is not in the span of X_1,…,X_i (i < d). The quotients (|D₀+tD₁|−|D₀|)/t are bounded by |D₁| and tend to sgn(D₀)D₁ where D₀ ≠ 0. By dominated convergence and by the symmetry in the indices,

 φ′(0) = (1/d!)∫sgn(D₀)D₁dm^d = ∫ v(y_1) G(X_1) dm(y_1), G(X_1) = (1/(d−1)!)∫ sgn det(X_1,X_2,…,X_d) · det(a,X_2,…,X_d) dm^{d−1}(y_2,…,y_d)

(Fubini is allowed, |v_1||a|∏_{j≥2}|X_j| is integrable). For fixed X_1 ≠ 0 again det(X_1,X_2,…,X_d) ≠ 0 almost surely, and dominated convergence with the bound |det(a,X_2,…,X_d)| shows that G(X_1) is the derivative at τ = 0 of

 (1/(d−1)!)∫|det(X_1+τa,X_2,…,X_d)|dm^{d−1} = h_{ΠZ_0}(X_1+τa) = h_{Π²K}(X_1+τa) = c·h_K(X_1+τa) (by (0.2)).

h_K is differentiable at X_1 and its gradient is the point y_1 of ∂K with the normal X_1 (0.2, 0.3). So G(X_1) = c·a(y_1), and φ′(0) = c∫v(y)a(y)dm(y). In particular va is m-integrable (|a(y)| ≤ h). ∎

*Remarks.* (1) Only this was used of the equation: Π²K = cK. For every K ∈ 𝒦_+^d the same proof gives φ′(0) = ∫v(y)·∂_a h_{Π²K}(X(y))dm(y). (2) φ is differentiable at 0 as a two-sided derivative.

## 2. Claim 7 — PROVED (level 1)

Let Π²K = cK, Π²K′ = c′K′ and h = h_K(a) = h_{K′}(a). Primes denote the objects of 0.3, 0.4 for K′.

**Step 1 (one shadow system joins ΠK and ΠK′).** h_{K′_s}(ω) = h_{K_s}(ω) + ω(τ(s)). By (0.1) for K and K′ the functions s ↦ ω(τ(s)) are C¹, so τ ∈ C¹ and

 X′(s,ω) = X(s,ω) + v(s,ω)a, v(s,ω) = −ω(τ′(s)). (2.1)

As S_{K′_s} = S_{K_s}, the measures dm′ and dm = dS_{K_s}(ω)ds on (−h,h)×S(H*) are equal. |v||a| ≤ |X|+|X′| is m-integrable. With Z_t and φ(t) = |Z_t| as in Lemma 9.1: Z_0 = ΠK, Z_1 = ΠK′, and since ∫ω dS_{K_s}(ω) = 0,

 φ′(0) = c∫v a dm = −c∫_{−h}^{h} s·(∫ω dS_{K_s}(ω))(τ′(s)) ds = 0.

Lemma 9.1 for K′ and the function −v describes the vectors X′−tva = X+(1−t)va, i.e. the function t ↦ φ(1−t); in the same way its derivative at t = 0 is −c′∫v a dm = 0, i.e. φ′(1) = 0. A convex function with φ′(0) = φ′(1) = 0 is constant on [0,1].

**Step 2 (signs).** By (1.1), 0 = ½φ(0)+½φ(1)−φ(½) = (1/d!)∫(½|D₀|+½|D₀+D₁|−|D₀+½D₁|)dm^d with an integrand ≥ 0. So it vanishes a.e., i.e. D₀·(D₀+D₁) ≥ 0 a.e., where D₀ = det(X_1,…,X_d) and D₀+D₁ = det(X′_1,…,X′_d). Both are continuous in the points (s_i,ω_i) (0.3), and m is positive on open sets; so

 det(X_1,…,X_d)·det(X′_1,…,X′_d) ≥ 0 for all (s_i,ω_i), i ≤ d. (2.2)

**Step 3 (the map of the normals).** By 0.3, for every ω the map Φ_ω : x(s,ω) ↦ x′(s,ω) is an increasing homeomorphism of ℝ, and Φ_ω(x) is continuous in (x,ω). Let ω_1,…,ω_d ∈ S(H*) span H* and let Σλ_iω_i = 0 with *all* λ_i ≠ 0. Then

 det((x_1,ω_1),…,(x_d,ω_d)) = C·Σλ_ix_i, C ≠ 0 independent of (x_i). (2.3)

Indeed the left side is linear in (x_i) ∈ ℝ^d; it is not identically 0 (for (x_i) = (1,0,…,0) it is ±det(ω_2,…,ω_d) ≠ 0); and it vanishes on the (d−1)-dimensional space {(ω_i(q))_i : q ∈ H}, because then all d forms vanish at e−q ≠ 0; this space is contained in, hence equal to, {Σλ_ix_i = 0}. By (2.2), (2.3): (Σλ_ix_i)(Σλ_iΦ_{ω_i}(x_i)) ≥ 0 for all (x_i) ∈ ℝ^d. If Σλ_ix_i = 0, replace x_1 by x_1±ε and let ε → 0. Hence

 Σλ_ix_i = 0 ⟹ Σλ_iΦ_{ω_i}(x_i) = 0. (2.4)

Here d ≥ 3 enters: with x_4 = … = x_d = 0, x_1 = u_1/λ_1, x_2 = u_2/λ_2, x_3 = −(u_1+u_2)/λ_3, (2.4) reads g_1(u_1)+g_2(u_2) = G(u_1+u_2) for all u_1,u_2 ∈ ℝ, with g_i(u) = λ_iΦ_{ω_i}(u/λ_i) and G continuous. Then G(u_1+u_2) = G(u_1)+G(u_2)−G(0), so G(u) = αu+G(0), and g_1, g_2 are affine with the same slope α. So Φ_{ω_i}(x) = αx+Φ_{ω_i}(0) for i = 1,2, with the same α.

**Step 4 (Φ is linear).** Two non-parallel ω, ω′ ∈ S(H*) occur as ω_1, ω_2 in such a system: complete them to a basis ω_1,…,ω_{d−1} of unit vectors and put ω_d = −(ω_1+…+ω_{d−1})/|ω_1+…+ω_{d−1}|. As dim H* ≥ 2, parallel ones can be compared through a third one. So α does not depend on ω: Φ_ω(x) = αx+β(ω), where β(ω) = Φ_ω(0) is continuous, and by (2.4) Σλ_iβ(ω_i) = 0 for all relations Σλ_iω_i = 0 as above. Extend β to H* by β(rω) = rβ(ω), r ≥ 0. Fix a basis ω_1,…,ω_{d−1} of unit vectors. For real r_i ≠ 0 and z = −Σ_{i<d}r_iω_i the relation with ω_d = z/|z|, λ_i = r_i, λ_d = |z| gives β(z) = −Σ_{i<d}r_iβ(ω_i). So β agrees with a linear function on a dense set, and everywhere by continuity: β(ω) = ω(b′) with some b′ ∈ H.

**Step 5 (conclusion).** (2.1) now says x(s,ω) − ω(τ′(s)) = αx(s,ω) + ω(b′), i.e.

 (1−α)x(s,ω) = ω(τ′(s)+b′) for all |s| < h, ω ∈ S(H*). (2.5)

Suppose α ≠ 1. Then ∂_sh_{K_s}(ω) = −x(s,ω) = ω(p(s)) with p continuous, so h_{K_s}(ω) = h_{K_0}(ω)+ω(∫_0^s p), i.e. every K_s, |s| < h, is a translate of K_0. This is impossible: K is strictly convex, so K∩{a = h} is one point and diam K_s → 0 as s → h. Hence α = 1 and τ′(s) = −b′ =: b for all s. Finally K_0 = −K_0 and K′_0 = K_0+τ(0) = −K′_0 give τ(0) = 0. So τ(s) = sb.

The shear T y = y+a(y)b maps q+se to (q+sb)+se, hence K∩{a = s} onto K′∩{a = s} for |s| < h; by closure TK = K′. ∎

*Remark.* The proof uses the two equations only through φ′(0) = φ′(1) = 0. For d = 2 the statement is false (all symmetric planar bodies are solutions); the step that fails is (2.4) ⟹ affine, with two variables only.

## 3. Claim 8 — PROVED (level 1; own proof, also for bodies of revolution)

Let K ∈ 𝒦_+^d be a solution, L := K_0 = −K_0, and K_s = ρ(s)L+τ(s) for |s| < h, ρ(s) > 0 (a negative factor may be replaced by its absolute value, because L = −L), ρ(0) = 1, τ(0) = 0.

**Step 1 (centres on a line).** Let R be the linear map with R = −id on H, Re = e. K′ = RK ∈ 𝒦_+^d is a solution, h_{K′}(a) = h, K′_s = −K_s = K_s−2τ(s). By Claim 7, −2τ(s) = sb. The shear y ↦ y+½a(y)b maps K to a solution with the sections K_s+½sb = ρ(s)L. So we may assume τ = 0:

 K = {q+se : |s| ≤ h, q ∈ ρ(s)L}, ρ even, concave, continuous on [−h,h], ρ(±h) = 0 (strict convexity).

**Step 2 (L is an ellipsoid).** For ω ∈ H*∖0 and ε ≥ 0: h_K(a+εω) = max_{|s|≤h}(s+ερ(s)h_L(ω)) = ψ(εh_L(ω)), ψ(r) := max_{|s|≤h}(s+rρ(s)), r ≥ 0, ψ(0) = h. As h_L(−ω) = h_L(ω), the function ε ↦ h_K(a+εω), ε ∈ ℝ, is even; it is C² near 0 (0.2). So h_K(a+εω) = h+½ε²Q(ω)+o(ε²) with Q(ω) = D²h_K(a)[ω,ω], a positive definite quadratic form on H* = a^⊥. Putting r = εh_L(ω) we get ψ(r) = h+½r²Q(ω)/h_L(ω)²+o(r²), r → 0+, for every ω. The left side does not depend on ω, so Q(ω) = q·h_L(ω)² with a constant q > 0, h_L = (Q/q)^{1/2}, and L is a centred ellipsoid. (This is Dupin's indicatrix at the pole.)

**Step 3 (reduction to one function).** Apply a linear map of H that maps L to the unit ball. Now K = {|q| ≤ ρ(s)} is a solution in 𝒦_+^d and a body of revolution. Put n = d−1 ≥ 2. Let E = {|q| ≤ ρ_E(s)}, ρ_E(s) = (1−s²/γ²)^{1/2}, |s| ≤ γ, where γ is chosen so that ∫_{−γ}^{γ}ρ_E^{n−1}ds = ∫_{−h}^{h}ρ^{n−1}ds =: Θ. E is a solution, Π²E = c_E E. By 0.3, ρ ∈ C¹(−h,h). We parametrize both bodies by θ ∈ (0,Θ): s = s(θ), s_E = s_E(θ) with

 ds/dθ = ρ^{−(n−1)}, ds_E/dθ = ρ_E^{−(n−1)}, s(0) = −h, s_E(0) = −γ, (3.1)

and write ρ(θ) = ρ(s(θ)), ρ_E(θ) = ρ_E(s_E(θ)). The section K_s is a ball of radius ρ, so dS_{K_s}ds = ρ^{n−1}dσ(ω)ds = dσ(ω)dθ, σ the surface measure of S^{n−1}; the same for E. The vectors are (x(θ),ω) for K and (x_E(θ),ω) for E, where

 x(θ) = −dρ/ds = −ρ^{n−1}dρ/dθ = −(1/n)(ρ^n)′(θ), x_E(θ) = −(1/n)(ρ_E^n)′(θ). (3.2)

So with the *same* measure dm = dθdσ on (0,Θ)×S^{n−1} the vectors (x,ω) generate ΠK and (x_E,ω) = (x,ω)+va, v = x_E−x, generate ΠE; v is m-integrable by 0.4.

**Step 4 (two tangent inequalities).** Let φ(t) = |Z_t|, Z_t generated by (x,ω)+tva; φ(0) = |ΠK| = c|K|, φ(1) = |ΠE| = c_E|E|. By Lemma 9.1 for (K,v), and for (E,−v) as in Claim 7,

 φ′(0) = c∫v s dm, φ′(1) = c_E∫v s_E dm. (3.3)

Put κ = σ(S^{n−1})/n. For u,w ∈ {ρ,ρ_E} with the corresponding heights s_w, s_w′ = w^{−(n−1)}, an integration by parts (u^n → 0 at both ends, s_w is bounded) gives

 I(u,w) := σ(S^{n−1})∫_0^Θ −(1/n)(u^n)′ s_w dθ = κ∫_0^Θ u^n w^{−(n−1)}dθ. (3.4)

In particular I(ρ,ρ) = κ∫ρ dθ = κ∫_{−h}^{h}ρ^n ds = |K|, I(ρ_E,ρ_E) = κ∫ρ_E dθ = |E|. By (3.2) ∫x s dm = |K|, ∫x_E s dm = I(ρ_E,ρ), ∫x s_E dm = I(ρ,ρ_E), ∫x_E s_E dm = |E|. Convexity, φ(1) ≥ φ(0)+φ′(0) and φ(0) ≥ φ(1)−φ′(1), gives

 c_E|E| ≥ c|K|+c(I(ρ_E,ρ)−|K|) = c·I(ρ_E,ρ), c|K| ≥ c_E|E|−c_E(|E|−I(ρ,ρ_E)) = c_E·I(ρ,ρ_E).

All quantities are positive; multiplying, |E||K| ≥ I(ρ_E,ρ)·I(ρ,ρ_E). (3.5)

**Step 5 (Hölder).** ∫ρ_E dθ = ∫(ρ_E^nρ^{−(n−1)})^{1/n}·ρ^{(n−1)/n}dθ ≤ (∫ρ_E^nρ^{−(n−1)}dθ)^{1/n}(∫ρ dθ)^{(n−1)/n}. Hence I(ρ_E,ρ) ≥ |E|^n|K|^{−(n−1)}, and in the same way I(ρ,ρ_E) ≥ |K|^n|E|^{−(n−1)}. The product of the right sides is |E||K|. So there is equality in (3.5) and in Hölder's inequality (n ≥ 2): ρ_E^nρ^{−(n−1)} = const·ρ, i.e. ρ_E(θ) = λρ(θ) on (0,Θ) with a constant λ > 0. By (3.1), ds_E/dθ = λ^{−(n−1)}ds/dθ; since ρ, ρ_E are even, s = s_E = 0 at θ = Θ/2; so s_E(θ) = λ^{−(n−1)}s(θ). Therefore the linear map q+se ↦ λq+λ^{−(n−1)}se maps K onto E, and K is an ellipsoid. ∎

**Bodies of revolution.** If K ∈ 𝒦_+^d is a solution and invariant under the rotations about the axis ℝe, then each section parallel to H = e^⊥ is an SO(d−1)-invariant convex body in a space of dimension d−1 ≥ 2, i.e. a ball centred on the axis. So Claim 8 applies. (This is also item (ix) of the sheet, with another proof.)

*Remark.* Steps 3–5 show more: for each fixed L two solutions in 𝒦_+^d with sections ρ(s)L and ρ̃(s)L are linear images of each other; only convexity of the volume along the shadow system and Hölder are used.

## 4. Corollary 7a — PROVED (level 1)

**(a)** Let gK_s = K_s+τ(s) for |s| < h. Then |det g| = 1, since |gK_s| = |K_s|. Let G₀(q+se) = gq+se. K′ = G₀K ∈ 𝒦_+^d is a solution (0.1), a∘G₀ = a gives h_{K′}(a) = h, and K′_s = gK_s = K_s+τ(s). By Claim 7, τ(s) = sb and K′ = TK with Ty = y+a(y)b. So G := T^{−1}G₀, G(q+se) = gq+s(e−b), satisfies GK = K, G|_H = g, and G is the identity on ℝ^d/H.

**(b)** Let all K_s be centrally symmetric, with centres z(s) ∈ H: −K_s = K_s−2z(s). By (a) with g = −id_H: −2z(s) = sb. So the centres of the sections K∩{a = s} are z(s)+se = s(e−½b), points of the line ℝp, p := e−½b. The map G_H := G of (a) is −id on H and G_H p = (e−b)+½b = p.

**(c)** Let d = 3 and let the assumption of (b) hold for infinitely many planes H. The group Γ = {G ∈ GL(3) : GK = K} is closed in GL(3), |det G| = 1 and ‖G‖ is bounded on Γ, so Γ is compact. H is the eigenspace of G_H for the eigenvalue −1; so different planes give different elements of Γ, and Γ is infinite. The ellipsoid of smallest volume that contains K is unique, hence Γ-invariant and centred; after a linear map (K remains a solution in 𝒦_+^3) it is B, and Γ ⊂ O(3). As Γ is infinite and compact, there are g_k ∈ Γ, g_k ≠ id, g_k → id. For large k, g_k is a rotation by an angle θ_k ≠ 0, θ_k → 0, about an axis u_k; pass to a subsequence with u_k → u (and θ_k > 0). For θ ∈ ℝ the powers g_k^{⌊θ/θ_k⌋} ∈ Γ converge to the rotation by θ about u. So Γ contains all rotations about u, K is a body of revolution, and by Claim 8 it is an ellipsoid. ∎

(In (c), "this holds" is read as "all sections parallel to H are centrally symmetric". For g = id_H the hypothesis of (a) is empty, and one reflection G can serve infinitely many H; so (c) cannot be stated for arbitrary g.)

## 5. Claim 10 — PROVED (level 1)

**Setting (how I read the statement).** Even functions only; a body L is identified with h_L|_{S²} ∈ C²_e(S²) (even C² functions). F is defined for L ∈ C²₊ near K and near N and is Fréchet differentiable at K and N in the norm of C²; α is an even function (its odd part does not contribute) such that the mixed volumes make sense: α ∈ C² or a difference of support functions. "Second variation of P at K" is the quadratic form of the second derivative of t ↦ P(K+tg); its kernel is the kernel of the polar bilinear form on C²_e.

*Smoothness.* K and N are C^∞: let C be the cosine transform, Cf(u) = ½∫|u·x|f(x)dx; then h_N = Cf_K, ch_K = Cf_N, f_N = det D²h_N, f_K = det D²h_K on the tangent planes. C maps the Sobolev space H^s_e(S²) to H^{s+5/2}_e and continuous functions to C² (0.2). H^s∩L^∞ is an algebra for s ≥ 0. So f_K ∈ H^s∩L^∞ gives D²h_N ∈ H^{s+1/2}∩L^∞, f_N ∈ H^{s+1/2}∩L^∞, and in the same way f_K ∈ H^{s+1}∩L^∞. Iterate. (Used only in Step 4.)

**Step 1.** F(N) = F(ΠK) ≥ F(K), and F(K) = F(cK) = F(ΠN) ≥ F(N). So F(N) = F(K).

**Step 2 (equation for α).** Let g ∈ C²_e, K_t = K+tg (|t| small, K_t ∈ C²₊). ΠK_t = N+2tΠ(K,g)+t²Π(g,g), where Π(K,g) = C s(K,g) ∈ C², because the density s(K,g) is continuous; so this is a differentiable curve in C²_e. The function F(ΠK_t)−F(K_t) is ≥ 0 and vanishes at t = 0, so its derivative there is 0:

 DF(N)[2Π(K,g)] = DF(K)[g]. (5.1)

The same with N+tk, k ∈ C²_e, and Π(N+tk) = cK+2tΠ(N,k)+t²Π(k,k), using F(ΠN) = F(N): DF(cK)[2Π(N,k)] = DF(N)[k]; and DF(cK) = c^{−1}DF(K) as F(cL) = F(L). Take k = 2Π(K,g) and insert (5.1): DF(K)[g] = (4/c)DF(K)[Π(N,Π(K,g))], i.e. V(K,g,α) = (4/c)V(K,α,Π(N,Π(K,g))). By (0.3) (with the pairs (K,α) and (N,Π(K,g))):

 V(K,g,α) = (4/c)·V(N,Π(K,g),Π(K,α)) for all g ∈ C²_e. (5.2)

F((1+t)K) = F(K) gives DF(K)[h_K] = 0, i.e. V(K,K,α) = 0. (5.3)

**Step 3 (second variation of P).** By (0.3), V(N,N,Π(K,g)) = V(K,g,ΠN) = cV(K,K,g) and V(N,N,Π(g,g)) = cV(K,g,g). With x = V(K,K,g)/|K|, y = V(K,g,g)/|K|, z = V(N,Π(K,g),Π(K,g))/(c|K|) and |N| = c|K|:

 |ΠK_t|/|N| = 1+6tx+t²(3y+12z)+O(t³), |K_t|/|K| = 1+3tx+3t²y+O(t³),
 log P(K_t)−log P(K) = 6tx+t²(3y+12z−18x²) − 2(3tx+3t²y−(9/2)t²x²)+O(t³) = t²(12z−3y−9x²)+O(t³). (5.4)

So K is a critical point of P, and the second variation is 2P(K)𝒬(g,g) with

 𝒬(g,g′) = (12/(c|K|))V(N,Π(K,g),Π(K,g′)) − (3/|K|)V(K,g,g′) − (9/|K|²)V(K,K,g)V(K,K,g′).

For g′ = α the first two terms cancel by (5.2), and the third is 0 by (5.3): 𝒬(g,α) = 0 for all g. So α is in the kernel.

**Step 4.** Suppose that the kernel consists of directions of the orbit, α = d/dt|_{t=0} h_{exp(tA)K}, A a 3×3 matrix; α(u) = ∇h_K(u)·A^Tu ∈ C^∞. By invariance of F, 0 = d/dt F(exp(tA)K) = DF(K)[α] = V(K,α,α). With (5.3) and (AF2) for C = K: α = 0. So DF(K) = 0. ∎

*Check at the ball* (K = B): C has the eigenvalues π, π/4, −π/24 on the degrees 0, 2, 4, and s(B,g) = ½(Δ+2)g has −2, −9 on the degrees 2, 4. So (4/c)V(N,Π(B,g),Π(B,g)) = μ_l²V(B,g,g) with μ₂² = 1, μ₄² = 9/16 (and μ_l² < 1 for all even l ≥ 4, first part, Claim 2). V(B,g,g) ≠ 0 for even l ≥ 2; for constants g the three terms give 12−3−9 = 0. So the kernel of 𝒬 is the sum of the spaces of degree 0 and 2, exactly the directions of GL(3)B, as it should be.

## 6. Claim 1 — PROVED (level 1)

Minima exist by 0.8; bodies are symmetric with interior points. Let E be a centred ellipsoid and E* = ΠE; E ↦ E* is a bijection of the centred ellipsoids and |E*| = P(B)|E|². By (0.3), V(ΠL,E,E) = V(L,L,ΠE) = V(L,L,E*). With |ΠL| = P(L)|L|² and |E|^{2/3} = (|E*|/P(B))^{1/3}:

 V(ΠL,E,E)/(|ΠL|^{1/3}|E|^{2/3}) = (P(B)/P(L))^{1/3}·V(L,L,E*)/(|L|^{2/3}|E*|^{1/3}).

The minimum over E on the left is 𝔴(ΠL), on the right (P(B)/P(L))^{1/3}𝔰(L). This is 𝔴(ΠL)³ = 𝔰(L)³P(B)/P(L).

Let K be a solution, N = ΠK. By (0.3): V(N,N,E*) = V(E,E,ΠN) = cV(K,E,E), and V(N,E*,E*) = V(K,K,ΠE*) = V(K,K,Π²E) = c_E V(K,K,E); |N| = c|K|, |E*| = |ΠE| = c_E|E|. So

 V(N,N,E*)V(N,E*,E*)/(|N||E*|) = V(K,E,E)V(K,K,E)/(|K||E|).

Take the minimum over E: 𝔱(ΠK) = 𝔱(K). ∎ (For solutions no density is needed here.)

## 7. Claim 2 — PROVED (level 1)

Let 𝒵 be the class of projection bodies L ∈ 𝒦_+^3. If L ∈ 𝒵, then ΠL ∈ 𝒵 (0.2). If K ∈ 𝒦_+^3 is a solution, then K ∈ 𝒵, because K = c^{−1}Π(ΠK) = Π(c^{−1/2}ΠK), and ΠK ∈ 𝒵. The minimizer E in (N) is unique by 0.8. 𝔰, 𝔴, 𝔱 are invariant under dilations.

**P(ΠL) ≤ P(L)** (known, Schneider): |ΠL| = V(L,L,Π²L) ≥ |L|^{2/3}|Π²L|^{1/3} by (0.3) and Minkowski's inequality; so |Π²L|/|ΠL|² ≤ |ΠL|/|L|².

**(W) for all L ∈ 𝒵 implies (S) for all L ∈ 𝒵.** Let L ∈ 𝒵. (W) for ΠL ∈ 𝒵 is 𝔴(Π²L) ≤ 𝔴(ΠL). By Claim 1 for ΠL and for L this says 𝔰(ΠL)³/P(ΠL) ≤ 𝔰(L)³/P(L). Hence 𝔰(ΠL)³ ≤ 𝔰(L)³·P(ΠL)/P(L) ≤ 𝔰(L)³. ∎

**Solutions give equality.** Let K ∈ 𝒦_+^3 be a solution, Π²K = cK, |ΠK| = c|K|.
(N) for L = K: V(K,E,Π²K)·|K| = cV(K,K,E)|K| = V(K,K,E)·|ΠK|, an equality (for every E).
(S), (W), (T): let 𝔣 be one of 𝔰, 𝔴, 𝔱 and suppose 𝔣(ΠL) ≤ 𝔣(L) for all L ∈ 𝒵. For L = K and L = ΠK: 𝔣(K) = 𝔣(cK) = 𝔣(Π(ΠK)) ≤ 𝔣(ΠK) ≤ 𝔣(K). So 𝔣(ΠK) = 𝔣(K), equality for L = K. (For 𝔱 this is also Claim 1, without the assumption (T).)

So, if one of the four inequalities holds for all L ∈ 𝒵 with equality only for ellipsoids, then every solution K ∈ 𝒦_+^3 is an ellipsoid. ∎

## 8. Claim 4 — PROVED (level 1)

Let L = −L ⊂ ℝ³ be a convex body with interior points, u ∈ ℝ³. By (0.2) for d = 3 and Z = ΠL (generated by the vectors x with respect to S_L):

 h_{Π²L}(u) = ½∬|det(u,n,m)|dS_L(n)dS_L(m) = ∫_{S²}(½∫|(u×n)·m|dS_L(m))dS_L(n) = ∫_{S²}h_{ΠL}(u×n)dS_L(n). (8.1)

**The inner term.** Fix n ∈ S² with u×n ≠ 0; let w ∈ n^⊥ be the unit vector with u = (u·n)n+|u×n|w. The plane span(u,n) = span(n,w) is orthogonal to u×n; so h_{ΠL}(u×n) = |u×n|·|Q|, where Q is the orthogonal projection of L to this plane. For |t| ≤ h_L(n), Q∩{x·n = t} is the projection of L∩{x·n = t} = tn+L_n(t) to the line tn+ℝw, a segment of length h_{L_n(t)}(w)+h_{L_n(t)}(−w). Since L_n(t) ⊂ n^⊥, |u×n|h_{L_n(t)}(±w) = h_{L_n(t)}(±u). By Fubini

 h_{ΠL}(u×n) = ∫_{−h_L(n)}^{h_L(n)}(h_{L_n(t)}(u)+h_{L_n(t)}(−u))dt = 2∫_{−h_L(n)}^{h_L(n)}h_{L_n(t)}(u)dt; (8.2)

the last step uses L_n(−t) = −L_n(t), i.e. h_{L_n(t)}(−u) = h_{L_n(−t)}(u). If u×n = 0, both sides of (8.2) are 0. (The function (n,t) ↦ h_{L_n(t)}(u) = max{u·y−t(u·n) : y ∈ L, y·n = t} is bounded and upper semicontinuous, hence Borel; so all integrals exist.) Inserting (8.2) in (8.1):

 h_{Π²L}(u) = 2∫_{S²}∫_{−h_L(n)}^{h_L(n)}h_{L_n(t)}(u)dt dS_L(n),

which is the formula Π²L = 2∫∫L_n(t)dt dS_L(n) for Minkowski integrals.

**The mean of the sections.** Let K be a symmetric body, dV̄_K(n) = h_K(n)dS_K(n)/(3|K|), s uniform on [−1,1], independent of n. The section K∩{x·n = sh_K(n)} = sh_K(n)n+K_n(sh_K(n)) has the support function sh_K(n)(n·u)+h_{K_n(sh_K(n))}(u). The mean of the first term is 0 (s has mean 0). With t = sh_K(n) the Minkowski mean 𝓜 has the support function

 h_𝓜(u) = ∫(1/(2h_K(n)))∫_{−h_K(n)}^{h_K(n)}h_{K_n(t)}(u)dt·h_K(n)dS_K(n)/(3|K|) = (1/(6|K|))∬h_{K_n(t)}(u)dt dS_K(n) = h_{Π²K}(u)/(12|K|).

So 𝓜 = Π²K/(12|K|). 𝓜 and K are symmetric about 0; so 𝓜 is homothetic to K iff Π²K = c′K for some c′ > 0, i.e. iff K is a solution. Then c′ = c = |ΠK|/|K| = P(K)|K| (first part, 4.1, valid for every solution: |ΠK| = V(K,K,Π²K) = c|K|), and 𝓜 = (P(K)/12)K. ∎

*Check:* K = B: P(B)/12 = π²/16 = E(1−s²)^{1/2}·E(1−z²)^{1/2} = (π/4)², s, z uniform on [−1,1].

## 9. Claim 5 — PROVED (level 1)

**(a)** Let x, n ∈ S², x ≠ ±n. The map y ↦ (x·y,n·y) is the orthogonal projection to the plane span(x,n) followed by a linear isomorphism of this plane to ℝ² with |determinant| = |x×n|. So the image of K has the area |x×n|·|K|(x×n)^⊥| = h_{ΠK}(x×n); for x = ±n the image is a segment, and h_{ΠK}(0) = 0. Hence for all x, n

 a(x,n) = h_{ΠK}(x×n)/(h_K(x)h_K(n)), (9.1)

a continuous symmetric function with a(x,x) = 0. With dV̄_K = h_K dS_K/(3|K|) and (8.1):

 E_{n~V̄_K}a(x,n) = (1/(3|K|h_K(x)))∫h_{ΠK}(x×n)dS_K(n) = h_{Π²K}(x)/(3|K|h_K(x)).

Taking the mean over x: E a = (1/(9|K|²))∫h_{Π²K}dS_K = 3V(K,K,Π²K)/(9|K|²) = |ΠK|/(3|K|²) = P(K)/3.

**(b)** Let K be a solution, N = ΠK, P = P(K); here c = P|K|. By (a), E_{n~V̄_K}a(x,n) = c/(3|K|) = P/3 for *every* x; so k = 1−(3/P)a is continuous and symmetric, k(x,x) = 1, E_{n~V̄_K}k(x,n) = 0 for every x.

*Claim: ∬a dμdμ ≤ 0 for every finite signed measure μ on S² with μ(S²) = 0.* (9.2)
Put dν = dμ/h_K and g(u) = ½∫|u·x|dν(x) = h_{Z₊}−h_{Z₋}, Z_± the zonoids generated by the positive and the negative part of ν. N is generated by S_K. By (9.1) and 0.5 (extended multilinearly)

 ∬a dμdμ = ∬h_N(x×n)dν(x)dν(n) = ½∭|det(x,n,m)|dν(x)dν(n)dS_K(m) = 3V(N,g,g).

Because K is a solution, h_K = c^{−1}h_{ΠN}, so 0 = μ(S²) = ∫h_K dν = c^{−1}∬½|x·y|dS_N(y)dν(x) = c^{−1}∫g dS_N = (3/c)V(N,N,g). By (AF1) for C = N: V(N,g,g) ≤ 0. This is (9.2).

*k is positive definite* (in the usual sense: all sums Σξ_iξ_jk(x_i,x_j) are ≥ 0). For a finite signed measure μ put μ₀ = μ−μ(S²)V̄_K. Since ∫k(x,n)dV̄_K(n) = 0 for every x, ∬k dμdμ = ∬k dμ₀dμ₀ = μ₀(S²)²−(3/P)∬a dμ₀dμ₀ = −(3/P)∬a dμ₀dμ₀ ≥ 0.

*Maximum.* For a probability measure m: ∬a dm dm = (P/3)(1−∬k dm dm) ≤ P/3, with equality for m = V̄_K. ∎

*Remarks.* No density was used. k is not strictly positive definite, since ∬k dV̄_K dV̄_K = 0.

## 10. Claim 6 — PROVED (level 1)

Mixed volumes are translation invariant; so let E be centred, |E| = |K|. Put N = ΠK, x = V(K,E,E)/|K| > 0, y = V(K,K,E)/|K| > 0, c = P(K)|K|, c_E = P(B)|E| = P(B)|K|; so c/c_E = ρ³. By (0.3)

 V(N,N,ΠE) = V(E,E,ΠN) = c|K|x, V(N,ΠE,ΠE) = V(K,K,Π²E) = c_E|K|y, |ΠE| = c_E|E| = c_E|K|.

Minkowski's quadratic inequality (Alexandrov–Fenchel) for the pair (N,ΠE), V(N,ΠE,ΠE)² ≥ |ΠE|·V(N,N,ΠE), is c_E²|K|²y² ≥ c_E|K|·c|K|x, i.e. **y² ≥ ρ³x**. For the pair (K,E), V(K,E,E)² ≥ |E|·V(K,K,E) is **x² ≥ y**. So x⁴ ≥ y² ≥ ρ³x, hence x ≥ ρ; and y² ≥ ρ³x ≥ ρ⁴, hence y ≥ ρ². ∎

## 11. Claim 3 — PROVED (level 1; conditional on (W), as in the statement)

Let N = ΠK, ΠN = cK. C denotes the cosine transform, Cf(u) = ½∫|u·x|f(x)dx; h_N = Cf_K, h_K = c^{−1}Cf_N. K = Π(c^{−1/2}N) is a projection body, so the minimizers E₁ of V(K,E,E) and E₂ of V(K,K,E), |E| = |B|, are unique (0.8).

**Step 1.** (W) holds for all zonoids L with interior points: L is a limit of zonotopes L_j, ΠL_j → ΠL, and 𝔴 is continuous (0.8).

**Step 2.** For zonoids L put G(L) := 3log𝔴(L)−3log𝔴(ΠL) ≥ 0. By Claim 1, G(L) = 3log𝔴(L)−3log𝔰(L)+log P(L)−log P(B). K and N are zonoids, so 𝔴(K) = 𝔴(ΠN) ≤ 𝔴(N) = 𝔴(ΠK) ≤ 𝔴(K); hence G(K) = 0.

**Step 3 (variation).** Let ψ ∈ C(S²) be even, g = Cψ ∈ C², K_t = K+tg. As h_{K_t} = C(c^{−1}f_N+tψ) and f_N > 0, K_t is a zonoid with interior points for small |t|; so G(K_t) ≥ 0. We need an upper bound of G(K_t).

*(i)* 3log𝔴(K_t) ≤ 3log V(K_t,E₁,E₁)−log|K_t|−2log|B|, with equality for t = 0.

*(ii)* Let E_t, |E_t| = |B|, minimize V(K_t,K_t,E). Then E_t → E₂ as t → 0: with ε → 0, (1−ε)²V(K,K,E_t) ≤ V(K_t,K_t,E_t) ≤ V(K_t,K_t,E₂) → V(K,K,E₂); so the E_t stay in a compact set (0.8), and every limit point is a minimizer for K, hence E₂. Therefore

 V(K_t,K_t,E_t) = V(K,K,E_t)+2tV(K,g,E_t)+t²V(g,g,E_t) ≥ V(K,K,E₂)+2tV(K,g,E₂)+o(t),

and 3log𝔰(K_t) ≥ 3log(V(K,K,E₂)+2tV(K,g,E₂))−2log|K_t|−log|B|+o(t), with equality for t = 0.

*(iii)* log P(K_t) = log P(K)+O(t²) by (5.4).

So 0 ≤ G(K_t) ≤ A(t)+o(t), where A(t) = 3log V(K_t,E₁,E₁)−3log(V(K,K,E₂)+2tV(K,g,E₂))+log|K_t|+const is differentiable and A(0) = G(K) = 0. As t may have both signs, A′(0) = 0:

 3V(g,E₁,E₁)/V(K,E₁,E₁) − 6V(K,g,E₂)/V(K,K,E₂) + 3V(K,K,g)/|K| = 0. (11.1)

**Step 4 (the equation).** Multiply (11.1) by |K| and write the mixed volumes as ⅓∫g dS(·,·): ∫gχ dx = 0 with

 χ = f_K − 2a·s(K,E₂) + b·f_{E₁}, a = |K|/V(K,K,E₂), b = |K|/V(K,E₁,E₁),

a continuous even function. This holds for all g = Cψ; so ∫ψ·Cχ dx = ∫(Cψ)χ dx = 0 for all even ψ ∈ C(S²), hence Cχ = 0, and χ = 0, because C is injective on even functions (Aleksandrov). This is f_K = 2a·s(K,E₂)−b·f_{E₁}.

**Step 5 (E₁ = E₂ implies ellipsoid).** Let E₁ = E₂ = SB, det S = 1, and T = S^{−1}. TK is a solution in 𝒦_+^3, mixed volumes are invariant under T, and B is the minimizer in both problems for TK. So, applying Step 4 to TK, we may assume E₁ = E₂ = B. Then f_B = 1, f_K = r₁r₂ and s(K,B) = ½(r₁+r₂), where r₁(x) ≤ r₂(x) are the eigenvalues of D²h_K(x) on x^⊥ (from det(D²h_K+tId) = f_K+2t·s(K,B)+t²). The equation is r₁r₂ = a(r₁+r₂)−b, that is

 (r₁(x)−a)(r₂(x)−a) = a²−b for all x ∈ S², a = |K|/V(K,K,B), b = |K|/V(K,B,B). (11.2)

Minkowski's quadratic inequality V(K,K,B)² ≥ |K|V(K,B,B) says a² ≤ b.

*Case a² < b.* By (11.2) r₁(x) < a < r₂(x) for every x. So the two eigenvalues of D²h_K(x) on the tangent plane x^⊥ are different everywhere, and the eigenline of r₂(x) is a continuous field of tangent lines on S². As S² is simply connected, the field can be oriented and gives a continuous unit tangent vector field on S². This is impossible (hairy ball theorem).

*Case a² = b.* Put λ = V(K,K,B)/|K| and g = h_B−λh_K, an even C² function. V(K,K,g) = V(K,K,B)−λ|K| = 0 and V(K,g,g) = V(K,B,B)−2λV(K,K,B)+λ²|K| = V(K,B,B)−V(K,K,B)²/|K| = 0. By (AF2), g = 0, so K = λ^{−1}B is a ball. ∎

*Remarks.* (1) In Step 5 only the equation (11.2) with these a, b is used, not the minimality. (2) The hypothesis (W) is used only for zonoids near K and for N = ΠK. (3) I do not know whether (W) is true; see the note at the end.

## 12. Notes

**Order of the proofs, no circle.** Lemma 9.1 → Claim 7 → Claim 8 (uses Lemma 9.1 and Claim 7) → Corollary 7a ((a), (b) from Claim 7, (c) also from Claim 8). Claims 10, 1, 2, 4, 5, 6, 3 use only Section 0; Claim 2 uses Claim 1; Claim 5 uses (8.1); Claim 3 uses Claim 1 and (5.4).

**Main ideas.** Lemma 9.1: a determinant is affine along a shadow system. Claim 7: the derivative of the volume vanishes at both ends, so all signs of determinants are preserved, and the map of normals is projective (Pexider's equation; d ≥ 3). Claim 8: Dupin's indicatrix at the pole gives an ellipsoid; then two tangent inequalities and Hölder. Claim 10: the equation of α is the kernel equation. Claims 1, 2, 6: V(ΠL,E,E) = V(L,L,ΠE) and Minkowski's quadratic inequality for (ΠK,ΠE). Claim 5: signed measures of mass 0 are mixed volumes V(N,g,g) with V(N,N,g) = 0. Claim 3: first variation at a point of equality; then (r₁−a)(r₂−a) = a²−b ≤ 0 and the hairy ball theorem.

**Quoted facts.** First part, 4.1 (regularity of ΠM, transformation rules, c = |ΠK|/|K|); the volume formula for zonoids; Alexandrov–Fenchel and Minkowski's inequality; uniqueness of the smallest circumscribed ellipsoid; injectivity of the cosine transform on even functions and its order 5/2 on S² (only for the smoothness in Claim 10, Step 4); H^s∩L^∞ is an algebra; hairy ball theorem.

**Readings of the statements that I fixed.** Claim 10: even functions, C² norm (see the setting there). Corollary 7a, last sentence: "this" = central symmetry of all sections parallel to H. Claim 5(b): "positive definite" in the non-strict sense (k has V̄_K in its kernel, so strict positivity is impossible). Claims 4, 5, 6 and the second half of Claim 1 are proved for all solutions, without a density.

**Two sharper statements that the proofs give.** (1) In Claim 6, if K ∈ 𝒦_+^3 and one of the two inequalities is an equality, then x = ρ, y = ρ² and x² = y, so V(K,E,E)² = |E|V(K,K,E); (AF2) with C = E, g = h_K−λh_E, λ = V(E,E,K)/|E|, gives K = λE. So for solutions in 𝒦_+^3 that are not ellipsoids both inequalities are strict for every E. (2) Step 5 of Claim 3 shows without any hypothesis on Π: a symmetric body K of class C²₊ with f_K = 2a·s(K,B)−b, a = |K|/V(K,K,B), b = |K|/V(K,B,B), is a ball.

**Is the hypothesis (W) of Claim 3 plausible?** [numerical only] For 36,600 random zonotopes in ℝ³ with 4–8 generators (generic, flat, with very different lengths, close to a cube) the ratio 𝔴(ΠL)³/𝔴(L)³ = 𝔰(L)³P(B)/(P(L)𝔴(L)³) was between 0.911 and 0.999999, the largest values close to prisms (there it is 1). No violation. At the cube Q = [−1,1]³ (E₁ = E₂ = B, a = 1, b = 4/π) the left side of (11.1), for g(u) = |u·w|, |w| = 1, is equal to 1−Σ_i(1−w_i²)^{1/2}+|w|₁; this is ≥ 0 and vanishes for w in the coordinate planes, where Q+tg stays a prism. This agrees with (W) and is a check of (11.1).

