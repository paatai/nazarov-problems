Curated by Paata Ivanisvili

# Blind reconstruction A (target turan-exact-l2)

Tuesday 29 December 2026 (all times Pacific). Start 2:34 PM; key idea found 3:20 PM; the time when all proofs were complete is noted after Section 8.
Level of information used for the proofs: 1 (only `blind_statements_A.md`; no other project file, no search). My first notes are kept in
`blind_code_A/early_log.md`.

## Verdicts

All statements of `blind_statements_A.md` are correct as stated; complete proofs are below. Section 9 compares them with `constructor_A.md` (opened only after my proofs were saved).

| statement | verdict | proof |
|---|---|---|
| Theorem 1 (with sharpness and strictness) | VALID | Section 4 |
| Theorem 2 (with the weighted consequence) | VALID | Section 5 |
| Theorem 3 | VALID | Section 6 |
| Corollary 4 (a), (b), (c) | VALID | Section 6 |
| Theorem 5 | VALID | Section 7 |
| Theorem 6 (a), (b), (c), (d) | VALID | Section 8 |
| Corollary 7 | VALID | Section 8 |

**Idea of the main proof.** On the Laplace transform side let ζ_j = z + iλ_j. For x in the simplex let m_x(z) be the weighted harmonic mean of ζ_1, …, ζ_n.
(1) F ↦ F∘m_x is a contraction of the Hardy space of the right half plane, and it is causal, because Re m_x(z) ≥ Re z. (2) A projective change of variables in
the simplex turns the average over x of m_x^n W(m_x) into Π ζ_j times the average of W(z + iλ_y); so the average S of the composition operators maps the
functional q ↦ q(0) on polynomials to the functional p ↦ p(0) on H_Λ. (3) Hence the dual norm for H_Λ is at most the dual norm for polynomials (Theorem 1), and
the transpose of S maps p·1_(0,b) to the polynomial q of Theorem 2.

## 0. Conventions

* ℂ_+ = {Re z > 0}. Δ = {x ∈ ℝ^n : x_j ≥ 0, Σ x_j = 1} with the uniform probability measure dx (n = 1: a point mass at x = 1).
* For f ∈ L²(0,∞) put f^(z) = ∫_0^∞ f(t) e^{−tz} dt, Re z > 0. By the Paley–Wiener theorem f ↦ f^ is a linear bijection from L²(0,∞) onto H²(ℂ_+), the space
  of analytic F on ℂ_+ with ‖F‖² = sup_{σ>0} (1/2π)∫_ℝ |F(σ+iη)|² dη < ∞, and ‖f^‖² = ∫_0^∞ |f|². Every F ∈ H²(ℂ_+) is the Poisson integral of its
  boundary function F* ∈ L²(iℝ), and (1/2π)∫_ℝ |F*(iη)|² dη = ‖F‖².
* μ_j = iλ_j. The hypothesis Im λ_j ≤ 0 means Re μ_j ≥ 0. L(z) = Π_{j=1}^n (z + μ_j). H_Λ is spanned by the functions t^k e^{μt}, μ = iλ, λ ∈ Λ,
  0 ≤ k < mult(λ); it is the space of all solutions of L(−d/dt)p = Π_j (μ_j − d/dt) p = 0.
* All pairings ∫ f g dt are bilinear (no complex conjugation).

## 1. Composition operators

**Lemma 1.** Let m : ℂ_+ → ℂ_+ be analytic with Re m(z) ≥ Re z for all z ∈ ℂ_+. If F ∈ H²(ℂ_+), then F∘m ∈ H²(ℂ_+) and ‖F∘m‖ ≤ ‖F‖.

Proof. Let U(σ+iη) = (1/π)∫_ℝ σ/(σ²+(η−s)²) |F*(is)|² ds. This is a nonnegative harmonic function in ℂ_+, and |F|² ≤ U by the Cauchy–Schwarz inequality for the
Poisson kernel (a probability density). V = U∘m is nonnegative, harmonic and continuous in ℂ_+, and |F∘m|² ≤ V. Fix σ > 0. For real X > σ
  (1) V(X) ≥ (1/π) ∫_ℝ (X−σ)/((X−σ)²+η²) V(σ+iη) dη.
Indeed let φ be continuous with compact support on the line Re z = σ, 0 ≤ φ ≤ V. The Poisson integral Pφ in {Re z > σ} has boundary values φ and tends to 0 at
infinity. So V − Pφ is harmonic in {Re z > σ} and its lower limits at the boundary and at infinity are ≥ 0; by the minimum principle V ≥ Pφ. Let φ increase to V
on the line and use monotone convergence. Now multiply (1) by π(X−σ) and let X → ∞. By Fatou's lemma ∫_ℝ V(σ+iη) dη ≤ liminf π(X−σ)V(X). On the other hand
m(X) = ξ + iη' with ξ ≥ X, so
  π(X−σ)V(X) = (X−σ) ∫ ξ/(ξ²+(η'−s)²) |F*(is)|² ds ≤ ((X−σ)/ξ) ∫ |F*(is)|² ds ≤ ∫ |F*(is)|² ds.
Therefore (1/2π)∫|F(m(σ+iη))|² dη ≤ (1/2π)∫V(σ+iη) dη ≤ (1/2π)∫|F*(is)|² ds = ‖F‖² for every σ > 0. ∎

**Lemma 2.** Let Re μ_j ≥ 0 and, for x ∈ Δ and z ∈ ℂ_+, let m_x(z) = ( Σ_j x_j/(z+μ_j) )^{−1}.
(i) m_x(z) is well defined, analytic in z, continuous in (x,z), and Re m_x(z) ≥ Re z.
(ii) There is a linear operator S on L²(0,∞) with (Sf)^(z) = ∫_Δ f^(m_x(z)) dx for Re z > 0, and
  (2) ∫_0^a |Sf|² dt ≤ ∫_0^a |f|² dt for every f ∈ L²(0,∞) and every 0 < a ≤ ∞.

Proof. (i) Let c = Re z > 0, ω_j = 1/(z+μ_j), ω = Σ x_j ω_j. Then Re ω_j = Re(z+μ_j)|ω_j|² ≥ c|ω_j|² > 0, so Re ω > 0 and, by convexity of |·|²,
Re ω ≥ c Σ x_j|ω_j|² ≥ c|ω|². Hence ω ≠ 0 and Re m_x(z) = Re(1/ω) = Re ω/|ω|² ≥ c. Analyticity and continuity are clear.
(ii) Let F = f^ and G(z) = ∫_Δ F(m_x(z)) dx. The integrand is continuous on Δ×ℂ_+ and analytic in z, so G is analytic. By Cauchy–Schwarz
|G(z)|² ≤ ∫_Δ |F(m_x(z))|² dx, and by Tonelli and Lemma 1, (1/2π)∫_ℝ|G(σ+iη)|² dη ≤ ∫_Δ ‖F∘m_x‖² dx ≤ ‖F‖² for all σ > 0. So G ∈ H²(ℂ_+), G = (Sf)^ for a unique
Sf ∈ L²(0,∞), S is linear and ‖Sf‖ ≤ ‖f‖; this is (2) for a = ∞. Let a < ∞, f = f_1 + f_2 with f_1 = f·1_(0,a). Then f_2^(z) = e^{−az}H(z) with
H = (f_2(·+a))^ ∈ H²(ℂ_+), so (Sf_2)^(z) = e^{−az}K(z), K(z) = ∫_Δ e^{−a(m_x(z)−z)} H(m_x(z)) dx. By (i) |e^{−a(m_x(z)−z)}| ≤ 1, so |K(z)|² ≤ ∫_Δ|H(m_x(z))|² dx and
K ∈ H²(ℂ_+) as before, K = k^ with k ∈ L²(0,∞). Therefore Sf_2(t) = k(t−a) for t > a and Sf_2 = 0 on (0,a). So Sf = Sf_1 on (0,a) and
∫_0^a|Sf|² ≤ ‖Sf_1‖² ≤ ‖f_1‖² = ∫_0^a|f|². ∎

(Remark, not used: for real λ_j the map η ↦ m_x(iη)/i = (Σ x_j/(η+λ_j))^{−1} is one of Boole's transformations η + const − Σ p_k/(η−a_k), p_k ≥ 0, which preserve
Lebesgue measure on ℝ; so then every single operator F ↦ F∘m_x is an isometry, and S is an average of isometries.)

## 2. A projective change of variables in the simplex

**Lemma 3.** Let ζ_1, …, ζ_n ∈ ℂ_+ and let W be an entire function. Then
  (3) ∫_Δ (Σ_j x_j/ζ_j)^{−n} W( (Σ_j x_j/ζ_j)^{−1} ) dx = ζ_1ζ_2⋯ζ_n ∫_Δ W( Σ_j y_jζ_j ) dy.

Proof. For u ∈ (0,∞)^n write |u| = Σ u_j. In the coordinates u = sx, s = |u|, x ∈ Δ, Lebesgue measure is du = s^{n−1}/(n−1)! ds dx (dx is the uniform probability
measure; the constant follows from ∫_{(0,∞)^n} e^{−|u|} du = 1). First let all ζ_j be positive and a_j = 1/ζ_j. For a continuous function φ on Δ, the substitution
u_j = a_jv_j, v = sx, gives (with ax = (a_1x_1, …, a_nx_n))
  ∫_Δ φ(y) dy = ∫_{(0,∞)^n} φ(u/|u|) e^{−|u|} du = Π a_j ∫_{(0,∞)^n} φ(av/|av|) e^{−|av|} dv
   = Π a_j ∫_Δ φ(ax/|ax|) ∫_0^∞ s^{n−1}/(n−1)! e^{−s|ax|} ds dx = Π a_j ∫_Δ φ(ax/|ax|) |ax|^{−n} dx.
Take φ(y) = W(Σ y_jζ_j). For y = ax/|ax| we have Σ y_jζ_j = Σ x_j/|ax| = 1/|ax|, and |ax| = Σ x_j/ζ_j. This is (3) for positive ζ_j. For fixed x ∈ Δ and
ζ ∈ ℂ_+^n the number Σ x_j/ζ_j has positive real part; so both sides of (3) are integrals over a compact set of functions which are continuous in (x,ζ) and
analytic in each ζ_j ∈ ℂ_+; hence both sides are analytic in each variable ζ_j ∈ ℂ_+. They agree on (0,∞)^n, and by the identity theorem, applied in one variable
after the other, on ℂ_+^n. ∎

## 3. Transplantation of functionals

**Proposition 4.** Let Re μ_j ≥ 0, b > 0, c ∈ ℂ, and let g_0 ∈ L²(0,b), extended by 0 to (0,∞), satisfy
  (4) ∫_0^b t^k g_0(t) dt = c·δ_{k0} for 0 ≤ k ≤ n − 1.
Then g = Sg_0 (S from Lemma 2) vanishes a.e. on (b,∞), and ∫_0^b g(t)p(t) dt = c·p(0) for every p ∈ H_Λ.

Proof. Put w(t) = ∫_0^t (t−s)^{n−1}/(n−1)! g_0(s) ds − c t^{n−1}/(n−1)!, t ≥ 0. For t ≥ b expand (t−s)^{n−1} by the binomial theorem; by (4) the integral equals
c t^{n−1}/(n−1)!, so w = 0 on [b,∞). Moreover w ∈ C^{n−1}[0,∞), w^{(n−1)}(t) = ∫_0^t g_0 − c is absolutely continuous, w^{(n)} = g_0 a.e., and
w^{(k)}(0) = 0 for k ≤ n−2, w^{(n−1)}(0) = −c. Put μ_y = Σ y_jμ_j, h(t) = ∫_Δ e^{−tμ_y} dy (a smooth function, h(0) = 1) and v = hw. Then v = 0 on [b,∞),
v ∈ C^{n−1}[0,∞), v^{(n−1)} is absolutely continuous, v^{(n)} ∈ L²(0,b), and by the Leibniz rule
  (5) v^{(k)}(0) = 0 for k ≤ n−2, v^{(n−1)}(0) = −c, v^{(k)}(b) = 0 for k ≤ n−1.

Claim: Sg_0 = L(d/dt)v a.e. on (0,∞). Let W(z) = w^(z) = ∫_0^b w(t)e^{−tz} dt, an entire function. Integrating by parts n times, for Re z > 0,
g_0^(z) = (w^{(n)})^(z) = z^nW(z) − w^{(n−1)}(0) = c + z^nW(z). By Lemma 2 and by Lemma 3 with ζ_j = z + μ_j (so Σ y_jζ_j = z + μ_y, Π ζ_j = L(z)),
  (Sg_0)^(z) = ∫_Δ [c + m_x(z)^n W(m_x(z))] dx = c + L(z) ∫_Δ W(z+μ_y) dy = c + L(z) ∫_0^b w(t)h(t)e^{−tz} dt = c + L(z) v^(z).
On the other hand L is monic of degree n, so (5) and integration by parts give (L(d/dt)v)^(z) = L(z)v^(z) − v^{(n−1)}(0) = L(z)v^(z) + c. Both functions are in
L²(0,∞) and have the same Laplace transform in ℂ_+, so they coincide a.e. This proves the claim, and therefore g = 0 a.e. on (b,∞).

Finally let p ∈ H_Λ. By (5), integration by parts gives ∫_0^b v^{(k)}p dt = (−1)^k∫_0^b v p^{(k)} dt for k ≤ n−1 and
∫_0^b v^{(n)}p dt = −v^{(n−1)}(0)p(0) + (−1)^n∫_0^b v p^{(n)} dt = c p(0) + (−1)^n∫_0^b v p^{(n)} dt. Hence
∫_0^b g p dt = ∫_0^b (L(d/dt)v) p dt = c p(0) + ∫_0^b v·(L(−d/dt)p) dt = c p(0), because L(−d/dt)p = 0. ∎

## 4. Theorem 1

*The formula for κ_n.* The functions e_k(t) = ((2k+1)/(b−a))^{1/2} P_k((2t−a−b)/(b−a)), 0 ≤ k < n, are an orthonormal basis of 𝒫_{n−1} in L²(a,b), and
e_k(0)² = (2k+1)/(b−a)·P_k((b+a)/(b−a))² because P_k(−s) = (−1)^kP_k(s). Let g_*(t) = Σ_k e_k(0)e_k(t). Then ∫_a^b q g_* dt = q(0) for all q ∈ 𝒫_{n−1}, and
by Cauchy–Schwarz sup |q(0)|²/∫_a^b|q|² = ‖g_*‖²_{L²(a,b)} = Σ_k e_k(0)² = κ_n(a,b), attained for q = g_*.

*The inequality.* Let g_0 = g_*·1_(a,b) ∈ L²(0,b). It satisfies (4) with c = 1, and ‖g_0‖² = κ_n(a,b). Let g = Sg_0. By (2) with this a (if a > 0),
∫_0^a|g|² ≤ ∫_0^a|g_0|² = 0; by Proposition 4, g = 0 on (b,∞) and ∫_a^b g p dt = p(0) for p ∈ H_Λ; by (2) with a = ∞, ‖g‖² ≤ κ_n(a,b). So
  |p(0)|² = |∫_a^b g p dt|² ≤ ‖g‖² ∫_a^b|p|² dt ≤ κ_n(a,b) ∫_a^b |p|² dt. ∎

*Sharpness.* For λ_1 = … = λ_n = 0 we have H_Λ = 𝒫_{n−1} and p = g_* gives equality. Let now λ_1, …, λ_n be distinct real numbers, 0 < ε ≤ 1, and let q(t) = Σ_{k<n} q_kt^k be any
polynomial. By the invertibility of the Vandermonde matrix there are d_j (independent of ε for the k-th data vector) such that c_j(ε) = Σ_{k<n} ε^{−k}d_{jk} solve
Σ_j c_j(ε)(iελ_j)^k/k! = q_k for k < n; here |c_j(ε)| ≤ Cε^{−(n−1)}. Then p_ε(t) = Σ_j c_j(ε)e^{iελ_jt} satisfies
|p_ε(t) − q(t)| ≤ Σ_{k≥n} t^k ε^k/k! Σ_j|c_j(ε)||λ_j|^k ≤ C'ε, uniformly on [0,b]. With q = g_* the quotients |p_ε(0)|²/∫_a^b|p_ε|² tend to κ_n(a,b). So the constant is best
possible also for distinct real frequencies.

*Strictness.* Let the λ_j be real and not all equal and suppose that equality holds for some p ∈ H_Λ, p ≠ 0. Since p is real-analytic, ∫_a^b|p|² > 0, so p(0) ≠ 0, and the
chain of inequalities above gives ‖g‖² = κ_n(a,b) = ‖g_0‖². Let F = g_0^, F_x = F∘m_x, G = g^ = ∫_Δ F_x dx. By Lemma 1, ‖F_x‖ ≤ ‖F‖. For every z ∈ ℂ_+ the value F_x(z) is
continuous in x, the point evaluations span a dense subspace of the dual of H², and the norms are bounded; so x ↦ F_x is weakly continuous and G is its weak integral. Hence
  ∫_Δ‖F_x − G‖² dx = ∫_Δ‖F_x‖² dx − ‖G‖² ≤ ‖F‖² − ‖G‖² = 0,
so F_x = G for almost every x and, by continuity in x, for every x ∈ Δ. For the vertices of Δ this says F(z+μ_1) = … = F(z+μ_n) = G(z), z ∈ ℂ_+. Choose j, k with
τ = λ_j − λ_k ≠ 0. F is an entire function (g_0 ∈ L²(0,b)), so F(z+iτ) = F(z) for all z ∈ ℂ, τ real. By the Riemann–Lebesgue lemma F(iη) → 0 for η → ∞; by
periodicity F = 0 on iℝ, so F ≡ 0. But F(0) = ∫g_0 = 1, a contradiction. ∎
(The same argument works for Im λ_j ≤ 0, not all λ_j equal: if δ = μ_j − μ_k has Re δ > 0, then F(z) = F(z+Nδ) → 0 for N → ∞. If all λ_j = λ, Im λ < 0, then p = e^{iλt}q with a
polynomial q and |p(t)| > |q(t)| except at finitely many t > 0. So equality for some p ≠ 0 occurs exactly when all λ_j are equal to one real number.)

*The case of the interval [−1,1].* Let Λ be real, p ∈ H_Λ, R ≥ 1. The function t ↦ p(R − t) belongs to H_{−Λ}, −Λ is real, and it has the value p(R) at t = 0. Theorem 1 with
a = R − 1, b = R + 1 gives |p(R)|² ≤ ½Σ_{k<n}(2k+1)P_k(R)² ∫_{−1}^1|p|², because b − a = 2, b + a = 2R. ∎

## 5. Theorem 2

Let Re μ_j ≥ 0, b > 0, p ∈ H_Λ, and let S be the operator of Lemma 2. Let T be its transpose, i.e. the bounded operator on L²(0,∞) with
∫_0^∞(Tf)g dt = ∫_0^∞ f(Sg) dt for all f, g ∈ L²(0,∞). Then
  (6) ∫_a^∞|Tf|² dt ≤ ∫_a^∞|f|² dt for all f ∈ L²(0,∞), a ≥ 0.
Indeed, if g ∈ L²(0,∞) vanishes on (0,a), then by (2) Sg vanishes on (0,a) and ‖Sg‖ ≤ ‖g‖, so |∫_a^∞(Tf)g| = |∫_a^∞ f·Sg| ≤ (∫_a^∞|f|²)^{1/2}‖g‖; take the supremum over g.

Let f = p·1_(0,b). By (6) with a = b, Tf = 0 a.e. on (b,∞), and by (6), ∫_a^b|Tf|² ≤ ∫_a^b|p|² for all a ∈ [0,b).

Claim: on (0,b), Tf coincides a.e. with a polynomial q of degree ≤ n−1, and q(0) = p(0). Let N be the set of all g_0 ∈ L²(0,b) with ∫_0^b t^kg_0 dt = 0 for k < n. If g_0 ∈ N, then
Proposition 4 with c = 0 gives ∫_0^b(Tf)g_0 dt = ∫_0^∞ f·Sg_0 dt = ∫_0^b p·Sg_0 dt = 0. N and 𝒫_{n−1} are invariant under complex conjugation, N = (𝒫_{n−1})^⊥ in L²(0,b), and 𝒫_{n−1} is
finite-dimensional, hence closed; so Tf|_(0,b) ∈ N^⊥ = 𝒫_{n−1}. Call this polynomial q. Now let g_0 satisfy (4) with c = 1 (for example the function g_0 of Section 4 for the interval
(0,b)). Then, again by Proposition 4, q(0) = ∫_0^b q g_0 dt = ∫_0^b(Tf)g_0 dt = ∫_0^b p·Sg_0 dt = p(0). This proves the claim and the first part of Theorem 2.

*Weights.* Let ϱ ≥ 0 be nondecreasing on (0,b). For s ≥ 0 the set {t ∈ (0,b) : ϱ(t) > s} is empty or an interval with endpoints a_s and b, 0 ≤ a_s < b. By Tonelli's theorem
  ∫_0^b|q|²ϱ dt = ∫_0^∞ ∫_{ϱ>s}|q|² dt ds ≤ ∫_0^∞ ∫_{ϱ>s}|p|² dt ds = ∫_0^b|p|²ϱ dt (possibly = ∞). ∎

(Remark. The operator T has the form (−d/dt)^{−n}∘h(t)∘L(−d/dt), and q does not depend on a. For n = 2 one gets q(t) = (1 − t/b)p(0) + (t/b)h(b)p(b) with
h(b) = ∫_0^1 e^{−b(xμ_1+(1−x)μ_2)} dx. Theorem 2 also gives the inequality of Theorem 1 once more, since |p(0)|² = |q(0)|² ≤ κ_n(a,b)∫_a^b|q|² ≤ κ_n(a,b)∫_a^b|p|².)

## 6. Theorem 3 and Corollary 4

Facts on Legendre polynomials used below, for y ≥ 1: P_k(y) ≥ 1 and P_k is nondecreasing on [1,∞) (all zeros lie in (−1,1), positive leading coefficient, P_k(1) = 1);
  (7) P_k(y) = Σ_{j=0}^k C(k,j)² ((y−1)/2)^{k−j}((y+1)/2)^j;  (8) P_k(y) = (1/π)∫_0^π (y + (y²−1)^{1/2}cos θ)^k dθ ≤ (y + (y²−1)^{1/2})^k (Laplace's integral).

**Proof of (1.1).** p is continuous, so we may take I and J = [c,d] closed; let x ∈ I. For s = +1 or s = −1 the function p_s(t) = e^{Bt}p(x+st) belongs to H_{Λ'}, where Λ' consists of the
numbers sλ_j − iB, and Im(sλ_j − iB) ≤ 0. So Theorem 1 applies to p_s, and p_s(0) = p(x).
Case 1: x ≤ c. With s = +1, a = c − x, b = d − x: |p(x)|² ≤ κ_n(a,b)∫_a^b e^{2Bt}|p(x+t)|² dt ≤ e^{2B|I|}κ_n(a,b)∫_J|p|², because d − x ≤ |I|. Here b − a = |J| and
(b+a)/(b−a) = 2(d−x)/|J| − 1 ≤ 2r − 1, and P_k² is nondecreasing on [1,∞). This gives (1.1) at x. The case x ≥ d is the same with s = −1, a = x − d, b = x − c.
Case 2: c < x < d. Let ℓ_+ = d − x, ℓ_− = x − c. Theorem 1 with a = 0, b = ℓ_±, s = ±1 and κ_n(0,ℓ) = n²/ℓ (as P_k(1) = 1, Σ_{k<n}(2k+1) = n²) gives
ℓ_±|p(x)|² ≤ n²e^{2B|J|}∫_{J_±}|p|² with J_+ = [x,d], J_− = [c,x]. Adding the two inequalities,
  (9) |J||p(x)|² ≤ n²e^{2B|J|}∫_J|p|²,
and n² ≤ Σ_{k<n}(2k+1)P_k(2r−1)² since P_k(2r−1) ≥ 1. This gives (1.1) at x. ∎

**Proof of (1.2).** By (7) with y = 2r − 1, r ≥ 1: P_k(2r−1) = Σ_j C(k,j)²(r−1)^{k−j}r^j ≤ C(2k,k)r^k. Put α_k = (2k+1)C(2k,k)²16^{−k}. Then α_0 = 1, α_1 = 3/4 and
α_{k+1}/α_k = (2k+3)(2k+1)/(4(k+1)²) = (4k²+8k+3)/(4k²+8k+4) < 1, so α_k ≤ 3/4 for k ≥ 1. With N = n − 1 ≥ 1, r ≥ 1,
  Σ_{k<n}(2k+1)P_k(2r−1)² ≤ r^{2N}Σ_{k≤N}α_k16^k ≤ (4r)^{2N}[16^{−N} + (3/4)Σ_{k=1}^N 16^{−(N−k)}] = (4r)^{2N}[4/5 + 16^{−N}/5] ≤ (13/16)(4r)^{2N},
since (3/4)(1−16^{−N})/(1−1/16) = (4/5)(1−16^{−N}). As 13/16 < 49/60, (1.1) and ∫_J|p|² ≤ |J| sup_J|p|² give (1.2), even with 13/16 in place of 49/60. ∎

**The constant A_n.** Upper bound: (1.2) with B = 0 says that the inequality holds with A = 4(49/60)^{1/(2(n−1))}; so A_n is at most this number, which is < 4. Lower bound: let r > 1,
J = [−1,1], I = [−1,2r−1], so |I|/|J| = r, and let q = T_{n−1} be the Chebyshev polynomial. sup_J|q| = 1 and sup_I|q| = T_{n−1}(2r−1). By the approximation in Section 4 (Sharpness)
there are sums of n exponentials with distinct real frequencies which converge to q uniformly on I. So T_{n−1}(2r−1) ≤ (A_nr)^{n−1}. Since T_{n−1}(y) = 2^{n−2}y^{n−1}(1+o(1)) for
y → ∞, dividing by r^{n−1} and letting r → ∞ gives 2^{n−2}2^{n−1} = 4^{n−1}/2 ≤ A_n^{n−1}, i.e. A_n ≥ 4·2^{−1/(n−1)}. Both bounds tend to 4 and A_n < 4 for every n, so
sup_n A_n = lim_n A_n = 4. (For n = 2, Corollary 7 gives A_2 = 2, the lower bound.) ∎

**Corollary 4.** (a) is (9) with B = 0, together with (1.1) with r = 1 at the end points of J. The constant n² is attained for Λ = (0,…,0), J = [0,1] (at the point t = 0, κ_n(0,1) = n²), and by Section 4
it cannot be improved for distinct real frequencies. (b) Put y = 2r − 1; then (y²−1)^{1/2} = 2(r²−r)^{1/2}, so by (8) P_k(2r−1) ≤ ρ(r)^k, ρ(r) ≥ 1, and (1.1) with B = 0 gives
sup_I|p|² ≤ Σ_{k<n}(2k+1)ρ(r)^{2(n−1)} sup_J|p|² = n²ρ(r)^{2(n−1)}sup_J|p|². (c) f(x) = Σ b_je^{iλ_jx} with λ_j = −iμ_j, Im λ_j = −Re μ_j ≤ 0. Theorem 1 on (a,a+1), where (b+a)/(b−a) = 2a + 1,
and (8) give |f(0)|² ≤ Σ_{k<n}(2k+1)P_k(2a+1)² max_{[a,a+1]}|f|² ≤ n²ρ^{2(n−1)}max_{[a,a+1]}|f|² with ρ = 2a + 1 + 2(a²+a)^{1/2} = (√a + √(a+1))² = e^{2 arsinh √a} ≤ e^{2√a}. Hence
|f(0)| ≤ n e^{2(n−1)√a}max_{[a,a+1]}|f|. ∎

## 7. Theorem 5

Let 𝔻 be the unit disc, w_j = 1/z_j (|w_j| ≤ 1), and ‖Σγ_kz^k‖² = Σ|γ_k|² the norm of H²(𝔻).

*Step 1 (the functional for polynomials).* Since N ≥ n, (Σ_{k=m+1}^{m+N}|q(k)|²)^{1/2} is a Hilbert norm on 𝒫_{n−1}. By the Riesz theorem there is q_* ∈ 𝒫_{n−1} with
q(0) = Σ_k q(k)·conj(q_*(k)) for all q ∈ 𝒫_{n−1}, and κ = Σ_k|q_*(k)|². Put γ_k = conj(q_*(k)) and Γ(ζ) = Σ_{k=m+1}^{m+N}γ_kζ^k, so ‖Γ‖² = κ. For i < n take
q(k) = C(k,i) = k(k−1)⋯(k−i+1)/i!: Γ^{(i)}(1)/i! = Σ_kγ_kC(k,i) = C(0,i) = δ_{i0}. So 1 − Γ has a zero of order ≥ n at 1, and 1 − Γ(ζ) = (1−ζ)^nV(ζ) with a polynomial V of
degree ≤ m + N − n.

*Step 2 (subordination).* For |z| < 1 let ω_j = 1 − w_jz and φ_x(z) = 1 − (Σ_j x_j/ω_j)^{−1}, x ∈ Δ. For ω ≠ 0: |ω−1| < 1 ⇔ |ω|² < 2Re ω ⇔ Re(1/ω) > ½. Since |ω_j − 1| < 1, we get
Re Σx_j/ω_j > ½ and so |φ_x(z)| < 1. φ_x is analytic in 𝔻, continuous in (x,z), φ_x(0) = 0. Littlewood's subordination principle gives ‖Γ∘φ_x‖ ≤ ‖Γ‖. (Proof: |Γ|² ≤ U in 𝔻, U the
Poisson integral of |Γ|² on the unit circle; for ρ < 1 the mean value of |Γ∘φ_x|² on |z| = ρ is at most the mean value of the harmonic function U∘φ_x, which is U(φ_x(0)) = U(0) = ‖Γ‖².)
Let Γ~(z) = ∫_ΔΓ(φ_x(z)) dx. By Cauchy–Schwarz and Tonelli, ‖Γ~‖² ≤ ∫_Δ‖Γ∘φ_x‖² dx ≤ κ.

*Step 3 (Γ~ is a polynomial with Γ~(z_j) = 1).* By Lemma 3 with ζ_j = ω_j ∈ ℂ_+ and W(s) = V(1−s), and since 1 − Σy_jω_j = z·w_y, w_y = Σy_jw_j,
  1 − Γ~(z) = ∫_Δ(1−φ_x(z))^nV(φ_x(z)) dx = Π_j(1 − w_jz)·∫_ΔV(z w_y) dy, |z| < 1.
The last integral is a polynomial in z of degree ≤ m+N−n. So Γ~ is a polynomial of degree ≤ m + N and Γ~(z_j) = 1 for every j. Since |φ_x(z)| ≤ |z| (Schwarz lemma) and
Γ(ζ) = O(ζ^{m+1}), also Γ~(z) = O(z^{m+1}). So Γ~(z) = Σ_{k=m+1}^{m+N}γ~_kz^k and Σ|γ~_k|² ≤ κ.

*Step 4.* S_0 = Σ_jb_j = Σ_jb_jΓ~(z_j) = Σ_{k=m+1}^{m+N}γ~_kS_k, and Cauchy–Schwarz gives |S_0|² ≤ κΣ_{k=m+1}^{m+N}|S_k|². ∎
(κ is the exact constant in the confluent case z_1 = … = z_n = 1, where the sequences S_k are the values q(k) of polynomials of degree < n; as in Section 4 it is approached by distinct z_j on the
unit circle. The coefficients of ∫_ΔV(z w_y)dy are v_k h_k(w)/C(n+k−1,k) with the complete symmetric polynomials h_k; I checked the construction numerically with this formula.)

## 8. Theorem 6 and Corollary 7

Notation: Φ(r) = Σ_{k<n}(2k+1)P_k(2r−1)², r ≥ 1; Ψ(T,δ) = δ/Φ(T/δ) = 1/κ_n(T−δ,T) for 0 < δ ≤ T, and Ψ(T,0) = 0 for T ≥ 0. (X) says ∫_E|p|² ≥ Ψ(T,δ)|p(x)|². Φ ≥ 1, so Ψ(T,δ) ≤ δ, and Ψ is
continuous on {0 ≤ δ ≤ T, T > 0}.

**Lemma 5.** (i) Ψ(T,δ) is nonincreasing in T. (ii) Ψ(T_1+T_2, δ_1+δ_2) ≤ Ψ(T_1,δ_1) + Ψ(T_2,δ_2) for 0 ≤ δ_i ≤ T_i.

Proof. (i) Φ is nondecreasing. (ii) We may assume T_i > 0. Ψ(T,δ) = T·D(δ/T) with D(δ) = Ψ(1,δ), so it is enough that D is convex on [0,1] (then the left side is
(T_1+T_2)D(Σ_i (T_i/(T_1+T_2))·δ_i/T_i) ≤ Σ_iT_iD(δ_i/T_i)). Let c_k = 2k+1, S_1 = Σ_{k<n}c_kP_k, S_2 = Σ_{k<n}c_kP_k², y = 2/δ − 1 ≥ 1, so D(δ) = δ/S_2(y). Let q_δ = g_*/g_*(0) with g_* from Section 4 for
the interval (1−δ,1). Then q_δ(0) = 1, ∫_{1−δ}^1q_δ² = D(δ), and q_δ(1−δ) = Σc_kP_k(−y)P_k(−1)/S_2(y) = S_1(y)/S_2(y). By minimality D(δ') ≤ ∫_{1−δ'}^1q_δ² = D(δ) + ∫_{1−δ'}^{1−δ}q_δ² for δ' ∈ (0,1].
D is differentiable (a rational function without poles in (0,1]); letting δ' → δ from both sides, D'(δ) = q_δ(1−δ)² = (S_1(y)/S_2(y))². So it suffices that S_2/S_1 is nondecreasing on [1,∞), because
y decreases when δ increases, and D(δ) ≤ δ → 0 = D(0). Put ℓ_k = P_k'/P_k on [1,∞). Then, after symmetrization in (k,j),
  S_2'S_1 − S_2S_1' = ½Σ_{k,j}c_kc_jP_kP_j[ℓ_k(2P_k − P_j) + ℓ_j(2P_j − P_k)].
The zeros of P_{k−1} and P_k interlace and lie in (−1,1): ξ_{k,1} < ξ_{k−1,1} < ξ_{k,2} < … < ξ_{k−1,k−1} < ξ_{k,k}. So for y ≥ 1, ℓ_k(y) = Σ_i1/(y−ξ_{k,i}) ≥ Σ_{i=1}^{k−1}1/(y−ξ_{k,i+1}) ≥ ℓ_{k−1}(y) ≥ 0, and
P_k/P_{k−1} is nondecreasing on [1,∞) with value 1 at 1, so P_k ≥ P_{k−1}. Hence for k ≥ j: ℓ_k(2P_k−P_j) + ℓ_j(2P_j−P_k) ≥ ℓ_j(2P_k − P_j + 2P_j − P_k) = ℓ_j(P_k+P_j) ≥ 0. ∎

**Lemma 6.** Let ϱ : [0,T] → [0,1] be measurable, ∫_0^Tϱ = δ > 0, q ∈ 𝒫_{n−1}. Then ∫_0^T|q|²ϱ dt ≥ Ψ(T,δ)|q(0)|².

Proof. Let q(0) ≠ 0 and q(t) = q(0)Π_{j=1}^d(1 − s_jt), s_j ∈ ℂ, d ≤ n−1. For 0 ≤ t ≤ T: |1−s_jt| ≥ |1−σ_jt|, σ_j = Re s_j. If σ_j ≤ 1/T, then 1−σ_jt ≥ 1−t/T ≥ 0; put τ_j = T. If σ_j > 1/T, put τ_j = 1/σ_j ∈ (0,T).
So |q(t)| ≥ |q(0)|Π_j|1−t/τ_j| on [0,T], 0 < τ_j ≤ T. Let φ(t) = T − ∫_t^Tϱ(s) ds, t ∈ [0,T]. φ is nondecreasing, |φ(t)−φ(t')| ≤ |t−t'|, φ(t) ≥ t, φ([0,T]) = [T−δ,T], and φ transports the measure ϱdt to Lebesgue
measure on [T−δ,T] (for s ∈ [T−δ,T] let t_s be the largest t with φ(t) = s; then the mass of {φ > s} = (t_s,T] is ∫_{t_s}^Tϱ = T − s). Therefore |1−t/τ_j| = |τ_j−t|/τ_j ≥ |φ(τ_j)−φ(t)|/φ(τ_j) = |1 − φ(t)/φ(τ_j)|.
With Q(s) = Π_j(1 − s/φ(τ_j)) ∈ 𝒫_{n−1}, Q(0) = 1, we get
∫_0^T|q|²ϱ dt ≥ |q(0)|²∫_0^T|Q(φ(t))|²ϱ(t) dt = |q(0)|²∫_{T−δ}^T|Q|² ds ≥ |q(0)|²/κ_n(T−δ,T) = Ψ(T,δ)|q(0)|². ∎

**Theorem 6 (a).** Let q ∈ 𝒫_{n−1}, E_+ = {t−x : t ∈ E, t > x} ⊂ [0,T−x], E_− = {x−t : t ∈ E, t < x} ⊂ [0,x], δ_± = |E_±|. Lemma 6 for q(x±t) and ϱ = 1_{E_±} (nothing to prove if δ_± = 0), and Lemma 5 (ii), give
∫_E|q|² ≥ (Ψ(T−x,δ_+) + Ψ(x,δ_−))|q(x)|² ≥ Ψ(T,δ)|q(x)|². ∎

**Theorem 6 (d).** Theorem 2 with b = T gives q ∈ 𝒫_{n−1} with q(0) = p(0) and ∫_0^T|q|²ϱ ≤ ∫_0^T|p|²ϱ. By Lemma 6, ∫_0^T|q|²ϱ ≥ Ψ(T,δ)|q(0)|². ∎

**Theorem 6 (c).** Assume (X) for the given n in the case (H): x = 0, |p(t)| < |p(0)| for 0 < t ≤ T (all real Λ, all E ⊂ [0,T], all T). Let Λ, E, T, p ≠ 0 be general and M = max_{[0,T]}|p|. It suffices to show
∫_E|p|² ≥ Ψ(T,δ)M². If |p| is constant on [0,T], this holds because Ψ(T,δ) ≤ δ. Otherwise |p|² is a non-constant real-analytic function, so |p| = M only at finitely many points x_1 < … < x_m of [0,T]. They divide
[0,T] into intervals [0,x_1], [x_1,x_2], …, [x_m,T] (omit intervals of length 0). Let T_i be their lengths and δ_i the measures of the parts E_i of E in them. Claim: ∫_{E_i}|p|² ≥ Ψ(T_i,δ_i)M². This is trivial if
δ_i = 0. For [x_m,T] it is (H) for p(x_m+t), for [0,x_1] it is (H) for p(x_1−t) ∈ H_{−Λ}. For [x_i,x_{i+1}] use (H) for p(x_i+t) on [0,T_i−ε] with E_i∩[x_i,x_{i+1}−ε], and let ε → 0 (Ψ is continuous). Adding the
claims, Lemma 5 (ii) gives ∫_E|p|² ≥ Σ_iΨ(T_i,δ_i)M² ≥ Ψ(T,δ)M². ∎

**A fact for n = 2.** (F) Let Λ = (λ_1,λ_2), λ_1 ≠ λ_2 real, p = c_1e^{iλ_1t}+c_2e^{iλ_2t}, f = |p|², T > 0 and f(t) < f(0) for 0 < t < T. Then f(t) = A + R cos(τt+θ), τ = |λ_1−λ_2|, R > 0, 0 ≤ θ < π, and with
t_0 = (π−θ)/τ: T ≤ 2t_0 ≤ 2π/τ, and on [0,T] f is a strictly increasing function of |t−t_0|. Indeed f = |c_1|²+|c_2|²+2Re(c_1·conj(c_2)·e^{i(λ_1−λ_2)t}) has this form with some R ≥ 0, θ ∈ (−π,π]; R > 0 since f is not
constant; f'(0) ≤ 0 gives θ ∈ [0,π], and θ = π is impossible because then f(0) would be the minimum. f(t_0+s) = A − R cos(τs) is even in s and strictly increasing for 0 ≤ s ≤ π/τ. If T > 2t_0, then f(2t_0) = f(0) with
0 < 2t_0 < T, a contradiction. ∎

**Theorem 6 (b).** By (c) let x = 0, |p(t)| < |p(0)| for 0 < t ≤ T. If λ_1 = λ_2, then |p| = |q| with q ∈ 𝒫_1 and (a) applies. Let λ_1 ≠ λ_2, f = |p|² and use (F). Let J = [t_0−δ/2, t_0+δ/2] if t_0+δ/2 ≤ T, and J = [T−δ,T]
otherwise. In the first case T ≤ 2t_0 gives δ/2 ≤ T/2 ≤ t_0, so J ⊂ [0,T], and f ≥ max_Jf on [0,T]∖J because J = {|t−t_0| ≤ δ/2}. In the second case T−t_0 < δ/2 < t_0−(T−δ), so |t−t_0| ≤ t_0−(T−δ) for t ∈ J, and |t−t_0| > t_0−(T−δ)
for 0 ≤ t < T−δ; so again f ≥ max_Jf on [0,T]∖J. As |J| = |E| = δ, ∫_Ef − ∫_Jf = ∫_{E∖J}f − ∫_{J∖E}f ≥ (|E∖J|−|J∖E|)max_Jf = 0. Write J = [a,b], b ≤ T, b−a = δ. By Theorem 1 and Lemma 5 (i),
∫_Ef ≥ ∫_Jf ≥ |p(0)|²/κ_2(a,b) = Ψ(b,δ)|p(0)|² ≥ Ψ(T,δ)|p(0)|². ∎

**Corollary 7.** Let n = 2, Λ real, I = [0,T], E ⊂ I measurable, |E| = δ > 0, M = max_I|p| > 0, m = sup_E|p|. If |p| is constant on I, then M = m and 2T/δ − 1 ≥ 1. Otherwise divide I at the finitely many points
where |p| = M, as in the proof of (c), with lengths T_i and measures δ_i of the parts of E. Since Σ T_i = T, Σ δ_i = δ, there is an i with δ_i > 0 and T_i/δ_i ≤ T/δ. After a translation, or a reflection for the interval
[0,x_1], we have a function p~ ∈ H_{±Λ} on [0,T_i] with |p~(0)| = M, |p~(t)| < M for 0 < t < T_i, and a set E~ ⊂ [0,T_i], |E~| = δ_i, with |p~| ≤ m on E~. (The value |p~(0)| = M is obtained at an end point x_i which lies in
the interval.) It is enough to prove M ≤ (2T_i/δ_i − 1)m. If m = M this is clear. Let m < M.
Case λ_1 ≠ λ_2. By (F) for f = |p~|² on [0,T_i], the set {t ∈ [0,T_i] : f(t) ≤ m²} is an interval [a,b]; it contains E~, so b − a ≥ δ_i; 0 < a because f(0) = M² > m²; and b ≤ T_i ≤ 2π/τ. Let y = τ/2, ν = (λ_1+λ_2)/2
(with the signs of p~), so p~(t) = e^{iνt}(α cos yt + β sin yt), and
  sin(y(b−a))·α = sin(yb)·e^{−iνa}p~(a) − sin(ya)·e^{−iνb}p~(b).
Since 0 < ya < yb ≤ π, we have sin ya, sin yb ≥ 0 and sin(y(b−a)) > 0, cos(y(b−a)/2) > 0. Hence, with |p~(a)|, |p~(b)| ≤ m,
  M = |α| ≤ m(sin yb + sin ya)/sin(y(b−a)) = m·sin(y(a+b)/2)/sin(y(b−a)/2) ≤ m(a+b)/(b−a),
because s ↦ (sin s)/s is decreasing on (0,π] and 0 < y(b−a)/2 < y(a+b)/2 < π. Finally (a+b)/(b−a) = 2b/(b−a) − 1 ≤ 2T_i/δ_i − 1.
Case λ_1 = λ_2. |p~| = |q| with q ∈ 𝒫_1 not constant; |q|² is a convex quadratic polynomial, so {t ∈ [0,T_i] : |q| ≤ m} = [a,b] with b−a ≥ δ_i, a > 0, and q(0) = (b q(a) − a q(b))/(b−a) gives M ≤ m(a+b)/(b−a) as before.
*Best possible:* q(t) = (2T−δ−2t)/δ, E = [T−δ,T]: sup_E|q| = 1, q(0) = 2T/δ − 1. (Λ = (0,0); by Section 4 also approximable by distinct real frequencies.) ∎

**All proofs above were complete and saved at the time printed here:**
Tuesday 29 December 2026, 03:32 PM PT (level 1; the file constructor_A.md and all other project files were not opened before this time).

## 9. Comparison with `constructor_A.md`

Opened at 3:38 PM PT, after the proofs above were complete and saved (md5 of my report at that moment: a53a947475f980bed34118f33cdda4e5).
md5 of `constructor_A.md` as read: **b6cad8c8328bf46e2d131c0fa269ee8d**. I read the whole file and checked every step of its Sections 3–7. **No error found.**

**Main point.** Both proofs have the same core: average, over the simplex with uniform measure, the compositions of the transform of the extremal polynomial functional with
m_θ(s) = (Σθ_j/(s−λ_j))^{−1}; these compositions do not increase the H² norm, and the average is entire and equals 1 at the frequencies. (Dictionary: s = iz, their ℂ_+ = {Im s > 0} is my {Re z > 0}, their 𝒞 is my S,
their h, F, F_Λ are my g_0, g_0^, (Sg_0)^.) The technical steps are different:

| step | constructor_A.md | here |
|---|---|---|
| mean of m_θ^k over the simplex | Lemma 2 (Feynman) for all powers k ≥ n with complete symmetric polynomials; the power series of F is integrated term by term | Lemma 3: projective change of variables, for m^nW(m) with W entire, first ζ_j > 0, then the identity theorem |
| Im m_θ(s) ≥ Im s | Lemma 1 (i), the same argument | Lemma 2 (i) |
| the H² bound | (3.5): contour integral ∫Im(−1/(m_θ−t)) dx = π; uses m_θ(s) = s + O(1) at ∞ (Lemma 1 (ii)) | Lemma 1: majorant V = U∘m, minimum principle and X → ∞; uses only Re m(z) ≥ Re z |
| support in [a,b] | growth of F_Λ in both half planes ((3.4) also for \|s\| > 3L in the lower half plane) and Paley–Wiener | explicit formula Sg_0 = L(d/dt)(hw), so support in [0,b]; (0,a) by causality. Their Remark 2 is the same formula (not used there) |
| value at the frequencies | F_Λ − 1 is divisible by Π(s−λ_j) | integration by parts, L(−d/dt)p = 0 |
| strictness | variance identity and Boole's measure preserving map on the real line | equality in Minkowski/Jensen, vertices of the simplex, periodicity of F, Riemann–Lebesgue; covers also Im λ_j ≤ 0 |
| Theorem 2 | 𝒞 is a causal contraction; q is the function representing h ↦ ∫(𝒞h)p | the same duality, written with the transpose T of S |
| (1.1), Corollary 4 | the same (Case 1/Case 2, factor e^{Bt}, Laplace's integral) | the same |
| (1.2) | c_k ≤ 1, c_{n−1} ≤ ¾, geometric series: 49/60 = ¾ + 1/15 | c_k ≤ ¾ for k ≥ 1: 13/16 (slightly better) |
| Theorem 5 | Feynman's formula in powers of 1−u, Littlewood | Lemma 3 with ζ_j = 1−w_jz, Littlewood |
| convexity/subadditivity lemma | Lemma 3 there, the same computation | Lemma 5 |
| Theorem 6 (a) | the minimizing polynomial has n−1 zeros in (0,T); these are moved by φ | arbitrary q; each factor is first replaced by a real one with zero in (0,T], then the zeros are moved by φ; for densities ϱ |
| Theorem 6 (b) | pointwise bound \|p(t)\| ≥ \|1−t/z\| on [0,T], then (a) (shorter than mine) | bathtub principle: the optimal E is an interval, then Theorem 1 |
| Theorem 6 (c) | cut at the set {\|p\| ≥ \|p(0)\|} | cut at the maximum points of \|p\| |
| Theorem 6 (d) | (a) for the level sets of ϱ and Jensen's inequality | Lemma 6 (the density version of (a)) |
| Corollary 7 | \|p\| ≥ \|1−t/z\| and Remez' inequality for degree 1 | two-point formula with sines on a sublevel interval |

**What I checked in `constructor_A.md`, step by step.**

* 3.1, (3.1), (3.2): correct. 3.2: the points v_j lie in an open half plane for s ∈ 𝒟 (c = i, respectively c = s); Lemma 1 (i), (ii) (|s|/(|s|−L) ≤ 3/2 for |s| ≥ 3L): correct.
* Lemma 2: the homogeneity (both sides have degree −k), the case k = n, the choice of a small real x and the comparison of coefficients C(n−1+l, n−1): correct. 3.3: number of monomials C(k−1,n−1), convergence, (3.4) on
  all of 𝒟: correct; F_Λ is defined by the series, so the essential singularities of single terms F∘m_θ do no harm.
* (3.5): g(s) = −1/s + O(|s|^{−2}) in ℂ_+ for fixed θ, t; the orientation of the arc and the value iπ are right; Tonelli is applied to nonnegative functions. (3.6): Fatou. Correct.
* 3.5: the estimate in the lower half plane uses |Im m_θ(s)| ≤ |Im s| + 3L only, and that is enough; the type is (b−a)/2 after the shift; Paley–Wiener applies. a ≥ 0 is used in (3.2) for Im z ≥ 0. Correct. 3.6: correct.
* Strictness: W_θ(x) = Σθ_j/(x−λ_j) is not identically 0 in θ (its values at the vertices are ≠ 0), so the exceptional θ have measure 0; for x ∉ Λ and not all λ_j equal, m_θ(x) runs over an interval. Correct. Remark 1 (sum of the roots
  y + Σλ_j) is correct, and Remark 2 agrees with my formula (their w is −1 times my w).
* Section 4: (i), (ii) and the duality are correct. In (ii) h ∈ L²(0,b) is arbitrary (not a polynomial); 3.3–3.6 use only ‖h‖_1 < ∞, which holds. The formula ϱ(t) = ϱ(0+) + ν((0,t]) holds for a.e. t. Correct.
* Section 5: (1.1), (1.2), the bounds for A_n and Corollary 4 are correct. Section 6: correct ((u d/du)^iF(1) = Σh(k)k^i; Re v_j > ½ ⇒ |b_θ| < 1).
* Section 7: Lemma 3 (sign of c′), Theorem 6 (a)–(d), Corollary 7: correct. I also verified the rank inequality (item 5; rank ≤ n of the big block operator, Weyl's inequality s_{n+1} ≤ (r−1)wA, r copies of B).

**Small remarks (none of them affects the statements).**

1. Section 11 (proposed text), last sentence of "Proof in brief": "The second inequality follows from (2k+1)C(2k,k)² ≤ 16^k" is not sufficient as written. This bound alone gives Σ_{k<n}(16r²)^k ≤ (16/15)(16r²)^{n−1}, so an extra factor
   (16/15)^{1/2} > 1. One needs in addition (2k+1)C(2k,k)² ≤ (3/4)16^k for k ≥ 1, as in Section 5 of that file (3/4 + 1/15 = 49/60 < 1). The sentence should be corrected.
2. Corollary 7: the case λ_1 = λ_2 is not mentioned. It is trivial: |p(y_i+t)| = |1+βt| ≥ |1+t Re β|, and Re β < 0 because |p| < 1 for small t > 0; put z = −1/Re β.
3. Theorem 6 (c), (a): for n = 1 and for constant |p| the set A is everything; the argument covers this (then ∫_E|p|² ≥ δ ≥ ϕ_n(δ,T)).
4. Not checked by me: the literature statements in Section 9, the numerical evidence for (X) with n ≥ 3, the heuristic items 1–4 in Section 7, the value A_3 = 2√2 quoted in Section 11.

## 10. Numerical checks (sanity only; programs and outputs in `blind_code_A/`)

| file | what is checked | result |
|---|---|---|
| `verify_key.py` (A) | Lemma 3 for n = 3, complex ζ_j, W(s) = e^{−0.7s}(1+s²), 50 random cases | relative error ≤ 1.4·10^{−7} (quadrature) |
| `verify_key.py` (C) | Theorem 1: sup over H_Λ divided by κ_n(a,b), 2 ≤ n ≤ 5, 400 random real or complex spectra, a ∈ {0, 0.1, 0.5, 2}, b = a+1 | largest ratio 0.99965 |
| `verify_key.py` (B), (D) | Theorem 5: exact constant for z_j divided by κ, 200 random cases, 2 ≤ n ≤ 4; the polynomial Γ~ of Section 7 (support, Γ~(z_j) = 1, norm) | largest ratio 0.9972; defects < 10^{−38}; norm² ≤ 0.9972·κ |
| `test_theorem2_all_p.py` | Theorem 2 for all p ∈ H_Λ at once (generalized eigenvalues of the Gram matrices of q = Tp and p on [b−c,b], 12 values of c), n = 2, 3, 4, 5, random real and complex spectra | largest eigenvalue 0.99970, 0.99809, 0.99967, 0.99950 |
| `verify_rest.py` | convexity in Lemma 5 (n ≤ 8), Theorem 6 (a), (b), Corollary 7 on random unions of intervals, (1.1), (1.2) for complex frequencies; a search for the extremal case with n = 2 | no violation; the search approaches ratio 1 in the confluent limit (rounding error 10^{−11}, see the next line) |
| `check_n2_exact.py` | n = 2, 60 digits: 1 − K_Λ/κ_2 for Λ = (0,l), l → 0 | positive, ≈ 5.7·10^{−2}·l² |

## 11. Final verdict

Theorem 1: **VALID**. Theorem 2: **VALID**. Theorem 3: **VALID**. Corollary 4: **VALID**. Theorem 5: **VALID**. Theorem 6 (a)–(d): **VALID**. Corollary 7: **VALID**.
Independent proofs found at level 1 (statements only). The proof in `constructor_A.md` (md5 b6cad8c8328bf46e2d131c0fa269ee8d) is correct; one sentence of its proposed sheet text (Section 11, "Proof in brief", last sentence) should be corrected
(remark 1 in Section 9).

Finished: Tuesday 29 December 2026, 03:49 PM PT.
