Curated by Paata Ivanisvili

# NOTE: inequality (B) for every origin-symmetric convex body with constant section perimeters (N114)

22 December 2026. Continues `blind_reconstruction_A2.md` (Theorem 4). **This note does not settle N114.** It contains an exact reformulation, two proved partial results, two inequalities each of which would settle N114, numerical evidence that both are true with a large margin, and a proposal for the rest.

| | Status |
|---|---|
| Section 1: what is needed is weaker than (B) | proved |
| Section 2: exact splitting into a nonnegative local part and a small nonlocal part | proved |
| Proposition 1: Theorem 4 holds if only K°+2B is a zonoid | proved, with interval arithmetic for functions of one variable (needs a second check) |
| Proposition 2: formula for the Laplacian in u of functionals of the section K∩u^⊥ | proved (needs a second check), checked numerically |
| Section 5: the sign for all convex bodies, size of the nonlocal part | numerical only |
| Section 6: the sign is false for star bodies | numerical, with a reason |
| Section 7: a second sufficient inequality (T), with a test measure that is nonnegative for every convex body | formulas proved (need a second check); the sign is numerical only |
| Inequality (S), or (T); each of them would settle N114 | **open** |

Notation as in `blind_reconstruction_A2.md`: per_K ≡ 2π, N = ‖·‖_K = 1/ρ on S², w = log N, σ the area of S², C_u = S²∩u^⊥, S_x = S²∩x^⊥, τ the unit tangent of C_u, 𝒞g(x) = ½∫|⟨x,u⟩|g(u)du, ν = 𝒞^{−1}N (a distribution). In addition P = |∇w|, D = ∫P²dσ, A = D²N restricted to x^⊥ (a nonnegative symmetric matrix, in general a measure), e = ∇w/P, e′ ⊥ e in x^⊥.

## 1. What is needed

(A) of the reconstruction has room. Lemma 2 there can be improved to per(M°) ≤ 2π+κ∮(h′/h)² with some κ < 1, so that

(A_κ) 2∫N dσ ≤ 8π+κD for every K with per_K ≡ 2π.

κ = 0.88 is proved in Section 3. Numerically the best constant for the sections that occur is about 0.77; it is not below ¾, the value near the disc. So instead of (B) it is enough to prove 2∫N > 8π+κD for K ≠ B.

*A geometric form of (B).* The measure μ = (Δ+2)N is twice the first area measure S₁(K°,·), and |μ| = 2∫N dσ. As ∫N^{−1}dμ = 8π+D, inequality (B) says
∫ρ_K dS₁(K°,·) ≤ S₁(K°,S²): the mean of ρ_K with respect to the first area measure of K° is at most 1.
For zonoids S₁(K°,·) is a mixture of uniform measures on great circles, and the mean of ρ_K on every great circle is at most 1. In general S₁(K°,·) is concentrated on the edges of K, if K is a polytope.

## 2. Exact splitting

Let ζ ∈ C^∞(S²) be even, g = 𝒞^{−1}ζ, A_ζ = ∇²ζ+ζ·id. As ∫per_K g = 2π∫g = 2∫ζ,

(2.1) 2∫ζ dσ = ∫ρ tr A_ζ dσ + ∫ρ((1+P²)^{1/2}−1)⟨A_ζe′,e′⟩dσ + 𝒩(ζ), 𝒩(ζ) = ∫Λ_K(u)g(u)du,
Λ_K(u) = ∮_{C_u}ρΛ(P,w_τ)dℓ, Λ(P,s) = (1+s²)^{1/2}−1−((1+P²)^{1/2}−1)s²/P².

*Proof.* per_K(u) = ∮ρ(1+w_τ²)^{1/2}dℓ. For fixed x, ∫_{S_x}g du = tr A_ζ and ∫_{S_x}g⟨e,τ⟩²du = ∫_{S_x}g⟨e′,u⟩²du = ⟨A_ζe′,e′⟩. ∎

Λ is the difference of the concave function (1+y)^{1/2} of y = s² ∈ [0,P²] and its chord. So 0 ≤ Λ ≤ s²(P²−s²)/8 ≤ P⁴/32.

For smooth K and ζ = N, (2.1) and (A_κ) give
**(2.2)** (1−κ)D + L(K) + 𝒩(N) ≤ 0, L(K) = ∫ρ((1+P²)^{1/2}−1)⟨Ae′,e′⟩dσ ≥ 0 (convexity).
So N114 follows from

**(S)** −𝒩(N) < (1−κ)D+L(K) for every K ≠ B with per_K ≡ 2π.

If ν ≥ 0, then 𝒩(N) ≥ 0; this is Theorem 4. In general only the Fourier modes of order ≥ 4 of ν on the circles S_x are not local, and their coefficient c₄(P) in (1+P²cos²β)^{1/2} is small: |c₄| ≤ P⁴/64, c₄(1) = −0.0088, c₄(2) = −0.057.

## 3. Proposition 1: K° need not be a zonoid

**Proposition 1.** Let K ⊂ ℝ³ be an origin-symmetric convex body with constant per_K, normalized to 2π. If K°+2B is a zonoid, then K = B.

*Proof.* (i) *The constant κ = 0.88.* Let M be a section of K, h its support function and v = log h. As in Lemma 2 of the reconstruction v is π-periodic, −0.5622 < v < 0.4516, ⨍e^v = 1 and per(M°)/(2π) = ⨍e^{−v}(1+v′²)^{1/2}. Let c(v) = 1 for v ≥ 0 and c(v) = 1−0.9v−1.2v² ≥ 1 for v < 0, and G = ½(c+1/c). Then (1+x²)^{1/2} ≤ G+x²/(2c) for all x. Let q(v) = 0.6163+0.4023v−0.3007v²+0.1371v³ for v ≥ 0 and q(v) = 0.6125−0.0131v−1.2158v²−2.4193v³−3.4762v⁴ for v < 0. By interval arithmetic (`code_blind_A3/note_constants.py`) q > 0 and
(C1a) q² ≤ 0.88−e^{−v}/(2c) on the interval.
Let H(v) = ∫_0^v q. By (C1a) and the Wirtinger inequality (F5) for the π-periodic function H∘v,
⨍e^{−v}(1+v′²)^{1/2}−1−0.88⨍v′² ≤ ⨍(e^{−v}G−1)−⨍((H∘v)′)² ≤ ⨍(e^{−v}G−1)−4⨍H²+4(⨍H)².
Put X = 4H²−(e^v−1)−(e^{−v}G−1) and Y = 8H−5.5(e^v−1). Since ⨍(e^v−1) = 0, the right-hand side is −⨍X+(⨍Y)²/16 ≤ −⨍(X−Y²/16) ≤ 0, because
(C1b) 16X ≥ Y² on the interval (same file).
So per(M°) ≤ 2π+0.88∮v′²dθ, and with (F4) and the mean over u this is (A_κ) with κ = 0.88.

(ii) *Bounds for K.* The inradius is r ≥ 0.577 (Lemma 1 of the reconstruction). Let |x| = R be maximal in K. A section through x contains the convex hull of a disc of radius r and ±x, so 2π ≥ 4(R²−r²)^{1/2}+4r arcsin(r/R), and R < 1.46 (C3). Since the supporting planes have distance ≥ r from 0, 1+P² ≤ (R/r)², so P < 2.36.

(iii) *Main step.* Put β = 2. By hypothesis ν+(β/π)σ is a nonnegative measure, because 𝒞σ = π. Let N_δ be the average of N over rotations close to the identity with a smooth density, and g_δ = 𝒞^{−1}(N_δ+β). Then g_δ ≥ 0 is smooth. From (2.1) for ζ = N_δ+β, 𝒩(ζ) ≥ 0 and A_{N_δ} ≥ 0,
2∫N_δ+8πβ ≥ ∫ρ tr A_{N_δ}+β∫ρ(1+(1+P²)^{1/2}).
For δ → 0, ∫ρ tr A_{N_δ} = ∫ρ⟨∇w,∇N_δ⟩+2∫ρN_δ → D+8π. The mean of per_K gives 8π = (1/π)∫per_K dσ = ∫ρ·2E(P)dσ, E(P) = ⨍(1+P²cos²ω)^{1/2}dω. So
2∫N dσ ≥ 8π+D−β∫ρλ(P)dσ, λ(P) = 2E(P)−1−(1+P²)^{1/2}.
By (C2), λ(P) ≤ 0.0356P² for P ≤ 2.36 (for P ≤ 0.3 use λ(P) ≤ P⁴/32, from the bound for Λ). With ρ ≤ 1.46 and (A_κ): (1−κ)D ≤ β·1.46·0.0356·D, that is, 0.12·D ≤ 0.104·D. So D = 0. ∎

The same proof works for every β with β·sup(ρλ(P)/P²) < 1−κ. With the numerical value κ ≈ 0.77 this would be β ≈ 4 to 5. It also works with ν+μ ≥ 0 for a positive measure μ with ∫Λ_K dμ < (1−κ)D. As for Theorem 5, compactness and the local theorem extend Proposition 1 to bodies close to this class.

## 4. Proposition 2: the Laplacian in u

**Proposition 2.** Let N be smooth, let j(N,q) be smooth and even in q, and J(u) = ∮_{C_u}j(N,N_τ)dℓ. With q = N_τ, N_u = ⟨∇N,u⟩, A_ττ = N+N_{ττ}, and A_uu the entry of A for the normal u of the circle,
Δ_uJ = ∮_{C_u}{−j_qq det A+A_uu(j_N−qj_{Nq}+Nj_qq)−(Nj_N+qj_q)+N_u²(j_NN+j_qq−qj_{NNq}+Nj_{Nqq}−j_{Nqq}A_ττ)}dℓ.

*Proof.* Let f(x,τ,u) = j(⟨y,x⟩,⟨y,τ⟩), y = DN(x), on the group of frames, and let E₁, E₂, E₃ generate the rotations in the planes (τ,u), (x,u), (x,τ). J is the integral of f over the orbits of E₃. The operator E₁²+E₂²+E₃² commutes with everything, and E₃² integrates to 0. So Δ_uJ = ∮(E₁²+E₂²)f. Here E₂N = N_u, E₂q = A_τu, E₂N_u = A_uu−N, E₂A_τu = (A_uu)′, E₁q = N_u, E₁N_u = −q; along the circle N′ = q, q′ = A_ττ−N, N_u′ = A_τu. We insert this, integrate j_q(A_uu)′ and 2j_{Nq}N_uN_u′ by parts along the circle, and use A_ττA_uu−A_τu² = det A. ∎

*Perimeter.* For j = (N²+q²)^{1/2}N^{−2}:
(4.1) Δ_u per_K = per_K−∮(N²+N_τ²)^{−3/2}det A dℓ+3∮N N_u²A_ττ(N²+N_τ²)^{−5/2}dℓ.
So per_K ≡ 2π implies for every u
∮(N²+N_τ²)^{−3/2}det A dℓ = 2π+3∮N N_u²A_ττ(N²+N_τ²)^{−5/2}dℓ.
For small gradients this is the Monge–Ampère equation det A = 1 (Radon transform of det A−1 equal to 0).

*Use for 𝒩.* Pairing J with ν is the same as pairing (1−Δ_u)J with (1−Δ)^{−1}ν. By Proposition 2 this is an integral of det A and A (measures of bounded mass) against functions that are obtained from N by operators of order 0. So the nonlocal part does not lose derivatives, although ν = 𝒞^{−1}N is an operator of order 5/2.

*Another identity.* Adding the exact derivative of ρ(s−arsinh s)(1+s²)^{−1/2}, s = w_τ, along the circle gives
(4.2) per_K(u)−∮_{C_u}ρ dℓ = ∮_{C_u}N^{−2}k(w_τ)A_ττ dℓ, k(s) = (1−(1+s²)^{1/2}+s·arsinh s)(1+s²)^{−3/2} ≥ 0.

(4.1) and (4.2) were checked numerically (errors 7·10⁻⁷ and 10⁻⁹ for the norm of ℓ⁴).

## 5. Numerical evidence (floating point, not a proof)

For general convex K (per_K not constant) put e_K(u) = per_K(u)−∮_{C_u}ρ and B(K) = ∫e_K dν = L(K)+𝒩(N). For per_K ≡ 2π, (B) is B(K) ≥ 0. Bodies N = (Σ|⟨x,v_j⟩|^p)^{1/p}, 3 ≤ p ≤ 20, up to 16 vectors v_j; spherical harmonics up to degree 34–62.

- **B(K) > 0 in every example**, also when min ν is −30 times the mean of ν. Norms of ℓ^p, p = 3…20: B/D between 0.43 and 0.34. Random bodies: 0.4–1.5. A direct minimization over bodies with max N/min N ≤ 2.55 (Lemma 1 gives this bound for constant perimeters) went down to B/D = 0.055.
- **The nonlocal part is tiny:** −0.02 ≤ 𝒩(N)/D ≤ 0.04 for max N/min N ≤ 2.55; the lower value was the result of a direct minimization, typical values are between 0 and 0.03. In (S) the right-hand side is at least 0.12·D with the proved constant κ, and about 0.23·D with the numerical one. So (S) has room by a factor of about 6 to 10.
- For independent pairs of convex bodies, ∫e_K dν_L ≥ 0 in 3600 random pairs and in about 70 adversarial searches (smallest value 0.001·D_K). Values near 0 are natural: K has a circular section and L is almost a segment.

## 6. The sign is not a general fact

∫e_K dν_L ≥ 0 is **false for star bodies K**. Let L be the polar of a cube (rounded). On the normal cone of a facet of the cube A_L = 0, but the fourth Fourier mode of ν_L on S_x is not 0. Let w oscillate rapidly there, with |∇w| of order 1 in the direction of a face diagonal. Then the local part vanishes and the nonlocal part is negative; numerically ∫e_K dν_L = −0.06·(1/π)∫e_K. So a proof of (S) must use the convexity of K or the relation L = K°. It cannot be a pointwise or purely functional-analytic argument with sign only.

*Dual form.* By separation, ∫e_K dν_L ≥ 0 for all convex L holds if and only if e_K(u) = ∮_{C_u}M_x(τ,τ)dℓ(x) for a field M of nonnegative quadratic forms (in a limiting sense). For small P one can take M = ½ρ dw⊗dw.

## 7. A second sufficient inequality, with a nonnegative test measure

Let R be the great-circle transform, w = log N, and m = (1/8π²)R(1+Δw). Then ∫m dσ = 1, and for smooth K
(7.1) m(u) = −A″_u(0)/(8π²), A_u(t) = area of K∩(u^⊥+tu).
*Proof.* In polar coordinates of the slices, A″_u(0) = −∮_{C_u}D²(log N)[u,u]dℓ = −∮_{C_u}(1+Hess w[u,u])dℓ, and ∮_{C_u}Hess w[τ,τ]dℓ = 0. ∎
By Brunn's theorem A_u^{1/2} is concave, so **m ≥ 0 for every convex K**, whereas ν = 𝒞^{−1}N can change sign. (This is the known fact that every three-dimensional normed space embeds in L₀: log N(x) = ∫log|⟨x,u⟩|m(u)du+C; Kalton, Koldobsky, Yaskin, Yaskina, Canad. J. Math. 59 (2007), Corollary 4.3.)

Put T(K) = ∫per_K·(m−1/(4π))dσ = (1/8π²)∫⟨∇per_K,∇R(log ρ)⟩dσ. If per_K is constant, then T(K) = 0. So N114 follows from

**(T)** T(K) > 0 for every origin-symmetric convex body K ⊂ ℝ³ that is not a ball.

There is no normalization in (T), and constant perimeters are not needed. Near the ball T is H = (1/8π²)∫|∇R w|²dσ in second order. Exact formulas for smooth K, with e_K = per_K−Rρ ≥ 0 and τ the direction at x of the great circle from x to y:
(7.2) T = (1/4π²)∬ρ(x)(1+P(x)²)(1+w_τ(x)²)^{−3/2}[w(y)−w(x)−⟨∇w(x),y⟩]sin^{−3}∠(x,y)dσ(x)dσ(y) (principal value at y = −x),
(7.3) T = (1/8π²)∬(ρ(x)−ρ(y))(log ρ(x)−log ρ(y))sin^{−3}∠(x,y)dσ(x)dσ(y)+∫e_K(m−1/(4π))dσ.
*Proof.* 8π²T = ∫dσ(x)∫_0^{2π}f(φ)∮_{C_φ}Hess w[u,u]dr dφ with f(φ) = ρ(1+P²cos²φ)^{1/2} and geodesic polar coordinates (r,φ) at x. The inner integral is (1+∂_φ²)∮(w(y)−w(x)−⟨∇w(x),y⟩)sin^{−2}r dr. Integrate by parts in φ: f+f″ = ρ(1+P²)(1+P²cos²φ)^{−3/2}. For (7.3) do the same with f = ρ and symmetrize. ∎
The first term of (7.3) is ≥ 0, and by m ≥ 0 the second one is ≥ −(1/4π)∫e_K dσ.

*Numerical evidence* (`note_second_test.py`). With the scale fixed by ⨍ρ = 1, T/H > 0.43 for all convex bodies that were tried: 0.87–1.47 for ℓ^p, and 0.438 as the result of a direct minimization (up to 10 vectors, max N/min N ≤ 6). For bodies close to B with many small facets the problem becomes flat: V = |x|²/2+W convex on ℝ², W periodic, T = −⟨det D²V−1,|∇|^{−1}W⟩, H = ⟨|∇|W,W⟩. There constant perimeters mean det D²V = 1, which is rigid, and direct minimization with up to 6 cells per period gave T/H ≥ 0.51 (`note_second_test_flat.py`).

*Limits.* (a) Convexity has to be used. For star bodies, fast oscillations of ρ with slopes of order 1 change per_K into approximately R(ρ(1+G)) with an arbitrary G ≥ 0; if ρ(1+G) is a decreasing function of ρ, the sign of T is reversed. In an example with such oscillations T/H goes from 0.86 (no oscillation) to −2.25 (random star bodies without this structure have T > 0). This construction is not available for convex K, because there 1+P² ≤ ρ²/(min ρ)², so the slope is small where ρ is small; this explains the numerical result but is not a proof of (T). (b) At small scales both terms of (7.3) have the same order, so (T) is critical there, while in (S) the term D dominates. The advantages of (T) are the nonnegative test measure and that it needs neither κ nor a priori bounds for K. It would be enough to show that (2.2) and T(K) = 0 cannot hold together.

## 8. Proposal for (S)

1. *Better κ.* From 0.88 (proved) to about 0.77 (numerical value) only a factor of 2 in 1−κ can still be gained.
2. *Low frequencies of N.* Let N_δ be a mollification with a positive kernel. Then ‖∇²N_δ‖₂ ≤ (C/δ)‖∇N‖₂, and the modes of order ≥ 4 of ν_δ on S_x have L²-norm ≤ C‖∇²N_δ‖₂. So the nonlocal part of 𝒩(N_δ) is at most (C/δ)·sup(|c₄(P)|/P)·D. A rough count gives about 0.05–0.07·D/δ for P ≤ 2.3, and about 0.02·D/δ for P ≤ 1. This is proportional to D without any regularity of K.
3. *High frequencies.* For N−N_δ use Proposition 2 with k = (−Δ)^{−1}𝒞^{−1}(N−N_δ): each term is det A or A times P² times a function of size ≤ C sup|N−N_δ|, and ∫ρP²det A/N² and ∫ρP²A/N are bounded by explicit multiples of D and L(K) (integration by parts, the divergence-free cofactor matrix of A).
4. *Difficulty.* With the crude a priori bounds of Section 3(ii) the sum of the estimates in 2 and 3 is of the size of (1−κ)D, not clearly below it. Better a priori bounds for constant perimeters (inradius 0.577, slope 2.36 are far from what one expects) or a dyadic decomposition instead of one cut at δ would give the missing factor of 2 to 3. Since the true size of 𝒩 is about 0.02D, a proof with explicit constants (possibly with interval arithmetic) looks realistic.

## 9. Files

`code_blind_A3/note_constants.py`, `note_constants.txt`: (C1)–(C3), interval arithmetic with integers. `code_blind_A3/note_numerics.py`, `note_numerics.txt`: floating-point examples for Sections 4–6 (a selection of the searches described above). `code_blind_A3/note_second_test.py`, `note_second_test_flat.py` with outputs `.txt`: floating-point checks and examples for Section 7.
