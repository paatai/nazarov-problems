Curated by Paata Ivanisvili

# Blind reconstruction A: convex bodies with the symmetry of Cartan's cubic (N110)

Source: `blind_statements_A.md` (md5 96c0b527cb5c339f0e4314ed1badb75f). Started 12:03 PT, first version 12:18 PT, final version 12:54 PT, 22 December 2026. Level 1: only the statements file and the rules were read; the hints file was not opened.

## Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| 1 (V_φ constant ⇒ φ = 0) | VALID | complete proof, all four m (Section 5); the constants in Proposition 5.1 are computed exactly by a small program |
| 2 (ℓ_m(P_K - A_K) = 0 and the two formulas) | VALID | complete proof (Sections 2-4) |
| 3 (local uniqueness) | VALID, in a stronger form | complete proof (Section 6). It is enough that P_K - M_K is constant, and for m = 1, 2 closeness in C² is enough |
| 4 (cohomogeneity one) | VALID | complete proof (Section 7), with the classification theorems of Münzner and Cartan and Aleksandrov's theorem quoted |

Questions: (b) for m = 2 closeness can be omitted (part 3, `blind_reconstruction_A3.md`); for m = 1, 4, 8 not decided (Section 8). (c) I found no source (Section 9).

## 0. Conventions

n = d-1 = 3m+1. σ is the surface measure on S^n, E is the mean value over S^n, κ_n the volume of the unit ball of R^n, ω = nκ_n the area of S^{n-1}. For an invariant function w on S^n I write w(s), s = F(u). For an even function w(s) = Σ_k w_{2k}s^{2k} + (remainder) near 0 the definition of ℓ_m reads

(0.1) ℓ_m(w) = Σ_{k=0}^{m/2} g_k w_{2k}, g_k = (-m/2)_k/(1/2)_k for m = 2, 4, 8; ℓ_1(w) = w(0) - ∫_0^1 (w(s)-w(0))s^{-2}ds.

So g = (1,-2), (1,-4,8/3), (1,-8,16,-64/5,128/35), and ℓ_m(1) = 1.

## 1. Algebra

Let 𝔽 = ℝ, ℂ, ℍ, 𝕆, and let J be the space of Hermitian 3×3 matrices with the product x∘y = (xy+yx)/2, the unit e and ⟨x,y⟩ = tr(x∘y); dim J = 3m+3. ℝ^d = J_0 = {tr x = 0} = e^⊥. G acts by automorphisms of J. Standard facts (J is a Euclidean Jordan algebra, see Faraut-Korányi, *Analysis on Symmetric Cones*, Ch. II-V; for 𝕆 it is the Albert algebra):

(J1) every x ∈ J is G-conjugate to a real diagonal matrix diag(λ_1,λ_2,λ_3), λ_1 ≥ λ_2 ≥ λ_3; the λ_i are continuous on J, and permutations of the diagonal entries are induced by elements of G;
(J2) ⟨x∘y,z⟩ = ⟨y,x∘z⟩; det x = λ_1λ_2λ_3 is a cubic polynomial with ∇det(x) = x^# = x² - (tr x)x + ½((tr x)² - tr x²)e and x∘x^# = (det x)e; on J_0, tr x³ = 3 det x, so F = 3√6 det;
(J3) L_a y = a∘y acts for a diagonal matrix a as a_i on the entry (i,i) and as (a_i+a_j)/2 on the space J_ij ≅ 𝔽 of the entries (i,j); so tr L_a = (m+1) tr a for all a ∈ J;
(J4) the tangent space of the orbit Gy of a diagonal y is the sum of the J_ij with y_i ≠ y_j.

Let Σ ⊂ J_0 be the plane of traceless diagonal matrices. Call x ∈ J_0 *regular* if its eigenvalues are distinct; then x lies in exactly one plane Σ_x = gΣ, and by (J4) Σ_x is the normal space of the orbit Gx. The set Z = {λ_1 = λ_2 or λ_2 = λ_3} of the other points is the cone over the two orbits {F = ±1}, which have dimension 2m; so Z has codimension m+1 ≥ 2 in ℝ^d.

(1.1) On the unit circle of Σ, F = cos 3ψ, and the orbit through the angle ψ has a volume proportional to Π|λ_i-λ_j|^m, i.e. to |sin 3ψ|^m. So E w = c∫_{-1}^1 w(s)(1-s²)^{(m-1)/2}ds for invariant w.
(1.2) If φ is invariant and differentiable at a regular v ∈ S^n, then ∇φ(v) ∈ Σ_v (it is orthogonal to the orbit).
(1.3) *Let K be an invariant convex body with C¹ boundary, x = g·diag(λ) ∈ ∂K with λ_1 > λ_2 > λ_3. Then the outer normal is ν(x) = g·diag(μ) with μ_1 ≥ μ_2 ≥ μ_3.* Proof: Gx ⊂ ∂K, so ν(x) ⊥ T_x(Gx) and ν(x) ∈ Σ_x. Let x' arise from x by exchanging λ_i and λ_j, i < j. Then x' ∈ K, and 0 ≤ ⟨ν(x),x-x'⟩ = (μ_i-μ_j)(λ_i-λ_j). ∎

G has no fixed vector ≠ 0 in J_0, so the centroid of an invariant body is 0 and 0 is an interior point.

## 2. The spectral width

Let W(x) = λ_1(x) - λ_3(x), x ∈ ℝ^d = J_0. W is even, convex, homogeneous of degree 1, and *linear on each chamber* {g·diag(λ): λ_1 > λ_2 > λ_3}∩gΣ. For even f let Cf(u) = ∫_{S^n}|⟨u,v⟩|f(v)dσ(v).

Let S_1 = -(d/dδ)² log|δ| (the finite part of δ^{-2}) and S_m = (d/dδ)^m δ_0 (derivative of the Dirac measure) for m = 2, 4, 8. These distributions on ℝ are even and homogeneous of degree -(m+1).

**Lemma 2.1.** An even distribution S on (-ε,ε) with δS' = -(m+1)S is a multiple of S_m.
*Proof.* Put q = m+1. For δ ≠ 0, S = c|δ|^{-q}. If m = 1, then S - cS_1 has the support {0} and satisfies the same equation. On Σc_jδ_0^{(j)} the operator δ∂ + q acts by δ_0^{(j)} ↦ (q-1-j)δ_0^{(j)}, so S - cS_1 is a multiple of δ_0', which is odd; so it is 0. If m is even, then q is odd. Let T = (d/dδ)(sgn δ·log|δ|); it equals |δ|^{-1} for δ ≠ 0, and (δ∂+1)T = ∂(δT) = ∂ sgn δ = 2δ_0. So R = ∂^{q-1}T/(q-1)! equals |δ|^{-q} for δ ≠ 0, and (δ∂+q)R = ∂^{q-1}(δ∂+1)T/(q-1)! = 2δ_0^{(q-1)}/(q-1)!. Since S - cR has the support {0}, and the image of δ∂+q on such distributions does not contain δ_0^{(q-1)}, c = 0. So S has the support {0}, and it is a multiple of δ_0^{(q-1)} = S_m. ∎

**Lemma 2.2.** Let S_m(F) be the pull-back of S_m under F: S^n → ℝ (dF ≠ 0 on {F = 0}; away from this set S_m(F) is |F|^{-2} for m = 1 and 0 for even m). For even invariant w ∈ C^∞(S^n), ⟨S_m(F),w⟩ = b_m ℓ_m(w) with b_m ≠ 0.
*Proof.* By (1.1) the pairing is c⟨S_m, w(s)(1-s²)^{(m-1)/2}1_{[-1,1]}⟩. For m = 1 this is c[∫_{-1}^1(w(s)-w(0))s^{-2}ds - 2w(0)] = -2cℓ_1(w). For even m it is c times the m-th derivative of w(s)(1-s²)^{(m-1)/2} at 0, i.e. c·m!Σ_k w_{2k}(-1)^{m/2-k}binom((m-1)/2, m/2-k), and binom((m-1)/2, m/2-k)(-1)^k/binom((m-1)/2, m/2) = g_k. ∎

**Proposition 2.3.** There is a constant κ ≠ 0 with W = C(Θ) on S^n, Θ = κS_m(F). Hence for all even f ∈ C^∞(S^n)

(2.1) ∫_{S^n} W f dσ = ⟨Θ, Cf⟩.

*Proof.* *Step 1.* On J let θ(x) = 1 if λ_1(x) > 0 > λ_3(x), and θ(x) = 0 otherwise; let θ^ be the Fourier transform of this bounded function. For a ∈ J let x_t = exp(tL_a)x. By (J2) (d/dt)det x_t = ⟨x_t^#, a∘x_t⟩ = ⟨x_t∘x_t^#, a⟩ = (tr a)det x_t. So if det x ≠ 0, then det x_t ≠ 0 for all t, no eigenvalue passes through 0, and θ(x_t) = θ(x). So θ∘exp(tL_a) = θ almost everywhere, and also θ∘g = θ for g ∈ G. For the Fourier transform this means, as L_a is symmetric with the trace (m+1)tr a,

(2.2) (a∘y)·∇θ^ = -(m+1)(tr a)θ^ for all a ∈ J, and θ^ is G-invariant.

*Step 2. In a neighbourhood of J_0∖{0} in J, θ^ = c S_m(det y).* Let y_0 ∈ J_0∖{0}; we may assume that y_0 is diagonal. The vectors a∘y_0 with tr a = 0 and the tangent vectors of Gy_0 span the kernel of d det(y_0): For i ≠ j the numbers y_i+y_j and y_i-y_j are not both 0 (otherwise y_i = y_j = 0 and then y_0 = 0), so by (J3), (J4) all J_ij are contained in the span. The diagonal vectors (a_1y_1,a_2y_2,a_3y_3), Σa_i = 0, form a space of dimension 2, also if one y_i is 0 (at most one is). All these vectors lie in ker d det(y_0), since (a∘y)·∇det = (tr a)det; and d det(y_0) ≠ 0 because y_0 has rank ≥ 2. So the span is ker d det(y_0), and the same holds in a neighbourhood of y_0. By (2.2) all these vector fields annihilate θ^. Hence near y_0, in coordinates (det y, η), ∂θ^/∂η = 0, that is θ^ = S(det y) with a distribution S of one variable. (2.2) with a = e gives δS' = -(m+1)S.
If det y_0 = 0, then y_0 ∈ G·diag(μ,0,-μ), and -y_0 lies in the same orbit. θ^ is even and G-invariant, det is odd, so S is even, and S = cS_m by Lemma 2.1; c does not depend on y_0, by G-invariance and homogeneity. Where det y ≠ 0, θ^ = c(y)|det y|^{-(m+1)} with a locally constant c(y); {y ∈ J_0: det y > 0} is connected and its closure contains the points of the first kind, so c(y) = c for m = 1 and c(y) = 0 for even m; the same for det y < 0.
*Step 3.* For x ∈ J_0, x+re is indefinite exactly for -λ_1(x) < r < -λ_3(x), so

(2.3) W(x) = ∫_ℝ θ(x+re)dr.

Let χ ∈ C_c^∞(J_0∖{0}), τ ∈ C_c^∞(ℝ), ∫τ = 1, χ_ε(y'+te) = χ(y')ε^{-1}τ(t/ε). Then χ_ε^(x'+re) = √3 χ^(x')τ^(3εr), and by (2.3) and dominated convergence (θ(x'+re) = 0 for |r| > |x'|) ⟨θ^,χ_ε⟩ = ⟨θ,χ_ε^⟩ → 3∫W χ^ = 3⟨W^,χ⟩. On the other hand, by Step 2, ⟨θ^,χ_ε⟩ → √3c⟨S_m(det|_{J_0}),χ⟩: for small t the functions y' ↦ det(y'+te) have a non-zero differential near their zeros on supp χ, since at y ∈ J_0∖{0} the gradient y^# = y² - ½|y|²e is not a multiple of e (otherwise all eigenvalues of y would be ±μ with sum 0). So W^ = c'S_m(det|_{J_0}) = c''S_m(F) on ℝ^d∖{0}. Here c'' ≠ 0, because otherwise W would be a polynomial.
*Step 4.* For even f ∈ C^∞(S^n) the function H(x) = ∫|⟨x,v⟩|f(v)dσ(v) has the Fourier transform -4(2π)^{d-1}|y|^{-d-1}f(y/|y|) on ℝ^d∖{0} (the Fourier transform of |r| on ℝ is -2ρ^{-2} for ρ ≠ 0). C multiplies the harmonics of even degree k by numbers c_k ≠ 0 with |c_k| ≍ k^{-(n+3)/2}, so it is a bijection of the space of even distributions on S^n, and by continuity the formula for the Fourier transform holds for even distributions f. Write W = C(Θ). Then |y|^{-d-1}Θ(y/|y|) is a multiple of W^ = c''S_m(F), which is homogeneous of degree -3(m+1) = -d-1. So Θ = κS_m(F|_{S^n}), κ ≠ 0. (2.1) follows since C is symmetric. ∎

## 3. Regularity, and the form of the identity that is used

R f(u) = ∫_{C_u} f dσ_{n-1}. On harmonics of even degree k, R is the multiplication by ωP_k(0), where P_k is the Legendre polynomial of S^n, and |P_k(0)| ≍ k^{-(n-1)/2} = k^{-3m/2}. So on even functions R: H^r → H^{r+3m/2}, C: H^r → H^{r+3m/2+2} are bounded (Sobolev spaces on S^n).

**Lemma 3.1.** Let w ∈ H^r(S^n) be invariant, r > j+½. Then w(s) is of class C^j on [-½,½], with a bound by the H^r norm. *Proof.* The set |s| ≤ ¾ is a product of an orbit and an interval, with s as one coordinate, so w(s) ∈ H^r in one variable. ∎

Hence ℓ_m is defined and continuous on the even invariant functions in H^r(S^n)∩C⁰, if r > m+½ for even m and r > 3/2 for m = 1 (then w'(s) is Hölder continuous near 0 and w'(0) = 0, so the integral converges).

**Proposition 3.2.** Let η: S^n → Sym(ℝ^d) be even and equivariant, η(gv) = gη(v)g^{-1}; let η ∈ L² if m is even, and η Lipschitz if m = 1. Put B(u) = ∫_{C_u}⟨η(v)u,u⟩dσ_{n-1}(v). Then with a constant a_m ≠ 0

(3.1) ℓ_m(B) = a_m∫_{S^n} tr(η(v)D²W(v))dσ(v),
(3.2) ℓ_m(Cf) = 2a_m∫_{S^n}W f dσ for even invariant f ∈ L²(S^n).

Here D²W is the Hessian at the regular points; it is a function in L^p(S^n) for all p < m+1.

*Proof.* At a regular x = diag(λ), D²W(x) is 0 on Σ, and it is 1/(λ_1-λ_2), 2/(λ_1-λ_3), 1/(λ_2-λ_3) times the identity on J_12, J_13, J_23 (differentiate W(exp(tX)x) = W(x) twice). So |D²W| ≤ C/dist(·,Z) near S^n, and since Z has codimension m+1 ≥ 2, D²W ∈ L^p_loc for p < m+1. As ∇W is bounded, the distributional second derivatives of W on ℝ^d∖{0} are given by this function: cut out the ε-neighbourhood of Z; the boundary terms are O(ε^m).
For a smooth even function Θ_1 and W_1 = C(Θ_1), extended homogeneously, ∂_i∂_jW_1(v) = 2∫_{C_v}u_iu_jΘ_1(u)dσ_{n-1}(u), |v| = 1. Integrate against η_ij and exchange u and v: ∫tr(ηD²W_1)dσ = 2∫Θ_1B dσ. Approximate Θ by smooth functions Θ_1 → Θ (averages over small rotations): for smooth η this gives ∫tr(ηD²W)dσ = 2⟨Θ,B⟩ = 2κb_mℓ_m(B), which is (3.1) with a_m = 1/(2κb_m). In the same way (2.1) gives (3.2) for smooth f.
Both sides of (3.2) are continuous on L², because Cf ∈ H^{3m/2+2}. If m is even, both sides of (3.1) are continuous for η ∈ L²: B is a sum of products u_iu_jR(η_ij) ∈ H^{3m/2}, 3m/2 > m+½, and D²W ∈ L² because m+1 > 2. If m = 1 and η is Lipschitz, choose smooth equivariant η_ε → η uniformly and in H^{1/2}; then B_ε → B in H^{2}, 2 > 3/2, and D²W ∈ L¹. ∎

Two cases are used:
(3.3) η = f·Id: ℓ_m(Rf) = a_m∫_{S^n}f ΔW dσ, for even invariant f (Lipschitz if m = 1);
(3.4) η(v) = ∇φ(v)⊗∇φ(v), φ an odd or even invariant function of class C^{1,1}: *ℓ_m(B) = 0 for B(u) = ∫_{C_u}(∂_uφ)²dσ_{n-1}.* Indeed, for regular v, ∇φ(v) ∈ Σ_v by (1.2), and D²W(v) vanishes on Σ_v.

## 4. Claim 2

Let K be as in Claim 2, ρ its radial function (of class C²), f_K the (continuous) density of the surface area measure S_K. Then P_K = ½C(f_K) and A_K = R(ρ^n/n), where only the even parts of f_K and ρ^n matter. By (3.2), as W is even,
ℓ_m(P_K) = a_m∫W dS_K = a_m∫_{∂K}W(ν(x))dS(x).
By (3.3), as ΔW is homogeneous of degree -1,
ℓ_m(A_K) = a_m∫_{S^n}(ρ^n/n)ΔW dσ = a_m∫_K ΔW dx = a_m∫_{∂K}⟨∇W(x),ν(x)⟩dS(x).
(Divergence theorem: ∇W is bounded and smooth outside Z, which has codimension ≥ 2, and ΔW is integrable; cut out neighbourhoods of Z and of 0.) Almost every x ∈ ∂K is regular. For x = g·diag(λ), λ_1 > λ_2 > λ_3, we have ∇W(x) = g·diag(1,0,-1), and by (1.3) ν(x) = g·diag(μ) with μ_1 ≥ μ_2 ≥ μ_3. So

(4.1) ⟨∇W(x),ν(x)⟩ = μ_1-μ_3 = W(ν(x)).

Hence ℓ_m(P_K) = ℓ_m(A_K). (P_K and A_K are smooth enough for ℓ_m by Section 3.)

*The formulas.* Let F(u) = 0. Then -u = gu for some g ∈ G, so t ↦ vol_n(K∩(u^⊥+tu)) is even; by the Brunn-Minkowski theorem its n-th root is concave on its support, so the maximum is at t = 0 and M_K(u) = A_K(u). Let P_K ≡ c_2, M_K ≡ c_1, D = M_K-A_K. Then P_K-A_K = c_2-c_1+D and D(0) = 0. So 0 = ℓ_m(P_K-A_K) = c_2-c_1+ℓ_m(D), and

(4.2) c_2-c_1 = -ℓ_m(D),

which is ∫_0^1D s^{-2}ds for m = 1 and D''(0) for m = 2. ∎

## 5. Claim 1

**Proposition 5.1.** For odd invariant φ ∈ H¹(S^n) let 𝓛(φ) = E(m_φ²) - ℓ_m(m_φ²). Then 𝓛(φ) ≤ θ_m·(1/n)E|∇φ|², with θ_1 < 0.67, θ_2 < 0.46, θ_4 < 0.47, θ_8 < 0.44.

*Proof of Claim 1.* Let φ ∈ C^{1,1} be odd and invariant with V_φ ≡ V. The mean value over C_u of (∂_uφ)² is B(u) = V + m_φ(u)². By (3.4), 0 = ℓ_m(B) = V + ℓ_m(m_φ²). For fixed v the mean value of ⟨∇φ(v),u⟩² over u ∈ C_v is |∇φ(v)|²/n, so E B = (1/n)E|∇φ|². Hence

(5.1) (1/n)E|∇φ|² = V + E(m_φ²) = E(m_φ²) - ℓ_m(m_φ²) = 𝓛(φ) ≤ θ_m(1/n)E|∇φ|²,

so ∇φ = 0, and φ is constant and odd, φ = 0. ∎

*Proof of Proposition 5.1.* F is a harmonic polynomial with |∇F|² = 9(1-F²) on S^n, so for invariant functions Δ_{S^n}w = 9[(1-s²)w'' - (m+1)sw']. The eigenfunctions are Q_j(s) = C_j^{(m/2)}(s)/C_j^{(m/2)}(1), with the eigenvalue -9j(j+m) = -k(k+n-1), k = 3j; so Q_j is a spherical harmonic of degree 3j. They form an orthogonal basis of the invariant functions in L², and by (1.1) E Q_j² = ν_j = 1/N_j, where N_j = (2j+m)(j+m-1)!/(j!m!) is the dimension of the space of harmonics of degree j on S^{m+1}. For a harmonic Y of degree k, the mean of Y over {⟨u,v⟩ = t} is P_k(t)Y(u), so m_Y = P_k'(0)Y. Let φ = Σ_{j odd}a_jQ_j. Then ψ := m_φ = Σa_jβ_jQ_j with β_j = P_{3j}'(0), and (1/n)E|∇φ|² = Σa_j²e_j, e_j = 9j(j+m)ν_j/n. For m = 1, β_j = -2P^{Leg}_{3j+1}(0); for even m, |β_j| = (3m-1)!!/Π_{r=1}^{3m/2-1}(3j+2r).
*m = 1.* 𝓛(φ) = ∫_0^1ψ²(1+s^{-2})ds is a non-negative quadratic form in the numbers a_j√e_j, so it is at most its trace times Σa_j²e_j. Since ∫_0^1(P_j/s)²ds = 1 for odd j (integrate by parts: it is -1+2∫_0^1(P_j/s)P_j'ds, and ∫_{-1}^1 gP_j' = 2g(1) for even polynomials g of degree < j), the trace is Σβ_j²(ν_j+1)/e_j = (8/9)Σβ_j²/j. The first terms are 1/2, 0.0718, 0.0275; from β_j² < 8/(π(3j+1)) the sum of the terms with j ≥ 7 is < 0.063. So θ_1 < 0.67.
*m even.* Let ψ = Σψ_is^i near 0. By Cauchy-Schwarz ψ_i² ≤ A_i·(1/n)E|∇φ|² with A_i = Σ_jβ_j²q_{j,i}²/e_j, where q_{j,i} is the coefficient of s^i in Q_j. By (0.1) -ℓ_m(ψ²) = -Σ_{k≥1}g_kΣ_{a+b=2k}ψ_aψ_b. So 𝓛(φ) is at most [max_j β_j²ν_j/e_j + Σ_k|g_k|Σ_{a+b=2k}(A_aA_b)^{1/2}]·(1/n)E|∇φ|² (a, b odd). The terms of the series A_i are rational numbers; `trace_bound.py` computes them exactly and bounds the tails. The main term is |g_1|β_1²/e_1 = m(m+2)/((m+1)(3m+1)) = 8/21, 24/65, 16/45 for m = 2, 4, 8. The result is θ_2 < 0.46, θ_4 < 0.47, θ_8 < 0.44. ∎

## 6. Claim 3

**Theorem 6.1.** Let k = 2 for m = 1, 2 and k = m+4 for m = 4, 8. There is δ > 0 such that every invariant convex body K with ‖h_K-1‖_{C^k} < δ for which P_K - M_K is constant is a ball.

*Proof.* Let ε = ‖h_K-1‖_{C^k}; C denotes constants that depend only on m. For small ε, ∂K is of class C^k with positive curvature, and the radial function satisfies ‖ρ-1‖_{C^k} ≤ Cε. Let P_K - M_K = c and D = M_K - A_K ≥ 0. As in (4.2), c = -ℓ_m(D). Taking mean values of P_K - A_K = c + D,

(6.1) E(P_K - A_K) = E(D) - ℓ_m(D).

*Left side.* By Cauchy's formula E P_K = κ_n S(∂K)/σ(S^n), and E A_K = κ_nE ρ^n. As the surface area is ∫ρ^n(1+|∇ρ|²/ρ²)^{1/2}dσ,

(6.2) E(P_K-A_K) = κ_nE[ρ^n((1+|∇ρ|²/ρ²)^{1/2} - 1)] ≥ (κ_n/2)(1-Cε)E|∇ρ|².

*Right side.* Let S_u(t) = vol_n(K∩(u^⊥+tu)) = (1/n)∫_{C_u}r(v,t)^ndσ_{n-1}(v), where r(v,t)v+tu ∈ ∂K. Then S is of class C^k in (u,t) for |t| ≤ ½ and close to κ_n(1-t²)^{n/2} in C^k. Differentiating |rv+tu| = ρ gives ∂_tr(v,0) = ∂_uρ(v)/ρ(v). So

(6.3) S_u'(0) = ∫_{C_u}ρ^{n-2}∂_uρ dσ_{n-1} = ω m_f(u), f = ρ^{n-1}/(n-1).

m_f depends only on the odd part f_o of f. S_u is C²-close to κ_n(1-t²)^{n/2}, so its maximum is attained at some t with |t| ≤ Cε, and S_u'' ≤ -ω(1-Cε) between 0 and this point. Taylor's formula gives

(6.4) 0 ≤ D(u) ≤ S_u'(0)²/(2ω(1-Cε)) ≤ (ω/2)(1+Cε)m_f(u)².

*m = 1.* E(D) - ℓ_1(D) = ∫_0^1D(1+s^{-2})ds ≤ (ω/2)(1+Cε)𝓛(f_o).
*m = 2.* m_f is odd in s, so D(0) = 0, D ≥ 0 and D''(0) = lim 2D(s)/s² ≤ (ω/2)(1+Cε)·2m_f'(0)². So E(D) - ℓ_2(D) = E(D) + D''(0) ≤ (ω/2)(1+Cε)𝓛(f_o).
*m = 4, 8.* The equation S_u'(t) = 0 gives t(u) = S_u'(0)q(u) and D = S_u'(0)²Γ(u) with q, Γ of class C^{k-2} and ‖Γ - 1/(2ω)‖_{C^{k-2}} ≤ Cε (Taylor's formula and the implicit function theorem). Let ψ = m_f = Σψ_is^i. The Taylor coefficients of D at s = 0 up to the order m are those of (ω/2)ψ² up to an error Cε Σ_{i<m, odd}ψ_i², and by the proof of Proposition 5.1 ψ_i² ≤ A_i(1/n)E|∇f_o|². So E(D) - ℓ_m(D) ≤ (ω/2)[𝓛(f_o) + CεE|∇f_o|²].
In all cases, by Proposition 5.1 and |∇f| = ρ^{n-2}|∇ρ|, the right side of (6.1) is at most (ω/2)(θ_m+Cε)(1/n)E|∇ρ|² = (κ_n/2)(θ_m+Cε)E|∇ρ|². With (6.2), (1-Cε)E|∇ρ|² ≤ (θ_m+Cε)E|∇ρ|². Since θ_m < 1, for small ε this gives ∇ρ = 0, and K is a ball. ∎

Claim 3 follows, since its norms are at least as strong (k = 2, 6, 8, 12 for m = 1, 2, 4, 8).

## 7. Claim 4

**7.1. If P_K(u) = M_K(u) for all u, then K is a ball (d ≥ 3).** Let t(u) be such that K_u = K∩(u^⊥+t(u)u) has the volume M_K(u). The projection of K_u to u^⊥ is contained in K|u^⊥ and has the same volume, so K_u|u^⊥ = K|u^⊥. Let N ⊂ S^{d-1} be the set (of full measure) of points v where h_K is differentiable; there K has the only support point x_v = ∇h_K(v). If v ∈ N and u ⊥ v, then K_u contains a point y with ⟨y,v⟩ = h_K(v), so y = x_v, and

(7.1) t(u) = ⟨x_v,u⟩ for all v ∈ N, u ∈ C_v.

Extend t by t(ru) = rt(u), r ≥ 0. By (7.1) t is linear on v^⊥ for v ∈ N. Since d ≥ 3, almost every pair (a,b) ∈ ℝ^d×ℝ^d lies in v^⊥ for some v ∈ N (Fubini), so t(a+b) = t(a)+t(b) for almost all (a,b). By (7.1) t is almost everywhere equal to a bounded measurable function on the sphere, u ↦ mean over v ∈ C_u of ⟨∇h_K(v),u⟩. So t(u) = ⟨c,u⟩ almost everywhere. Translate K so that c = 0. For almost every v ∈ N, (7.1) gives ⟨x_v,u⟩ = 0 for almost all, hence all u ∈ C_v. So ∇h_K(v) is a multiple of v, the tangential gradient of h_K is 0 almost everywhere, and h_K is constant. ∎

**7.2.** If K = -K and P_K is constant, then K is a ball (Aleksandrov: P_K = ½C(S_K), C is injective on even measures, so S_K is a multiple of σ, and Minkowski's uniqueness theorem applies).

**7.3. Proof of Claim 4.** Let Γ_0 be the identity component of the compact Lie group Γ. It has finite index, so its orbits have the same dimensions. If an orbit of Γ_0 on S^{d-1} has the full dimension, it is S^{d-1}, and K is a ball. Otherwise the orbits of maximal dimension are compact connected homogeneous hypersurfaces of the sphere, so their principal curvatures are constant. By Münzner (*Isoparametrische Hyperflächen in Sphären* I, II, Math. Ann. 251 (1980), 57-71; 256 (1981), 215-232) the number g of different principal curvatures is 1, 2, 3, 4 or 6, and there is a homogeneous polynomial F_Γ of degree g on ℝ^d such that the hypersurface and its parallel hypersurfaces are the level sets of F_Γ on the sphere, which are connected. So the orbits of Γ_0 are the level sets of F_Γ, and the radial function of K is a function of F_Γ.
*g even.* F_Γ(-x) = F_Γ(x), so K = -K, and K is a ball by 7.2.
*g = 1.* F_Γ is linear, F_Γ(x) = ⟨x,e⟩ after scaling. The sections of K orthogonal to e are balls with centres on the axis ℝe, so K|e^⊥ is the largest of them, and P_K(e) = M_K(e). As P_K and M_K are constant, P_K = M_K everywhere, and K is a ball by 7.1.
*g = 3.* By Cartan (*Sur des familles remarquables d'hypersurfaces isoparamétriques dans les espaces sphériques*, Math. Z. 45 (1939), 335-367) d ∈ {5,8,14,26}, and up to an isometry of ℝ^d and a factor F_Γ is the cubic form F of the statements. So after an isometry K is G-invariant. This case does not occur for other d; for these d Claim 3 applies, since k ≤ 12, with the smallest of the four numbers δ. ∎

So in the dimensions 5, 8, 14, 26 the closeness is used only for the groups with g = 3, and by part 3 it is not needed in dimension 8.

## 8. Question (b)

For every invariant convex body with C² boundary of positive curvature and P_K - M_K constant, (6.1) and (6.2) hold without any closeness:

(8.1) κ_nE[ρ^n((1+|∇ρ|²/ρ²)^{1/2} - 1)] = E(D) - ℓ_m(D), D = M_K - A_K ≥ 0, D = 0 on {F = 0}.

*m = 2.* Closeness can be omitted: every SU(3)-invariant convex body in ℝ⁸ with P_K and M_K constant is a ball. This is proved in `blind_reconstruction_A3.md`, where the second derivatives at one point of {F = 0} are enough.
*m = 1, 4, 8.* Not decided. A proof along the lines of Section 6 would need the inequality "right side < left side" in (8.1) for all invariant K that are not balls (perhaps with the use of P_K and M_K being constant). I have neither a proof nor a counterexample. For general convex bodies it is an open question whether M_K ≡ c_1 and P_K ≡ c_2 with c_1 < c_2 are compatible (Section 9). For m = 1 I computed both sides of (8.1) numerically for some bodies far from the ball (`global_ratio.py`, floating point, without error bounds): the quotient right/left is 0.48, 0.50, 0.50 for the gauges |x|(1+aF(x/|x|)), a = 0.02, 0.06, 0.11, and 0.48, 0.38, 0.22 for {λ_3 ≥ -1, λ_1 ≤ c}, c = 2, 1.6, 1.25. For these bodies (8.1) is far from being satisfied. This suggests that closeness is not needed for m = 1 either; it is not a proof.
Near the ball the proof gives a little more than Claim 3: C² closeness is enough for m = 1, 2, and only the constancy of P_K - M_K is used.

## 9. Programs and literature

`code_blind_A/identity_check.py` (output `identity_check_output.txt`): numerical test of (3.4) for m = 1, 2 with (∂_uφ)² = G(F)(∂_uF)², G = 1, s², s⁴: |ℓ_m(B)| < 10⁻¹³. `code_blind_A/trace_bound.py` (output `trace_bound_output.txt`): the constants θ_m of Proposition 5.1 (exact rational arithmetic, tails bounded).
`code_blind_A/global_ratio.py` (output `global_ratio_output.txt`): the comparison in Section 8.
Literature (searched at 12:20 PT, after the first version was saved; no text of this repository was seen):
- F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, arXiv:1112.3976, Introduction: "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c_1, P_K ≡ c_2 are incompatible for c_1 < c_2".
- The case c_1 = c_2 (7.1) is known: D. Ryabogin, V. Yaskin, A. Zvavitch, *Harmonic analysis and uniqueness questions in convex geometry*, remark after Question 10, where the proof is attributed to Nazarov.
- Question (c): I found no source for Claim 1 or Claim 2. The Fourier transforms of the homogeneous distributions on Euclidean Jordan algebras, which contain the main part of Proposition 2.3, are known (B. Blind, *Distributions homogènes sur une algèbre de Jordan*, Bull. Soc. Math. France 125 (1997), 493-528, and the papers quoted there). I did not find the function λ_1-λ_3, the functionals ℓ_m, or the use of the chambers for sections and projections.
