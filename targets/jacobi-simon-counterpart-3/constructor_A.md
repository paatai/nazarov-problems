Curated by Paata Ivanisvili

# The decomposition criterion for Λ_A(J) is false for zeros of multiplicity 6 (problem N149, target `jacobi-simon-counterpart-3`, constructor A)

Work started 02:36 PT, main result complete 05:20 PT, Tuesday 22 December 2026.

**STATUS: PARTIAL.** The natural criterion (Lukic's decomposition of the coefficients into pieces that oscillate at the zeros of A) is **disproved in both directions**:
(1) for every A ≥ 0 with a zero of multiplicity ≥ 6 at √2 and A(−√2) ≠ 0 (Theorem 1);
(2) for every A ≥ 0 with a zero of multiplicity ≥ 4 at 1, a zero of multiplicity ≥ 2 at the edge 2, and A(−1) ≠ 0 (Theorem 2).
In both examples the functional becomes finite when one explicit cubic term is added to the coefficients, the third-order normal form 𝒩_3 of the critical pieces. We state the corrected criterion as Conjecture C (multiplicities ≤ 6 inside, ≤ 2 at ±2); it is supported by exact and numerical computations. A characterization of Λ_A(J) < ∞ for general A and general J is **not** proved.

---

## 1. Setting and claims

### 1.1 Setting

**Matrices and the functional.** J is a half-line Jacobi matrix, Je_0 = q_0e_0 + p_1e_1, Je_n = p_ne_{n−1} + q_ne_n + p_{n+1}e_{n+1} (n ≥ 1), p_n > 0, q_n ∈ ℝ, with spectral measure σ of e_0. A is a polynomial, A ≥ 0 on ℝ, A ≢ 0; μ(x) is the multiplicity of x as a zero of A (0 if A(x) ≠ 0; it is even for real x). 𝒥 is the class of all J with spectrum [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] discrete with ±2 as the only possible accumulation points, and

  Λ_A(J) = Σ_{E∈X} F_A(E) + (1/2π)∫_{−2}^{2} log( √(4−x²) / (2πσ'_ac(x)) ) A(x)√(4−x²) dx ∈ (−∞, +∞],  F_A(E) = |∫_{±2}^{E} A(t)√(t²−4) dt| for ±E > 2.

S is the shift, (Sx)_n = x_{n+1}; 𝕋 = ℝ/2πℤ.

**The Szegő map.** For a real sequence α = (α_n)_{n≥0}, |α_n| < 1, let μ_α be the probability measure on the unit circle with the Verblunsky coefficients α; it is invariant under conjugation. Let σ_α be its image under e^{iθ} ↦ 2cos θ and J(α) the Jacobi matrix of σ_α. With α_{−1} := −1, the Geronimus relations (B. Simon, *Orthogonal Polynomials on the Unit Circle, Part 2*, Section 13.1) read

  p_m² = (1 − α_{2m−3})(1 − α_{2m−2}²)(1 + α_{2m−1}) (m ≥ 1),  q_m = (1 − α_{2m−1})α_{2m} − (1 + α_{2m−1})α_{2m−2} (m ≥ 0).  (1.1)

If α_n → 0, then p_m → 1 and q_m → 0, so J(α) − J_0 is compact and J(α) ∈ 𝒥; moreover σ(J(α)) ⊂ [−2,2].

**Critical points.** Put W_A(θ) = A(2cos θ)sin²θ. Let θ_1, …, θ_K be the zeros of W_A in 𝕋 and 2m_k the order of the zero at θ_k. So m_k = μ(2cos θ_k)/2 if sin θ_k ≠ 0; at θ = 0 and θ = π it is μ(2)+1 and μ(−2)+1, so 0 and π are always critical (with m = 1 if A(±2) ≠ 0). The critical set is symmetric under θ ↦ −θ. Put P_A(z) = ∏_k (z − e^{−iθ_k})^{m_k} (real coefficients).

**Fact 0.** For J = J(α), α_n → 0, and w the density of the absolutely continuous part of μ_α with respect to dθ/2π:

  Λ_A(J) = (1/π)∫_{−π}^{π} W_A(θ) log( 2sin²θ / w(θ) ) dθ, so Λ_A(J) < ∞ ⟺ ∫_{−π}^{π} W_A log w dθ > −∞.

*Proof.* X = ∅. For 0 < θ < π, σ'_ac(2cos θ) = w(θ)/(2π sin θ) (change of variables, using the symmetry of w), so the argument of the logarithm is 2sin²θ/w(θ), and A(x)√(4−x²)dx = 4A(2cos θ)sin²θ dθ. Finally ∫W_A log(2sin²θ) is finite. ∎

**The natural conjecture (LJ).** For J = J(α), α_n → 0: Λ_A(J) < ∞ if and only if α = Σ_kβ^{(k)} with

  (S − e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k.  (1.2)

By Fact 0 this is exactly Lukic's modification of Simon's conjecture on the circle (M. Lukic, Constr. Approx. 38 (2013), Conjecture 1.2) for the weight W_A and real coefficients; W_A is a product of factors (1 − cos(θ−θ_k))^{m_k} and a strictly positive trigonometric polynomial. In the coordinates p, q it is a decomposition of the coefficients into pieces that oscillate at the zeros of A (and at the edges), after the change of variables (1.1). Condition (1.2) implies Simon's condition P_A(S)α ∈ ℓ², because P_A(S)α = Σ_k ∏_{j≠k}(S − e^{−iθ_j})^{m_j}(S − e^{−iθ_k})^{m_k}β^{(k)}.

### 1.2 Theorems

**Theorem 1.** Let A have a zero of multiplicity μ_0 ≥ 6 at √2 and let A(−√2) ≠ 0; all other zeros of A are arbitrary. Let 1/8 < s ≤ 1/6, 0 < c_0 ≤ 1/4, r_n = (n+1)^{−s}, and

  α_n = 2c_0r_n cos(πn/4),  α'_n = α_n − c_0³r_n³ cos(3πn/4)  (n ≥ 0).

(a) α satisfies (1.2) (with β^{(k)} ≠ 0 only at θ_k = ±π/4), but Λ_A(J(α)) = ∞.
(b) Λ_A(J(α')) < ∞, but P_A(S)α' ∉ ℓ²; so α' satisfies neither (1.2) nor Simon's condition.

So (LJ) fails for A in both directions. By Fact 0 with A = (x−√2)⁶, Lukic's modified conjecture fails in both directions for real Verblunsky coefficients and the weight

  (1 − cos(θ−π/4))³ (1 − cos(θ+π/4))³ (1 − cos θ)(1 + cos θ).  (1.3)

(The same holds with √2 and −√2 exchanged: replace α_n by (−1)^{n+1}α_n. By (1.1) this changes q_m into −q_m and leaves p_m unchanged, so it changes J into a matrix unitarily equivalent to −J.)

**Theorem 2.** Let A have a zero of multiplicity μ(2) ≥ 2 at 2 and a zero of multiplicity μ(1) ≥ 4 at 1, and let A(−1) ≠ 0 (for example A = (2−x)²(x−1)⁴); other zeros are arbitrary. Let s_0 > 1/8, s_1 > 1/6, 2s_0 + 4s_1 ≤ 1 (for example s_0 = 0.13, s_1 = 0.17), let b_0, c_0 > 0 be small, b_n = b_0(n+1)^{−s_0}, c_n = c_0(n+1)^{−s_1}, and

  α_n = b_n + 2c_n cos(πn/3),  α''_n = α_n − 4b_nc_n² cos(2πn/3)  (n ≥ 0).

(a) α satisfies (1.2) (with β^{(k)} ≠ 0 only at θ_k = 0, ±π/3), but Λ_A(J(α)) = ∞.
(b) Λ_A(J(α'')) < ∞, but P_A(S)α'' ∉ ℓ².

So (LJ) fails in both directions already for an interior zero of multiplicity 4, if the edge 2 is a zero of multiplicity 2. (On the circle: multiplicities 3, 2, 2, 1 at 0, π/3, −π/3, π.)

### 1.3 The right statement

For w_1, w_2, w_3 on the unit circle put c(w_1,w_2,w_3) = w_1w_2/((1 − w_2w_3)(1 − w_1w_2)). For sequences β = (β^{(k)}), with β^{(k')} = \overline{β^{(k)}} if θ_{k'} = −θ_k (so β^{(k)} is real at 0 and π), let

  𝒩_3(β)_n = Σ c(e^{−iθ_{k_1}}, e^{−iθ_{k_2}}, e^{−iθ_{k_3}}) β^{(k_1)}_n β^{(k_2)}_n β^{(k_3)}_n,  (1.4)

where the sum is over all ordered triples of critical points for which θ_{k_1}+θ_{k_2}+θ_{k_3} is not critical. (Then no denominator vanishes: w_1w_2 = 1 would give w_1w_2w_3 = w_3.)

**The corrected criterion (C).** α = Σ_kβ^{(k)} + 𝒩_3(β) + ρ with β^{(k)} as in (1.2) and ρ ∈ ℓ².

**Theorem 3.** Let A ≥ 0 be a polynomial with m_k ≤ 3 for all critical points (interior zeros of multiplicity at most 6 and μ(±2) ≤ 2). Let α be real, |α_n| < 1, α_n → 0, and Σ_n|α_{n+P} − α_n| < ∞ for some P ≥ 1. Then Λ_A(J(α)) < ∞ if and only if (C) holds.
Equivalently, for even P = 2N and the local Fourier coefficients a_h(k) = P^{−1}Σ_{n=Pk}^{Pk+P−1}α_ne^{iπhn/N} (h mod P): Σ_k|a_h(k)|^{2m_h+2} < ∞ for all h with πh/N critical (m_h the m of that point), and Σ_k|a_h(k) − T_h(a(k))|² < ∞ for all other h, where T_h(a) = Σ c(w_{j_1},w_{j_2},w_{j_3})a_{j_1}a_{j_2}a_{j_3}, w_j = e^{−iπj/N}, over the ordered triples of critical indices with j_1+j_2+j_3 ≡ h mod P.

**Corollary.** If in addition Σ_{i=1}^3 1/(m_{k_i}+1) ≥ 1 for every triple in (1.4), in particular if all interior zeros of A have multiplicity at most 4 and A(±2) ≠ 0, then for these α the natural criterion holds: Λ_A(J(α)) < ∞ ⟺ (1.2).

**Conjecture C.** Let m_k ≤ 3 for all k. Then for every J = J(α), α_n → 0: Λ_A(J) < ∞ if and only if (C) holds.

*Remarks.* (i) In Theorem 1, with β^{(±)}_n = c_0r_ne^{∓iπn/4}, one gets 𝒩_3(β)_n = −c_0³r_n³cos(3πn/4); in Theorem 2, with β^{(0)}_n = b_n, β^{(±)}_n = c_ne^{∓iπn/3}, 𝒩_3(β)_n = −4b_nc_n²cos(2πn/3). These are exactly the corrections of Theorems 1 and 2.
(ii) The Corollary follows from Theorem 3, because then 𝒩_3(β) ∈ ℓ² by Hölder (1/p = Σ1/(2m_{k_i}+2) ≥ ½). For an interior zero x_0 = 2cos θ_0 of multiplicity 6, 𝒩_3(β) is in general not in ℓ² if 3θ_0 is noncritical, that is, if x_0 ∉ {0, 1, −1} and A(2cos 3θ_0) ≠ 0; for x_0 = 0 or ±1 all third-order combinations of ±θ_0 are critical.
(iii) For larger multiplicities the normal form must be continued to the odd orders ≤ max m_k, with terms that contain the variations (S − e^{−iθ_k})^jβ^{(k)}; we do not write it down.
(iv) For general J ∈ 𝒥 (no Szegő preimage) the same statement should hold locally, with dj replaced by the third-order Taylor polynomial of the map (1.1) applied to Σβ^{(k)} + 𝒩_3(β); we have not tested this form.

### 1.4 Numerical facts [numerical]

- **(N1)** One harmonic: α_n = 2c cos(θ_0n + τ), θ_0 = πl/N, nine pairs (N, l) with N ≤ 11: no gap of the image J has order c²; the gap at 2cos 3θ_0 is κc³, κ = 2|sin 3θ_0|/sin²θ_0 (relative deviation at most 5·10^{−5}), and the correction −c³cos(3(θ_0n+τ))/(2sin²θ_0) (this is 𝒩_3) makes it O(c⁵).
- **(N2)** Several harmonics with random complex amplitudes, 8 configurations, N ≤ 12: every noncritical gap is 8|sin t||T|c³ + O(c⁵) at 2cos t, T = Σ c(w_1,w_2,w_3)a_1a_2a_3 over the triples with w_1w_2w_3 = e^{it} (relative deviation at most 3·10^{−4}); adding 𝒩_3 makes all noncritical gaps O(c⁵) and the edges O(c^{10}).
- **(N3)** Constant plus harmonic: the gap at 2cos 2θ_0 is 4|sin 2θ_0||b|c²/sin²(θ_0/2) to leading order. For θ_0 = π/3 this is 8√3|b|c², in agreement with the exact value √192|b|c² of Lemma 2.
- **(N4)** The sum rule itself for A = (x−√2)⁶ and s = 0.14 (`sum_rule_growth.py`): the dyadic block sums for α increase and are positive from the seventh block on (their ratios decrease towards the predicted 2^{1−6s} = 1.117); those for α' are negative and decrease in absolute value, with ratios increasing towards the predicted 2^{1−8s} = 0.920.

---

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Fact 0 | [proved] |
| Lemma 1 (exact spectra of the 4-periodic family) | [proved] by hand; also checked by exact computer algebra (`code_A/exact_n4_proof.py`) |
| Theorem 1 | [proved], uses (B1), (B2), (B3) |
| Lemma 2 (3-periodic family: cubic, Taylor coefficients) | [proved]; the polynomial identities and Taylor coefficients are computed exactly by computer algebra (`exact_n3_mixed.py`, `corrected_mixed_n3.py`, `corrected_mixed_n3b.py`) |
| Theorem 2 | [proved], uses Lemma 2, (B1), (B2), (B3) |
| Remark (i) in 1.3 | [proved] |
| Remark (ii) (Hölder part) | [proved]; that the correction is needed otherwise: proved only in the cases of Theorems 1 and 2 |
| Conjecture C | conjecture |
| (N1)–(N4) | [numerical] |
| Direct check of the actual sequences (Geronimus relations, local matrices J_k, k up to 10⁶; `local_gaps_check.py`): the gaps at −√2 and −1 agree with 2√2c_k³ and √192·b̂_kĉ_k² for α, and with O(k^{−s−1}) and √192·|b̂_k|³ĉ_k² for α', α'' | [numerical] |
| Approaches tried | Section 6 |

---

## 3. Cited results

- **(B1)** Theorem 6 of sheet N149 (recorded; proof in `targets/jacobi-simon-counterpart-2/constructor_A.md`, Theorem 4). *Let N ≥ 1, p_n → 1, q_n → 0 and Σ_n(|p_{n+N}−p_n| + |q_{n+N}−q_n|) < ∞. Let J_k be the two-sided N-periodic Jacobi matrix with the coefficients p_j, q_j, kN < j ≤ (k+1)N. For large k its spectrum is an interval [E_-(k), E_+(k)] without N−1 (possibly empty) gaps (a_l(k), b_l(k)) near x_l = 2cos(πl/N), 1 ≤ l ≤ N−1. With g_l = b_l − a_l, d_l = dist(x_l, [a_l,b_l]): Λ_A(J) < ∞ if and only if the sum over all large k of*
  |E_+(k)−2|^{μ(2)+2} + |E_-(k)+2|^{μ(−2)+2} + Σ_{l=1}^{N−1} g_l(k)²(g_l(k)+d_l(k))^{μ(x_l)} *is finite* (0⁰ = 1).
- **(B2)** The Geronimus relations (1.1), Simon, OPUC Part 2, Section 13.1. We also checked (1.1) by comparing moments of σ_α with those of J(α) for a random α (error 8·10^{−13}).
- **(B3)** Floquet theory: for an N-periodic two-sided Jacobi matrix M with Floquet matrices M(κ), κ ∈ [0, π], let λ_1(κ) ≤ … ≤ λ_N(κ) be the eigenvalues. Then σ(M) = ∪_j [min(λ_j(0), λ_j(π)), max(λ_j(0), λ_j(π))], and the bands do not overlap. The eigenvalues of M(0) and M(π) are the zeros of Δ − 2 and Δ + 2 (Δ the discriminant). Weyl's inequality: |λ_j(M+R) − λ_j(M)| ≤ ‖R‖ for Hermitian matrices.

---

## 4. Proof of Theorem 1

### 4.1 Exact spectra

**Lemma 1.** For real u, v with |u|, |v| < 1 let M_{u,v} be the two-sided 4-periodic Jacobi matrix with the coefficients (1.1), m ∈ ℤ, formed from the 8-periodic sequence a with (a_0, …, a_7) = (u, v, 0, −v, −u, −v, 0, v). Then, with indices mod 4,

  p_0 = 1+v, p_1 = p_3 = ((1−u²)(1−v²))^{1/2}, p_2 = 1−v, q_0 = q_3 = u(1−v), q_1 = q_2 = −u(1+v),

and the periodic and antiperiodic characteristic polynomials are

  det(E − M(0)) = (E−2)(E+2)(E+2uv)²,  det(E − M(π)) = Q_1(E)Q_2(E),
  Q_1 = E² − 2v(1−u)E − 2(1+u) + 2v²(1−u) with roots v(1−u) ± s_1, s_1² = (1+u)(2 − v²(1−u)),
  Q_2 = E² + 2v(1+u)E − 2(1−u) + 2v²(1+u) with roots −v(1+u) ± s_2, s_2² = (1−u)(2 − v²(1+u)).

Consequently, if |u|, |v| ≤ 1/2: the edges of σ(M_{u,v}) are exactly ±2, the gap near 0 is closed (at the point −2uv), and the gaps near √2 and −√2 have the lengths

  |2v + 4u/(s_1+s_2)| and |2v − 4u/(s_1+s_2)|.  (4.1)

*Proof.* The coefficients: with indices mod 8, p_0² = (1−a_5)(1−a_6²)(1+a_7) = (1+v)², p_1² = (1−a_7)(1−a_0²)(1+a_1) = (1−v)(1−u²)(1+v), p_2² = (1−a_1)(1−a_2²)(1+a_3) = (1−v)², p_3² = (1−a_3)(1−a_4²)(1+a_5) = (1+v)(1−u²)(1−v), q_0 = (1−a_7)a_0 − (1+a_7)a_6 = u(1−v), q_1 = (1−a_1)a_2 − (1+a_1)a_0 = −u(1+v), q_2 = (1−a_3)a_4 − (1+a_3)a_2 = −u(1+v), q_3 = (1−a_5)a_6 − (1+a_5)a_4 = u(1−v).
On sites 0,…,3 the Floquet matrix M(κ) for κ = 0, π is real symmetric with diagonal q_0,…,q_3, off-diagonal entries p_1, p_2, p_3 and corner εp_0, ε = ±1. The reflection e_n ↔ e_{3−n} commutes with it, because q_0 = q_3, q_1 = q_2, p_1 = p_3. So M(κ) splits into the blocks on (e_0 ± e_3, e_1 ± e_2)/√2, with P = p_1² = (1−u²)(1−v²):

  even: [[u(1−v) + ε(1+v), √P], [√P, −u(1+v) + (1−v)]],  odd: [[u(1−v) − ε(1+v), √P], [√P, −u(1+v) − (1−v)]].

Computing traces and determinants: for ε = 1, even: trace 2 − 2uv, determinant −4uv, i.e. (E−2)(E+2uv); odd: trace −2 − 2uv, determinant 4uv, i.e. (E+2)(E+2uv). For ε = −1, even: trace −2v(1+u), determinant −2(1−u) + 2v²(1+u), i.e. Q_2; odd: trace 2v(1−u), determinant −2(1+u) + 2v²(1−u), i.e. Q_1. (Example: for ε = 1 the even determinant is (u(1−v)+1+v)(−u(1+v)+1−v) − P = −u²(1−v²) − 4uv + 1 − v² − (1−u²)(1−v²) = −4uv.) The roots of Q_1: v²(1−u)² − (2v²(1−u) − 2(1+u)) = 2(1+u) − v²(1−u)(1+u) = s_1²; similarly for Q_2.
If |u|, |v| ≤ 1/2, then s_1², s_2² ≥ ½(2 − ¼·3/2) > 0.8, so s_1 + s_2 > 2|v|, and |2uv| < 2. Hence the periodic eigenvalues in increasing order are −2, −2uv, −2uv, 2, and the two smaller antiperiodic eigenvalues are v(1−u) − s_1 and −v(1+u) − s_2, the two larger ones v(1−u) + s_1 and −v(1+u) + s_2. By (B3) the bands are bounded by −2 and λ_1^A, by λ_2^A and −2uv, by −2uv and λ_3^A, and by λ_4^A and 2 (λ_j^A the antiperiodic eigenvalues in increasing order). So the edges are ±2, the gap at −2uv is closed, and the other two gaps have the lengths |2v − (s_1 − s_2)| (near −√2) and |2v + (s_1 − s_2)| (near √2). Finally s_1² − s_2² = 4u, so s_1 − s_2 = 4u/(s_1+s_2). ∎

### 4.2 The two families

**(A) u = 2c, v = √2c, 0 < c ≤ 1/4.** *The gap near −√2 has length at least 2√2c³(1−c²) ≥ 2c³; the gap near √2 has length at most 8c.*
*Proof.* s_1² + s_2² = 4 − 2v² + 2u²v² = 4 − 4c² + 16c⁴. With A_0 = 2 − v² + u²v² = 2 − 2c² + 8c⁴, s_1²s_2² = A_0² − 4u² = 4 − 24c² + 36c⁴ − 32c⁶ + 64c⁸, so 4(1−3c²)² − s_1²s_2² = 32c⁶(1−2c²) ≥ 0 and s_1s_2 ≤ 2(1−3c²). Hence (s_1+s_2)² ≤ 8 − 16c² + 16c⁴ = 8(1−x) with x = 2c²(1−c²) ∈ [0,1), and

  4u/(s_1+s_2) − 2v ≥ 2√2c((1−x)^{−1/2} − 1) ≥ 2√2c · x/2 = 2√2c³(1−c²) > 0.

By (4.1) this is a lower bound for the gap near −√2. For the gap near √2: s_1 + s_2 ≥ (s_1²+s_2²)^{1/2} ≥ (4 − 4c²)^{1/2} ≥ 1.9, so 2v + 4u/(s_1+s_2) ≤ 2√2c + 8c/1.9 < 8c. ∎

**(B) u = 2c − c³, v = √2(c + c³/2), 0 < c ≤ 1/4.** *There is a constant K such that the gap near −√2 has length at most Kc⁵ and the gap near √2 at most Kc.*
*Proof.* s_1 and s_2 are real-analytic functions of c on [0, 1/4] with s_1 + s_2 > 0, so by (4.1) the gap near −√2 is |h(c)| with h(c) = 2v − 4u/(s_1+s_2) real-analytic on [0,1/4]. It suffices to show h(c) = O(c⁵) as c → 0 (then h(c)/c⁵ is bounded on (0, 1/4]). The function s_1 + s_2 depends only on u² and v² (u ↦ −u exchanges s_1 and s_2), and s_1² = 2 + 2u − v² + u²v², s_2² = 2 − 2u − v² + u²v², so

  s_1 + s_2 = 2√2(1 − u²/8 − v²/4 + O(u⁴+v⁴)).

With u² = 4c² + O(c⁴) and v² = 2c² + O(c⁴), s_1 + s_2 = 2√2(1 − c² + O(c⁴)), so 4u/(s_1+s_2) = √2(2c − c³)(1 + c² + O(c⁴)) = √2(2c + c³) + O(c⁵) = 2v + O(c⁵). The bound for the gap near √2 is trivial. ∎
(Exact expansion, computer algebra: h(c) = √2c⁷ + O(c⁸).)

The sequence (2c cos(πn/4))_n is the pattern a of Lemma 1 with (u,v) = (2c, √2c), and (2c cos(πn/4) − c³cos(3πn/4))_n is the pattern with (u,v) = (2c − c³, √2(c + c³/2)); this is checked at n = 0,…,7 directly (e.g. n = 1: 2c/√2 + c³/√2; n = 2: 0; n = 3: −√2c − c³/√2).

### 4.3 The local periodic matrices

Let α be one of the two sequences of Theorem 1, J = J(α), and N = 4. By (1.1), the coefficients p_m, q_m with 4k < m ≤ 4k+4 depend only on α_n with 8k−1 ≤ n ≤ 8k+8. Put c_k = c_0r_{8k}. For these n, |r_n − r_{8k}| = O(k^{−s−1}) and |r_n³ − r_{8k}³| = O(k^{−3s−1}), so α_n differs from the periodic pattern of 4.2 with c = c_k (family (A) for α, family (B) for α') by O(k^{−s−1}). Hence the coefficients of J_k differ from those of the corresponding M_{u,v} by O(k^{−s−1}), the same holds for the operator norm of the difference of the Floquet matrices for κ = 0, π, and by Weyl's inequality (B3) all edges E_±(k), a_l(k), b_l(k) of σ(J_k) differ from the corresponding points of σ(M_{u,v}) by O(k^{−s−1}). (For large k the ordered eigenvalues of J_k and M_{u,v} are close to those of the free matrix, so the gaps correspond to each other.) With x_1 = √2, x_2 = 0, x_3 = −√2:

  |E_±(k) ∓ 2| = O(k^{−s−1}); g_2(k) = O(k^{−s−1}), d_2(k) = O(k^{−2s}+k^{−s−1}); g_1(k)+d_1(k) = O(k^{−s}).  (4.2)

(The point −2uv is O(c_k²); near √2 the endpoints of the gap are within O(c_k) of √2 because the antiperiodic eigenvalues v(1−u)+s_1 and −v(1+u)+s_2 are √2 + O(|u|+|v|).) Moreover α satisfies Σ_n|α_{n+8} − α_n| < ∞ (differences O(n^{−s−1})), so p, q satisfy the assumption of (B1) with N = 4.

### 4.4 End of the proof

*(a).* By 4.2 (A), g_3(k) ≥ 2c_k³ − O(k^{−s−1}) ≥ c_k³ for large k, because 3s < s+1. Since A(−√2) ≠ 0, the term of (B1) at x_3 is g_3(k)² ≥ c_k⁶ ≥ const·k^{−6s}, and Σk^{−6s} = ∞ because 6s ≤ 1. All terms in (B1) are nonnegative, so Λ_A(J(α)) = ∞.
Condition (1.2): put β^{(±)}_n = c_0r_ne^{∓iπn/4} at θ = ±π/4, and β^{(k)} = 0 at the other critical points. With λ = e^{−iθ}, (S−λ)^m(r_nλ^n) = λ^{n+m}(Δ^mr)_n, and (Δ^mr)_n = O(n^{−s−m}); so (S − e^{∓iπ/4})^{μ_0/2}β^{(±)} ∈ ℓ². And β^{(±)} ∈ ℓ^{μ_0+2} because s(μ_0+2) ≥ 8s > 1. The sum is α.

*(b).* We estimate every term of (B1) for J(α'). Edges: |E_±(k) ∓ 2|^{μ(±2)+2} ≤ C|E_±(k)∓2|² = O(k^{−2s−2}). Gap at 0: g_2² (g_2+d_2)^{μ(0)} ≤ Cg_2² = O(k^{−2s−2}). Gap at √2: g_1²(g_1+d_1)^{μ_0} ≤ C k^{−s(μ_0+2)}, and s(μ_0+2) ≥ 8s > 1. Gap at −√2: by 4.2 (B), g_3(k) ≤ Kc_k⁵ + O(k^{−s−1}), so g_3² (g_3+d_3)^0 = O(k^{−10s} + k^{−2s−2}), and 10s > 1. All four series converge, so Λ_A(J(α')) < ∞.
P_A(S)α' ∉ ℓ²: for |ω| fixed, P_A(S)(r_n^je^{iωn}) = P_A(e^{iω})r_n^je^{iωn} + O(n^{−js−1}). The frequencies ±π/4 are critical, so P_A(S)α ∈ ℓ² (as in (a)). The frequencies ±3π/4 are not critical: A(2cos(3π/4)) = A(−√2) ≠ 0, and sin(3π/4) ≠ 0. So κ_P = P_A(e^{3iπ/4}) ≠ 0, and since P_A has real coefficients, P_A(S)(c_0³r_n³cos(3πn/4)) = c_0³|κ_P|r_n³cos(3πn/4 + φ) + O(n^{−3s−1}). Its ℓ² norm is infinite because Σr_n⁶ = ∞ (6s ≤ 1) and cos² has a positive mean over the 8 values of n mod 8. ∎

### 4.5 The statement on the circle

For A = (x−√2)⁶: (2cos θ − √2)² = 16sin²((θ−π/4)/2)sin²((θ+π/4)/2) = 4(1−cos(θ−π/4))(1−cos(θ+π/4)), so W_A is 64 times the weight (1.3). By Fact 0, Λ_A(J(α)) < ∞ ⟺ ∫(1.3)·log w_α > −∞, and likewise for α'. So Theorem 1 says that Lukic's conjecture for the weight (1.3) and real coefficients fails in both directions.

---

## 5. Proof of Theorem 2

### 5.1 The 3-periodic family

**Lemma 2.** For small real b, c, e let M = M_{b,c,e} be the 3-periodic Jacobi matrix with the coefficients (1.1), m ∈ ℤ, formed from the 6-periodic sequence a_n = b + 2c cos(πn/3) + 2e cos(2πn/3). Let g_1, g_2 be the lengths of its gaps near 1 and −1, and let E_1 be the point near 1 at which the discriminant has its local minimum (it lies in the gap near 1, or is the closed gap). There are η > 0 and K such that for |b|, |c| ≤ η:
(i) if e = 0, then g_2 ≥ 9|b|c²;
(ii) if e = −2bc², then with R = (|b|+|c|)^{11}:
  g_2² ≤ K(b⁶c⁴ + R), g_1² ≤ K(c² + R), |E_1 − 1| ≤ K(b²+c²), |E_+ − 2| ≤ K(b² + R), |E_- + 2| ≤ K(c⁶ + R).

*Proof.* *Characteristic polynomial.* With q_0,q_1,q_2 and p_0,p_1,p_2 (p_0 the corner), det(E − M(κ)) = F(E) − 2Πcos κ, Π = p_0p_1p_2 > 0,

  F(E) = (E−q_0)(E−q_1)(E−q_2) − p_1²(E−q_2) − p_2²(E−q_0) − p_0²(E−q_1).

For b = c = e = 0: F = E³ − 3E, Π = 1, F − 2 = (E−2)(E+1)², F + 2 = (E+2)(E−1)². So for small parameters: the edge E_+ is the root of F = 2Π near 2 and E_- the root of F = −2Π near −2 (simple roots, hence real-analytic functions of (b,c,e)); F has exactly one critical point E_* near −1 and one, E_1, near 1 (also real-analytic, F'' ≠ 0 there); the gap near −1 is {E near −1 : F(E) > 2Π} and the gap near 1 is {E near 1 : F(E) < −2Π}. Put

  H = F(E_*)/2 − Π,  H_1 = −F(E_1)/2 − Π.

Near −1 (resp. 1), 5 ≤ |F''| ≤ 7 for small parameters. Taylor's formula at E_*, F(E) − 2Π = 2H − ½|F''(ξ)|(E−E_*)², gives: if H > 0, the gap near −1 contains |E−E_*| < (4H/7)^{1/2} and is contained in |E − E_*| ≤ (4H/5)^{1/2}; if H ≤ 0 the gap is empty. So

  g_2² ≥ (16/7)H,  g_2² ≤ (16/5)max(H,0),  and the same for g_1 and H_1.  (5.1)

*(i)* For e = 0, with B = b², C = c² (exact computer algebra, `exact_n3_mixed.py`):

  F(E) = E³ + 6(B+C)E² + 3(B−C+1)(3B−3C−1)E + 2(B³ − 6B²C + 6B² + 9BC² − 18BC − 3B − 4C³ − 12C),
  Π² = (1−(b+c)²)²(1−(b−c)²)²(1−(b+2c)²)(1−(b−2c)²).

F'(−2(B+C)+t) = 3(t² − r²) with r = ((1−B+C)² + 16BC)^{1/2}, so E_* = −2(B+C) − r and

  H = r³ + 27B²C + 42BC² − 18BC − 5C³ + 6C² − 9C − Π.  (5.2)

H is real-analytic in (B,C) near (0,0) (r and Π are square roots of functions near 1). It satisfies:
 - H(B,0) = 0: for c = 0 the sequence is constant, so M has constant coefficients p = 1−b², q = −2b², and no gaps (in (5.2): r³ = Π = (1−B)³).
 - H(0,C) = 0: for b = 0, det(E − M(0)) = (E−2)(E+1+3C)², so the gap near −1 is closed (in (5.2): r = 1+C, Π = (1−C)²(1−4C)).
 - ∂_CH(B,0) = 0: at C = 0, ∂_C(r³) = 3(1−B)(1+7B), ∂_CΠ = −6(1−B²), and the polynomial contributes 27B² − 18B − 9; the sum 3(1−B)(1+7B) + 27B² − 18B − 9 + 6(1−B²) vanishes identically.
 - the coefficient of BC² in the Taylor expansion of H is 72 (by hand: it is 21 in r³, −9 in Π, and 42 in the polynomial).
So H = BC²K_0(B,C) with K_0 real-analytic, K_0(0,0) = 72, hence H ≥ 36b²c⁴ for small b, c, and by (5.1) g_2 ≥ (16·36/7)^{1/2}|b|c² ≥ 9|b|c².

*(ii)* For e = −2bc² the functions H, H_1, E_1, E_+, E_- are real-analytic in (b,c) near 0. Their Taylor expansions to total degree 10, computed exactly (`corrected_mixed_n3b.py`), are

  H = 72b⁶c⁴ + O(11),
  H_1 = 18c² + 12c²(3b²−c²) − 2c²(3b²−c²)(9b²+5c²) + 48b²c⁴(2b²−c²) + 24b²c⁴(4b⁴+24b²c²−5c⁴) + O(11),
  E_1 − 1 = −3b² − c² + 8b²c² + … (all terms of degree ≥ 2),
  E_+ − 2 = −4b² + 16b²c² + 16b⁴c² + 16b⁴c²(b²−6c²) + 16b⁴c²(b⁴−16b²c²+10c⁴) + O(11),
  E_- + 2 = (16/9)c⁶ − (16/27)c⁶(39b²−10c²) + (16/81)c⁶(270b⁴−420b²c²+91c⁴) + O(11),

where O(11) denotes a function bounded by a constant times (|b|+|c|)^{11}. (Without the substitution, H = 18(2bc²+e)² + 6(2bc²+e)(8b³c² − 2b²e + 6bc⁴ + 3c²e) + … in weights b, c ~ t, e ~ t³: the value e = −2bc² removes the leading term, and it is the value given by 𝒩_3, see 7.1.) With (5.1) this gives (ii). ∎

### 5.2 End of the proof

*Local matrices.* Let α be one of the two sequences of Theorem 2 and J = J(α). By (1.1), p_m, q_m with 3k < m ≤ 3k+3 depend on α_n with 6k−1 ≤ n ≤ 6k+6. Let b̂_k = b_{6k} and ĉ_k = c_{6k} be the values of the amplitudes there, ê_k = 0 for α, ê_k = −2b̂_kĉ_k² for α'', and s = min(s_0,s_1). As in 4.3, the coefficients of J_k and the edges and gaps of σ(J_k) differ from those of M_{b̂_k,ĉ_k,ê_k} by O(k^{−s−1}), and the assumption of (B1) holds with N = 3; x_1 = 1, x_2 = −1.

*(a).* By Lemma 2 (i), g_2(k) ≥ 9b̂_kĉ_k² − O(k^{−s−1}) ≥ 4b̂_kĉ_k² for large k, because s_0+2s_1 ≤ 1/2 < s+1. As A(−1) ≠ 0, the term of (B1) at x_2 is at least 16b̂_k²ĉ_k⁴ ≥ const·k^{−2s_0−4s_1}, and 2s_0+4s_1 ≤ 1. So Λ_A(J(α)) = ∞.
Condition (1.2): the critical points are 0 with m = μ(2)+1 ≥ 3, ±π/3 with m = μ(1)/2 ≥ 2, π, and possibly others. Take β^{(0)}_n = b_n, β^{(±π/3)}_n = c_ne^{∓iπn/3}, and 0 at the others. (S−1)^mb_n = O(n^{−s_0−m}) and b ∈ ℓ^{2μ(2)+4} because (2μ(2)+4)s_0 ≥ 8s_0 > 1; (S − e^{∓iπ/3})^m β^{(±π/3)} ∈ ℓ² as in 4.4 (a), and β^{(±π/3)} ∈ ℓ^{μ(1)+2} because (μ(1)+2)s_1 ≥ 6s_1 > 1.

*(b).* Put R_k = (b̂_k+ĉ_k)^{11} = O(k^{−11s}) and Θ_k = k^{−s−1}; ΣR_k < ∞ since 11s > 11/8, and ΣΘ_k² < ∞. By Lemma 2 (ii), for large k:
 - |E_+(k)−2|^{μ(2)+2} ≤ C(b̂_k^{2μ(2)+4} + R_k + Θ_k²), and Σb̂_k^{2μ(2)+4} < ∞ because (2μ(2)+4)s_0 > 1;
 - |E_-(k)+2|^{μ(−2)+2} ≤ C(ĉ_k^{12} + R_k + Θ_k²), summable;
 - gap at 1: g_1(k)+d_1(k) ≤ C(ĉ_k + b̂_k² + R_k^{1/2} + Θ_k) (E_1 lies in the gap or is the closed gap, so d_1 ≤ |E_1−1| + g_1), so g_1²(g_1+d_1)^{μ(1)} ≤ C(ĉ_k^{μ(1)+2} + b̂_k^{2μ(1)+4} + R_k + Θ_k²), summable since 6s_1 > 1 and 12s_0 > 1;
 - gap at −1: g_2(k)² ≤ C(b̂_k⁶ĉ_k⁴ + R_k + Θ_k²), summable since 6s_0+4s_1 > 1.
So by (B1) Λ_A(J(α'')) < ∞.
P_A(S)α'' ∉ ℓ²: P_A(S)α ∈ ℓ² as in (a). The frequencies ±2π/3 are not critical (2cos(2π/3) = −1, A(−1) ≠ 0), so P_A(S)(b_nc_n²cos(2πn/3)) = |P_A(e^{2iπ/3})|b_nc_n²cos(2πn/3+φ) + O(n^{−s_0−2s_1−1}) is not in ℓ², because Σb_n²c_n⁴ = ∞ (2s_0+4s_1 ≤ 1). ∎

---

## 7. The corrected criterion: where it comes from, and what was tried

### 7.1 The three-wave normal form

A sum of waves α_n = Σ_ka_kw_k^n (w_k = e^{−iθ_k} critical) has an image J with a gap at every energy 2cos t for which e^{−it} is a product w_1w_2w_3 (the second order does not occur, because the circle functional is invariant under α ↦ e^{iγ}α). Its length at third order is 8|sin t| times the absolute value of T = Σc(w_1,w_2,w_3)a_1a_2a_3 (N2). If e^{−it} is critical, this is part of the critical component; otherwise it is a gap at a point where A need not vanish, of size a³, and it is square-summable only if the product of the three pieces is in ℓ². Adding 𝒩_3(β) to α cancels these gaps at third order (N2); the remaining gaps are of fifth order, and for m_k ≤ 3 the products of five pieces are in ℓ².

Exact instances: for one real harmonic at ±θ_0, only w³ and w̄³ are noncritical, with coefficient w²/(1−w²)² = −1/(4sin²θ_0), so 𝒩_3 = −c³cos(3θ_0n+3τ)/(2sin²θ_0); for θ_0 = π/4 this is α' − α of Theorem 1. For b at 0 and c at ±π/3 the noncritical combinations are ±2π/3, from the orderings of (1,w,w), w = e^{iπ/3}: w/((1−w²)(1−w)) + w/(1−w)² + w²/((1−w)(1−w²)) = −2, so 𝒩_3 = −2bc²·2cos(2πn/3), which is α'' − α of Theorem 2 and the exact zero of the leading term of H in 5.1 (ii).

### 7.2 The three suggested approaches

- **(iii) Direct computation (resolvent/Floquet).** This is what works here: Theorem 6 reduces the question, for coefficients of bounded variation modulo a period, to the gaps of the local periodic matrices, and the natural criterion controls only the gaps at the critical energies. It gives the counterexamples and predicts the correction.
- **(i) Inductive renormalisation (removing one zero at a time).** Folding with the Chebyshev polynomial T_N(J) moves the zeros 2cos(πl/N) to the edges ±2; for x⁴ the proof of Theorem 8 in the sheet uses the folded matrix 2−J². For multiplicity 6 it does not remove the obstruction (heuristically): the folded matrix is a block Jacobi matrix, and the third-order gap at 2cos 3θ_0 becomes a gap of the folded matrix at a noncritical energy. We did not find a renormalisation that avoids the normal form.
- **(ii) Large deviations and gems.** In the sum rules of Breuer–Simon–Zeitouni and Yan the sextic coefficient of a mixed resonance is the value of the weight at the three-wave point (Yan, Lemma 4.1). This is the same obstruction as in 6.1, seen from the coefficient side; we used it only as a cross-check.

### 7.3 What is not proved

Conjecture C is open even for coefficients of bounded variation modulo a period (there we expect it to follow from Theorem 6 and a third-order perturbation theory of all gaps, which we have checked only numerically), and certainly for general J: the necessity part needs a positivity argument for the full functional, like those in the proofs of Theorem 8.

---

## 8. Bearing on N149, and what remains open

1. For A with a zero of multiplicity ≥ 6 at √2 and A(−√2) ≠ 0 (for example A = (x−√2)⁶), the criterion cannot be a decomposition of the coefficients into pieces that oscillate at the zeros of A with the conditions of Lukic: such a decomposition is neither sufficient nor necessary. The same holds for multiplicity 4 at 1 if A(2) = 0, A(−1) ≠ 0. By the numerics (N1), (N2) the same obstruction occurs for a zero of multiplicity 6 at 2cos θ_0 for all θ_0 = πl/N that we tested with 3θ_0 noncritical.
2. The right criterion must contain the third-order normal form 𝒩_3 (Conjecture C), and for multiplicities > 6 higher-order terms. Theorems 1 and 2 show in particular that the condition on the coefficients is genuinely nonlinear at third order; the quadratic correction of Theorem 8 is not enough.
3. Open: Conjecture C, for general J and even for bounded variation modulo a period; the natural criterion (LJ) for interior zeros of multiplicity 4 at general points and A(±2) ≠ 0; multiplicities > 6; and the version for J with eigenvalues outside [−2,2] (remark (iv) in 1.3).

---

## 9. Literature

Searches on 22 December 2026 (arXiv, August to December 2026, and works citing Lukic 2013, Breuer–Simon–Zeitouni 2018 and Yan 2026): only J. Yan, arXiv:2607.26419, and B. Missaoui, *Killip–Simon sum rules at infinite spectral multiplicity*, arXiv:2612.15714 (A ≡ 1 only) are relevant.

- **J. Yan, *A mixed-resonance counterexample to the Lukic conjecture*, arXiv:2607.26419 (2026), unrefereed**: Lukic's modified conjecture fails for critical points 0, π/2 with multiplicities 3, 3 (sufficiency direction). After rotation by π/4 his sequence is our α of Theorem 1, for the weight without the factor sin²θ. So the mechanism (third-order resonance) and the failure of sufficiency on the circle are **his**. Verdict for our part: *the failure of necessity (Theorem 1 (b)), the Jacobi version, the elementary proof through exact periodic spectra, Theorem 2 (edge zero and interior multiplicity 4; multiplicities (3,2,2,1) on the circle), and the explicit correction 𝒩_3:* **NEW AS FAR AS WE CAN TELL.**
- M. Lukic, Constr. Approx. 38 (2013), 161–169: the modified conjecture. L. Golinskii, A. Zlatoš (Constr. Approx. 26 (2007)): if α ∈ ℓ⁴, Simon's filter condition is equivalent to the integral condition; no contradiction with Theorem 1, since s ≤ 1/6 there.
- Theorem 6 of the sheet (bounded variation modulo a period) is recorded in this collection.

---

## 10. Steps an auditor should attack hardest

1. **(B1)**, used as a black box: that the condition in (B1) is an equivalence for these J and that the term at a noncritical gap is g² (A ≠ 0 there).
2. **Lemma 1**: the coefficients (1.1) for the pattern (index offsets), the splitting under the reflection, and that the gap near −√2 is the difference of *one* root of Q_1 and *one* root of Q_2 (not two roots of the same factor). An independent check: numerical eigenvalues of the 4×4 Floquet matrices (`local_gaps_check.py` does this for the actual sequences).
3. **The indexing of the Geronimus relations** (1.1) and the claim that J_k uses exactly α_n, 8k−1 ≤ n ≤ 8k+8.
4. **Lemma 2 (ii)**: the exact Taylor coefficients (degree ≤ 10) of H, H_1, E_±, and that the gap lengths are controlled by H, H_1 through (5.1).
5. The claim that α' (resp. α'') does not satisfy (1.2): P_A(S)α' ∉ ℓ² needs that 3π/4 (resp. 2π/3) is not critical, that is, A(−√2) ≠ 0 (resp. A(−1) ≠ 0).
6. Fact 0, for the statement on the circle.

---

## 11. Proposed sheet text (LaTeX)

Status line (``Our progress''), replace the last sentence ``Open: general $J$ for all other $A$ with a zero of multiplicity at least $4$ in $[-2,2]$.'' by:

```latex
For multiplicity at least $6$ at $\sqrt2$, and for multiplicity at least $4$ at $1$ together with a zero at $2$, the natural criterion (the analogue of Lukic's modified conjecture: a decomposition of the
coefficients into pieces that oscillate at the zeros of $A$) is false in both directions; a corrected criterion with an explicit cubic term is stated as a conjecture (Theorems~10 and~11).
Open: a characterization for general $J$ for all other $A$ with a zero of multiplicity at least $4$ in $[-2,2]$.
```

Insert after Theorem 9 and the paragraph following it:

```latex
\medskip\noindent\textbf{Decomposition of the coefficients.} Let $\alpha=(\alpha_n)_{n\ge0}$ be real with $|\alpha_n|<1$ and $\alpha_n\to0$, and let
$J(\alpha)$ be the Jacobi matrix of the image of the measure with Verblunsky coefficients $\alpha$ under $e^{i\theta}\mapsto2\cos\theta$; let $w$ be the density of its absolutely continuous part
with respect to $\frac{d\theta}{2\pi}$. With $\alpha_{-1}=-1$,
\begin{equation}\label{eq:ger}
p_m^2=(1-\alpha_{2m-3})(1-\alpha_{2m-2}^2)(1+\alpha_{2m-1}),\qquad q_m=(1-\alpha_{2m-1})\alpha_{2m}-(1+\alpha_{2m-1})\alpha_{2m-2}
\end{equation}
\cite[Section~13.1]{Simon2}. Then $J(\alpha)\in\mathcal J$ and $\Lambda_A(J(\alpha))<\infty$ if and only if $\int W_A\log w\,d\theta>-\infty$ with
$W_A(\theta)=A(2\cos\theta)\sin^2\theta$. Let $\theta_k$ be the zeros of $W_A$ and $2m_k$ their orders ($0$ and $\pi$ are always among them). The natural
analogue of Lukic's modified conjecture \cite{Lu13} is: \emph{$\Lambda_A(J(\alpha))<\infty$ if and only if $\alpha=\sum_k\beta^{(k)}$ with
$(S-e^{-i\theta_k})^{m_k}\beta^{(k)}\in\ell^2$ and $\beta^{(k)}\in\ell^{2m_k+2}$.} It implies $P_A(S)\alpha\in\ell^2$, $P_A(z)=\prod_k(z-e^{-i\theta_k})^{m_k}$.

\medskip\noindent\textbf{Theorem 10} (multiplicity $6$). \emph{Let $A\ge0$ have a zero of multiplicity at least $6$ at $\sqrt2$, and let $A(-\sqrt2)\ne0$. Let $\frac18<s\le\frac16$,
$0<c_0\le\frac14$, $r_n=(n+1)^{-s}$, $\alpha_n=2c_0r_n\cos\frac{\pi n}4$ and $\alpha'_n=\alpha_n-c_0^3r_n^3\cos\frac{3\pi n}4$. Then $\alpha$ has a decomposition as above, but
$\Lambda_A(J(\alpha))=\infty$; and $\Lambda_A(J(\alpha'))<\infty$, although $P_A(S)\alpha'\notin\ell^2$. So the natural condition is neither sufficient nor necessary.
In particular Lukic's modified conjecture fails in both directions for real coefficients and the weight
$(1-\cos(\theta-\frac\pi4))^3(1-\cos(\theta+\frac\pi4))^3(1-\cos\theta)(1+\cos\theta)$.}

\medskip\noindent\textbf{Theorem 11} (multiplicity $4$ and a zero at the edge). \emph{Let $A\ge0$ have a zero of multiplicity at least $2$ at $2$ and one of multiplicity at least $4$ at $1$, and let
$A(-1)\ne0$, for example $A=(2-x)^2(x-1)^4$. Let $s_0>\frac18$, $s_1>\frac16$, $2s_0+4s_1\le1$, $b_n=b_0(n+1)^{-s_0}$, $c_n=c_0(n+1)^{-s_1}$ with small $b_0,c_0>0$,
$\alpha_n=b_n+2c_n\cos\frac{\pi n}3$ and $\alpha''_n=\alpha_n-4b_nc_n^2\cos\frac{2\pi n}3$. Then $\alpha$ has a decomposition as above, but $\Lambda_A(J(\alpha))=\infty$; and
$\Lambda_A(J(\alpha''))<\infty$, although $P_A(S)\alpha''\notin\ell^2$.}

\medskip In both theorems the added term is the third-order normal form
\[
\mathcal N_3(\beta)_n=\sum\frac{w_{k_1}w_{k_2}}{(1-w_{k_2}w_{k_3})(1-w_{k_1}w_{k_2})}\,\beta^{(k_1)}_n\beta^{(k_2)}_n\beta^{(k_3)}_n,\qquad w_k=e^{-i\theta_k},
\]
summed over the ordered triples of critical points whose sum is not critical: three waves at critical frequencies open a gap of the local periodic matrix at a noncritical energy, and
$\mathcal N_3$ closes it. \emph{Conjecture} (all $m_k\le3$, i.e.\ multiplicities at most $6$ inside $(-2,2)$ and at most $2$ at $\pm2$): $\Lambda_A(J(\alpha))<\infty$ if and only if
$\alpha=\sum_k\beta^{(k)}+\mathcal N_3(\beta)+\rho$ with $\beta^{(k)}$ as above and $\rho\in\ell^2$. If all interior multiplicities are at most $4$ and $A(\pm2)\ne0$,
then $\mathcal N_3(\beta)\in\ell^2$, and the natural condition remains the conjectured one.
```

Outline of the proofs:

```latex
\emph{Theorems 10 and 11.} By Theorem~6 it is enough to know the gaps of the local periodic matrices. For the pattern of $\alpha$ with $r_n$ frozen, $u=2c$, $v=\sqrt2c$, the matrix has period $4$;
it commutes with a reflection, and its periodic and antiperiodic characteristic polynomials factor: the edges are exactly $\pm2$, the gap at $0$ is closed, and the gap at
$-\sqrt2$, where $A\ne0$, has length $|2v-4u/(s_1+s_2)|$, $s_1^2=(1+u)(2-v^2(1-u))$, $s_2^2=(1-u)(2-v^2(1+u))$, which is $2\sqrt2c^3+O(c^5)$; for the pattern of $\alpha'$ it is $O(c^5)$.
The coefficients of the local matrix near site $n$ differ from the frozen ones by $O(n^{-s-1})$, so by Weyl's inequality the terms of Theorem~6 are comparable to $n^{-6s}$ for $\alpha$, and summable
for $\alpha'$. In Theorem~11 the period is $3$ and the characteristic polynomial is a cubic. The gap at $-1$ has length at least $9|b|c^2$ for $\alpha$ and is $O(|b|^3c^2+(|b|+|c|)^{11/2})$ for
$\alpha''$ (exact Taylor expansion by computer algebra).
```

Replacement for item (i) of ``What remains'':

```latex
(i) Interior zeros of multiplicity at least $4$. Apart from the case in (iii), the condition cannot consist of (r2) and an $\ell^r$ condition. Theorem~8 settles the case that $0$ is the only zero and has
multiplicity $4$. For multiplicity $4$ at other points and $A(\pm2)\ne0$ the natural decomposition condition before Theorem~10 is the conjectured criterion. For multiplicity $6$ at $\sqrt2$, and for multiplicity $4$
at $1$ together with a zero at $2$, it is false in both directions (Theorems~10 and~11); the conjectured criterion contains the third-order normal form $\mathcal N_3$, and for multiplicities larger than $6$ terms of
higher order. None of these is proved for general $J$. For coefficients of bounded variation modulo a period the condition is given by Theorem~6.
```

Credits (add to the credits paragraph for Theorems 5–9):

```latex
\emph{Theorems 10 and 11.} That Lukic's modified conjecture is false is due to Yan \cite{Yan26} (critical points $0,\frac\pi2$ with multiplicities $3,3$; sufficiency fails); after a rotation his sequence is the
sequence $\alpha$ of Theorem~10. The failure of necessity, the Jacobi version, the proof through exact periodic spectra, Theorem~11 and the normal form $\mathcal N_3$ are new as far as we can tell.
```

New bibliography entry:

```latex
\bibitem{Simon2} B.~Simon, \emph{Orthogonal Polynomials on the Unit Circle, Part 2: Spectral Theory}, AMS Colloquium Publications 54, Providence, RI, 2005.
```

---

## 12. Disclosure

While looking for recorded material I opened `targets/jacobi-higher-order-criterion/blind_statements_A.md` by mistake (the statements file of another target, on the edge weight (2−x)⁴: a criterion under a differences condition in ℓ⁶ and an energy of KdV type). Nothing from it is used here.
