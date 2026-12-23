Curated by Paata Ivanisvili

# The natural criterion for Λ_A(J) < ∞ fails at multiplicity 6; the corrected criterion contains a cubic normal form (problem N149, target `jacobi-simon-counterpart-3`, constructor A)

Work started 02:36 PT, main result complete 05:15 PT, Tuesday 22 December 2026.

**STATUS: PARTIAL.** (Complete for interior multiplicities ≤ 6, multiplicities ≤ 2 at ±2, and coefficients of bounded variation modulo a period.)
The natural criterion (Lukic's decomposition of the coefficients into pieces that oscillate at the zeros of A) is **disproved in both directions**:
(1) for every A ≥ 0 with a zero of multiplicity ≥ 6 at √2 and A(−√2) ≠ 0 (Theorem 1);
(2) for every A ≥ 0 with a zero of multiplicity ≥ 4 at 1, a zero of multiplicity ≥ 2 at the edge 2, and A(−1) ≠ 0 (Theorem 2).
The **right criterion** contains one more explicit cubic term, the third-order normal form 𝒩_3 of the critical pieces. We **prove** it for all A with interior zeros of multiplicity ≤ 6 and zeros of multiplicity ≤ 2 at ±2, when the Verblunsky coefficients of J are of bounded variation modulo some period (Theorem 3); for general J it is stated as Conjecture C. In the same class the natural criterion is correct for interior multiplicities ≤ 4 and A(±2) ≠ 0 (Corollary 1). A characterization for general J is **not** proved.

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

**Corollary 1.** If in addition Σ_{i=1}^3 1/(m_{k_i}+1) ≥ 1 for every triple in (1.4), in particular if all interior zeros of A have multiplicity at most 4 and A(±2) ≠ 0, then for these α the natural criterion holds: Λ_A(J(α)) < ∞ ⟺ (1.2).

**Corollary 2 (the natural criterion fails at every rational point).** Let m_k ≤ 3 for all k, and let x_0 = 2cos θ_0 with θ_0 = πl/N ∈ (0, π).
(a) Let A have a zero of multiplicity 6 at x_0, and let 3θ_0 be noncritical, that is, x_0 ∉ {0, 1, −1} and A(2cos 3θ_0) ≠ 0. Let 1/8 < s ≤ 1/6, r_n = (n+1)^{−s}, c_0 > 0 small, α_n = 2c_0r_ncos(θ_0n) and α'_n = α_n − c_0³r_n³cos(3θ_0n)/(2sin²θ_0). Then α satisfies (1.2) but Λ_A(J(α)) = ∞, and Λ_A(J(α')) < ∞ but P_A(S)α' ∉ ℓ².
(b) Let A have a zero of multiplicity 2 at 2 and a zero of multiplicity 4 or 6 at x_0, and let 2θ_0 be noncritical, that is, x_0 ∉ {0, −1} and A(2cos 2θ_0) ≠ 0. Let b_n, c_n be as in Theorem 2 (b_0, c_0 small), α_n = b_n + 2c_ncos(θ_0n) and α''_n = α_n − b_nc_n²cos(2θ_0n)/sin²(θ_0/2). Then α satisfies (1.2) but Λ_A(J(α)) = ∞, and Λ_A(J(α'')) < ∞ but P_A(S)α'' ∉ ℓ².

(For θ_0 = π/4 in (a) and θ_0 = π/3 in (b) these are the sequences of Theorems 1 and 2, where the multiplicities may be larger.)

**Conjecture C.** Let m_k ≤ 3 for all k. Then for every J = J(α), α_n → 0: Λ_A(J) < ∞ if and only if (C) holds.

*Remarks.* (i) In Theorem 1, with β^{(±)}_n = c_0r_ne^{∓iπn/4}, one gets 𝒩_3(β)_n = −c_0³r_n³cos(3πn/4); in Theorem 2, with β^{(0)}_n = b_n, β^{(±)}_n = c_ne^{∓iπn/3}, 𝒩_3(β)_n = −4b_nc_n²cos(2πn/3). These are exactly the corrections of Theorems 1 and 2.
(ii) Corollary 1 follows from Theorem 3, because then 𝒩_3(β) ∈ ℓ² by Hölder (1/p = Σ1/(2m_{k_i}+2) ≥ ½). It applies, for example, if A has only one zero in [−2,2], of multiplicity 6 at 0 or at ±1: then every noncritical triple satisfies Σ1/(m_{k_i}+1) ≥ 1.
(iii) For larger multiplicities the normal form must be continued to the odd orders ≤ max m_k, with terms that contain the variations (S − e^{−iθ_k})^jβ^{(k)}; we do not write it down.
(iv) For general J ∈ 𝒥 (no Szegő preimage) the same statement should hold locally, with dj replaced by the third-order Taylor polynomial of the map (1.1) applied to Σβ^{(k)} + 𝒩_3(β); we have not tested this form.

### 1.4 Numerical facts [numerical]

- **(N1)** One harmonic: α_n = 2c cos(θ_0n + τ), θ_0 = πl/N, nine pairs (N, l) with N ≤ 11: no gap of the image J has order c²; the gap at 2cos 3θ_0 is κc³, κ = 2|sin 3θ_0|/sin²θ_0 (relative deviation at most 5·10^{−5}), and the correction −c³cos(3(θ_0n+τ))/(2sin²θ_0) (this is 𝒩_3) makes it O(c⁵).
- **(N2)** Several harmonics with random complex amplitudes, 8 configurations, N ≤ 12: every noncritical gap is 8|sin t||T|c³ + O(c⁵) at 2cos t, T = Σ c(w_1,w_2,w_3)a_1a_2a_3 over the triples with w_1w_2w_3 = e^{it} (relative deviation at most 3·10^{−4}); adding 𝒩_3 makes all noncritical gaps O(c⁵) and the edges O(c^{10}).
- **(N3)** Constant plus harmonic: the gap at 2cos 2θ_0 is 4|sin 2θ_0||b|c²/sin²(θ_0/2) to leading order. For θ_0 = π/3 this is 8√3|b|c², in agreement with the exact value √192|b|c² of Lemma 2.
- **(N4)** The sum rule itself for A = (x−√2)⁶ and s = 0.14 (`sum_rule_growth.py`): the dyadic block sums for α increase and are positive from the seventh block on (their ratios decrease towards the predicted 2^{1−6s} = 1.117); those for α' are negative and decrease in absolute value, with ratios increasing towards the predicted 2^{1−8s} = 0.920.
- **(N5)** On the Jacobi side, with a quadratic correction of the coefficients p, q as for multiplicity 4 (Theorem 8 of the sheet), the second-order gaps close, but the gap at 2cos 3θ_0 stays of third order (`quadratic_correction_gaps.py`, `third_order.py`, `gaps_periodic.py`).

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
| Remark (ii) (Hölder part) | [proved]; that the correction is needed otherwise: proved in the cases of Theorems 1 and 2 and Corollary 2 |
| Lemma 3 (gaps of small periodic matrices to third order, with the formula for 𝒩_3) | [proved]; tested numerically (`lemma3_check.py`: relative error O(c²) at 9 (N, h), edges included) |
| Lemma 4 (discrete Gagliardo–Nirenberg), Proposition 5 | [proved] |
| Theorem 3, Corollaries 1 and 2 | [proved], use Lemma 3, Lemma 4, (B1), (B3); Corollary 2 also checked for θ_0 = 2π/7 with the actual sequences (`corollary2_check.py`) |
| Conjecture C (general J(α)) | conjecture |
| (N1)–(N4) | [numerical] |
| Direct check of the actual sequences (Geronimus relations, local matrices J_k, k up to 10⁶; `local_gaps_check.py`): the gaps at −√2 and −1 agree with 2√2c_k³ and √192·b̂_kĉ_k² for α, and with O(k^{−s−1}) and √192·|b̂_k|³ĉ_k² for α', α'' | [numerical] |
| Approaches tried | Section 7 |
| Other code (`code_A/`): `szego_family.py`, `corrected_family.py` (N1); `three_wave_formula.py`, `normal_form_check.py` (N2); `edge_mix.py` (N3); `exact_n3.py`, `exact_n3_closed.py` (independent checks of Lemma 2 (i)); `quartic_symbol_circle.py`, `flat_wave_sextic.py` (cross-checks for 7.2 (ii)) | [numerical / exact] |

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

## 6. Proof of Theorem 3

### 6.1 Notation

We may assume that P = 2N is even (otherwise replace P by 2P). Put z_j = e^{iπj/N}, w_j = z_j^{−1}; indices j, h, k are taken mod P when they number Fourier modes. For n in the block B_k = {Pk, …, Pk+P−1} we have α_n = Σ_ha_h(k)w_h^n (discrete Fourier transform), and a_{−h}(k) = \overline{a_h(k)}, since α is real. Let ℋ_c be the set of h with θ_h := πh/N critical; it is symmetric and contains 0 and N. For h ∈ ℋ_c let m_h be the m of θ_h and p_h = 2m_h+2 ∈ {4, 6, 8}.
For a real P-periodic sequence α with Fourier coefficients a = (a_h), α_n = Σ_ha_hw_h^n, put A = max_h|a_h| and

  𝒯_h(a) = Σ c(w_{j_1},w_{j_2},w_{j_3}) a_{j_1}a_{j_2}a_{j_3} over the ordered triples with j_1+j_2+j_3 ≡ h and no j_i ≡ ±h.

(No denominator vanishes: w_{j_1}w_{j_2} = 1 would give j_3 ≡ h, and w_{j_2}w_{j_3} = 1 would give j_1 ≡ h.) For h ∉ ℋ_c let 𝒯^c_h be the part of 𝒯_h with j_1, j_2, j_3 ∈ ℋ_c; this is T_h of Theorem 3.

### 6.2 The gaps to third order

**Lemma 3.** There are δ_0, C > 0, depending only on P, such that for every real P-periodic α with A ≤ δ_0 the two-sided N-periodic matrix J(α) (formulas (1.1), m ∈ ℤ) has the following properties.
(a) For 1 ≤ h ≤ N−1 the gap near 2cos θ_h has length g_h and distance d_h from 2cos θ_h with |g_h − 8 sin θ_h |a_h − 𝒯_h(a)|| ≤ C(A²|a_h| + A⁵) and d_h ≤ C(A² + g_h).
(b) The edges are E_+ = 2cos ω_0 and E_- = −2cos ω_N with |ω_h − 2|a_h − 𝒯_h(a)|| ≤ C(A²|a_h| + A⁵) for h = 0, N.

*Proof.* *Step 1 (from the circle to J).* For |z| = 1 let S_n(z) = (1−α_n²)^{−1/2}[[z^{1/2}, −α_nz^{−1/2}], [−α_nz^{1/2}, z^{−1/2}]] ∈ SU(1,1) and Δ(z) = tr(S_{P−1}(z)⋯S_0(z)); it is real, and since P is even it does not depend on the choice of z^{1/2}. *Claim: Δ_J(2cos θ) = Δ(e^{iθ}), where Δ_J is the discriminant of J(α) (period N).* Let (Φ_n, Φ*_n) satisfy Φ_{n+1} = zΦ_n − α_nΦ*_n, Φ*_{n+1} = Φ*_n − α_nzΦ_n, and let σ_m = z^{−m}(Φ_{2m} + Φ*_{2m}). A direct computation (checked by computer algebra in `lemma3_check.py`) gives

  (z+z^{−1})σ_m = [(1−α_{2m−1})/(1−α_{2m+1})] σ_{m+1} + q_mσ_m + (1−α_{2m−1}²)(1−α_{2m−2}²) σ_{m−1}

with q_m as in (1.1). Hence y_m = c_mσ_m, c_{m+1}/c_m = (1−α_{2m−1})/((1−α_{2m+1})p_{m+1}), solves p_{m+1}y_{m+1} + q_my_m + p_my_{m−1} = (z+z^{−1})y_m with p_m as in (1.1). Over a period the recursion for (Φ, Φ*) has the matrix z^{N}ρS_{P−1}⋯S_0, ρ = ∏(1−α_n²)^{1/2}; c_{m+N}/c_m = ∏p_m^{−1} = ρ^{−1}, because ∏p_m² = ∏(1−α_n²) by (1.1). So a solution with S_{P−1}⋯S_0-multiplier λ gives y_{m+N} = λy_m. For z² ≠ 1 the map (Φ_{2m},Φ*_{2m}) ↦ (y_m, y_{m+1}) is injective (if σ_m = σ_{m+1} = 0, then Φ_{2m} = −Φ*_{2m} and σ_{m+1} is a nonzero multiple of (1−z²)Φ*_{2m}, so Φ*_{2m} = 0). So S_{P−1}⋯S_0 and the period matrix of J(α) have the same eigenvalues, and the claim holds for θ ∉ πℤ, hence for all θ. In particular, in (−2,2) the spectrum of J(α) is {2cos θ : |Δ(e^{iθ})| ≤ 2}.

*Step 2 (normal form).* Fix h, let z = z_he^{iη} with small η, z^{1/2} = z_h^{1/2}e^{iη/2}, and D_n = diag(z_h^{n/2}, z_h^{−n/2}). Then

  Ŝ_n := D_{n+1}^{−1}S_nD_n = (1−α_n²)^{−1/2} [[e^{iη/2}, −e^{−iη/2}α_nz_h^{−n−1}], [−e^{iη/2}α_nz_h^{n+1}, e^{−iη/2}]]

is P-periodic in n, D_P = ±I, so Δ(z) = ±tr ℳ with ℳ = Ŝ_{P−1}⋯Ŝ_0. All these matrices, and all matrices below, belong to the real algebra 𝒜 of matrices [[ū, v̄],[v, u]] (those commuting with x ↦ σ_1x̄), which is closed under sums, products and inverses. They depend real-analytically on (η, α) near (0,0), where Ŝ_n = I. Let V = ℳ^{1/P} (principal root), U⁰_n = Ŝ_{n−1}⋯Ŝ_0V^{−n}; this is P-periodic in n. Let Ū be the mean of U⁰_n over a period, U_n = U⁰_nŪ^{−1} and I+K = ŪVŪ^{−1}. Then

  Ŝ_n = U_{n+1}(I+K)U_n^{−1}, mean of U_n = I, ℳ = U_0(I+K)^PU_0^{−1}.  (6.1)

Write I+K = [[ū,v̄],[v,u]], |u|² − |v|² = det(I+K) = 1. Replacing α by −α conjugates every matrix by diag(1,−1); so u is even and v is odd in α. For matrices in 𝒜 near I with determinant 1, (I+K)^P is hyperbolic if and only if I+K is, and I+K is hyperbolic if and only if Re u > 1, that is, |v| > |Im u|. So for small η

  |Δ(z_he^{iη})| > 2 ⟺ |v(η,α)| > |Im u(η,α)|.  (6.2)

*Step 3 (the coefficient v).* For α = 0: Ŝ_n = diag(e^{iη/2}, e^{−iη/2}), U_n = I, u = e^{−iη/2}, v = 0. Taking means of the first-order terms in Ŝ_nU_n = U_{n+1}(I+K) (the first-order part of U_n has mean 0) gives the first-order part of v: the mean of −e^{iη/2}α_nz_h^{n+1}, that is, −e^{iη/2}z_ha_h. As v is odd in α,

  v(η,α) = −e^{iη/2}z_ha_h + O(A³), ∂_ηv = O(|a_h| + A³).  (6.3)

*Third order at η = 0.* Let s_n = (1−α_n²)^{−1/2}, s̄ = (∏_{n<P}s_n)^{1/P}, t_n = s̄^{−n}∏_{i<n}s_i; t_n is P-periodic and t_n = 1 + O(A²), s̄ = 1 + O(A²). At η = 0, Ŝ_n = s̄(t_{n+1}/t_n)(I + A_n) with A_n = [[0, F̄_n],[F_n, 0]], F_n = −α_nz_h^{n+1}. Apply the construction of Step 2 to I + A_n: I + A_n = U'_{n+1}(I+K')U'^{−1}_n, mean of U'_n = I. Then V = s̄V', U⁰_n = t_nU'⁰_n, and with τ the mean of t_n, Ū = [τI + mean((t_n−τ)(U'_n − I))]Ū' = τ(I + O(A³))Ū'. Hence I+K = s̄(I+O(A³))(I+K')(I+O(A³))^{−1} = s̄(I+K') + O(A⁴). The (2,1) entries are odd in α, so K_{21} = s̄K'_{21} + O(A⁵) = K'_{21} + O(A²|a_h| + A⁵).
Let U'_n = I + B_n with mean B_n = 0, and expand (I+A_n)(I+B_n) = (I+B_{n+1})(I+K') into homogeneous parts B = B¹+B²+…, K' = K¹+K²+… . Taking means (⟨·⟩ over a period): K¹ = ⟨A_n⟩, K² = ⟨A_nB¹_n⟩, K³ = ⟨A_nB²_n⟩, and B¹_{n+1} − B¹_n = A_n − K¹, B²_{n+1} − B²_n = A_nB¹_n − B¹_{n+1}K¹ − K². K¹_{21} = −z_ha_h. The cubic monomials of K³_{21} that contain a_h or a_{−h} = ā_h are O(A²|a_h|); to find the others put a_{±h} = 0. Then K¹ = 0, A_n = B¹_{n+1} − B¹_n, and summation by parts over the period gives

  K³ = ⟨(B¹_{n+1} − B¹_n)B²_n⟩ = −⟨B¹_{n+1}(B²_{n+1} − B²_n)⟩ = −⟨B¹_{n+1}A_nB¹_n⟩ (as ⟨B¹⟩ = 0).

With x_j = z_h/z_j (≠ 1 for j ≢ h), F_n = −z_hΣ_ja_jx_j^n and B¹_n = [[0, Ḡ_n],[G_n, 0]], G_n = −z_hΣ_ja_jx_j^n/(x_j−1). So

  K³_{21} = −⟨G_{n+1}F̄_nG_n⟩ = z_hΣ [x_j/((x_j−1)(x_l−1))] a_ja_lā_k over x_jx_l = x_k, that is, j + l − k ≡ h.

Here ā_k = a_{−k}, and w_jw_{−k}w_l = w_h, so x_j = w_j/w_h = 1/(w_{−k}w_l), x_l = 1/(w_jw_{−k}), and the coefficient is w_jw_{−k}/((1−w_{−k}w_l)(1−w_jw_{−k})) = c(w_j, w_{−k}, w_l). Dropping once more the terms with an index ≡ ±h, we obtain K³_{21} = z_h𝒯_h(a) + O(A²|a_h|). Since K'_{21} is odd in α, K'_{21} = K¹_{21} + K³_{21} + O(A⁵), so

  v(0,α) = K_{21} = −z_h(a_h − 𝒯_h(a)) + O(A²|a_h| + A⁵).  (6.4)

*Step 4 (the gap).* u is even in α: f(η) := Im u(η,α) = −sin(η/2) + O(A²), f' = −½ + O(A²+η²), f'' = O(A²+|η|). Let η_c be the zero of f near 0; |η_c| ≤ CA². For t = η − η_c, f = −(t/2)(1+O(A²)) + O(|t|³), because f''(η_c) = O(A²); and v = v_c + tv'_c + O(At²) with v_c = v(η_c,α), v'_c = ∂_ηv(η_c,α) = O(A). With s = |v_c| and β = Re(v̄_cv'_c) = O(As),

  |v|² − f² = s² + 2βt − (t²/4)(1 + O(A² + t²)).

If s = 0, this is negative for small t ≠ 0, and by (6.2) there is no gap. If s > 0, it is positive exactly for t in an interval (t_-, t_+) ∋ 0; solving t² (1+O(A²+t²)) = 4s² + 8βt with t = ±2sτ gives τ = 1 ± 2β/s + O(A²+s²), so t_± = ±2s + 4β + O(s(A²+s²)), and

  W := t_+ − t_- = 4s(1+O(A²)), midpoint of the gap in η: O(A² + As).

By (6.3) s = |v(0,α)| + O(|η_c|(|a_h|+A³)), so by (6.4) W = 4|a_h − 𝒯_h(a)| + O(A²|a_h| + A⁵).
(a) For 1 ≤ h ≤ N−1 the gap of J(α) near 2cos θ_h is the image of the gap in θ under 2cos (Step 1); its length is 4 sin(mid)sin(W/2) with mid = θ_h + O(A²+As), so g_h = 2W sin θ_h + O(A²s) = 8 sin θ_h|a_h − 𝒯_h(a)| + O(A²|a_h| + A⁵). Moreover d_h ≤ |2cos(mid) − 2cos θ_h| + g_h ≤ C(A² + As + g_h) ≤ C(A² + g_h), because s ≤ C(g_h + A²).
(b) α is real, so Δ(z̄) = Δ(z), and the gap near θ_0 = 0 is symmetric: {|θ| < ω_0} with ω_0 = W/2. The root of Δ_J = ±2 near 2 is simple for A = 0, so there is exactly one band edge near 2, and it is 2cos ω_0. In the same way, near θ_N = π the gap is {|θ−π| < ω_N}, and E_- = 2cos(π−ω_N). ∎

(`lemma3_check.py` tests the formulas of Lemma 3 for random real α with all Fourier coefficients of size c and one of size c³: the ratios of the two sides tend to 1 with an error O(c²), for 1 ≤ h ≤ N−1 and for h = 0, N.)

### 6.3 The criterion in terms of the local Fourier coefficients

**Proposition 5.** Let α be as in Theorem 3, P = 2N, and

  M_k = Σ_{h∈ℋ_c}|a_h(k)|^{p_h} + Σ_{h∉ℋ_c}|a_h(k) − 𝒯^c_h(a(k))|².

Then Λ_A(J(α)) < ∞ if and only if Σ_kM_k < ∞.

*Proof.* By (1.1) and Σ|α_{n+P}−α_n| < ∞ the assumption of (B1) holds with N. The coefficients of J_k in (B1) depend on α_n, Pk−1 ≤ n ≤ Pk+P. The P-periodic continuation α^{(k)} of α|_{B_k} differs from α there by at most e_k := Σ_{|n−Pk|≤2P}|α_{n+P}−α_n|, and Σe_k < ∞. So by Weyl's inequality all edges and gaps of J_k differ from those of J(α^{(k)}) by O(e_k). The terms in (B1) are Lipschitz functions of the edges in a neighbourhood of the free values; therefore Λ_A(J(α)) < ∞ ⟺ ΣF_k < ∞, where F_k is the k-th term in (B1) for J(α^{(k)}). The Fourier coefficients of α^{(k)} are a_h(k); A_k = max_h|a_h(k)| → 0, and we may use Lemma 3 for large k.
Fix k, omit it, and write M, A. Then M → 0 as k → ∞. For i ∈ ℋ_c, |a_i|⁸ ≤ |a_i|^{p_i} ≤ M, so |a_i| ≤ M^{1/8}; for h ∉ ℋ_c, |a_h| ≤ M^{1/2} + |𝒯^c_h(a)| ≤ M^{1/2} + CM^{3/8} ≤ CM^{3/8}. So

  A ≤ CM^{1/8}, max_{h∉ℋ_c}|a_h| ≤ CM^{3/8}.  (6.5)

Put G_h = g_h/(8 sin θ_h) for 1 ≤ h ≤ N−1 and G_h = ω_h/2 for h = 0, N. By Lemma 3, |G_h − |a_h − 𝒯_h(a)|| ≤ C(A²|a_h| + A⁵).
 - *h ∉ ℋ_c.* 𝒯_h − 𝒯^c_h consists of products with a noncritical factor, so by (6.5) it is O(A²M^{3/8}) = O(M^{5/8}), and also A²|a_h| + A⁵ = O(M^{5/8}). So |G_h − |a_h − 𝒯^c_h(a)|| ≤ CM^{5/8}, and |G_h² − |a_h − 𝒯^c_h(a)|²| ≤ CM^{5/8}(M^{1/2} + M^{5/8}) = o(M).
 - *h ∈ ℋ_c.* |G_h − |a_h|| ≤ C(A³ + A²|a_h|), so by x^p ≥ 2^{1−p}y^p − |x−y|^p (x, y ≥ 0) and (6.5), G_h^{p_h} ≥ 2^{1−p_h}|a_h|^{p_h} − o(1)|a_h|^{p_h} − CM^{12/8} (p_h ≥ 4), and G_h^{p_h} ≤ C|a_h|^{p_h} + CM^{12/8}.
In F_k the term of h ∉ ℋ_c (1 ≤ h ≤ N−1) is g_h²; the term of an edge is comparable to ω_h^{2μ(±2)+4} = ω_h^{p_h} (h = 0, N; m_h = μ(±2)+1), because 2 − 2cos ω is comparable to ω²; the term of h ∈ ℋ_c, 1 ≤ h ≤ N−1, is g_h²(g_h+d_h)^{2m_h}, which is at least g_h^{p_h} and, since d_h ≤ C(A²+g_h), at most C(g_h^{p_h} + A^{4m_h}g_h²). Here A^{4m_h}g_h² ≤ CA^{4m_h}(|a_h|² + A⁶) ≤ C(M^{m_h/2}M^{1/(m_h+1)} + M^{(4m_h+6)/8}) ≤ CM, because m_h/2 + 1/(m_h+1) ≥ 1 for m_h ∈ {1,2,3} and 4m_h + 6 ≥ 8. (The modes h and −h give the same gap.) Altogether, for large k,

  cM_k ≤ F_k ≤ CM_k,

and the proposition follows. ∎

### 6.4 Decompositions

**Lemma 4.** Let γ = (γ_n)_{n≥0} be bounded and Δγ_n = γ_{n+1}−γ_n. If γ ∈ ℓ⁶ and Δ²γ ∈ ℓ², then Δγ ∈ ℓ³. If γ ∈ ℓ⁸ and Δ³γ ∈ ℓ², then Δγ ∈ ℓ⁴.

*Proof.* Extending γ by 0 to n < 0 changes the differences only at finitely many places. *Claim:* for finitely supported u on ℤ, 2 ≤ p < ∞ and 1 ≤ r, s ≤ ∞ with 2/p = 1/r + 1/s, ‖Δu‖_p² ≤ C_p‖u‖_r‖Δ²u‖_s. Indeed with g_n = \overline{Δu_n}|Δu_n|^{p−2}, Σ|Δu_n|^p = ΣΔu_n g_n = −Σu_{n+1}(g_{n+1}−g_n), |g_{n+1}−g_n| ≤ C_p|Δ²u_n|(|Δu_n|+|Δu_{n+1}|)^{p−2}, and Hölder's inequality with the exponents r, s, p/(p−2) gives ‖Δu‖_p^p ≤ C‖u‖_r‖Δ²u‖_s‖Δu‖_p^{p−2}.
Let χ_M(n) = χ(n/M), χ smooth, χ = 1 on [0,1], χ = 0 on [2,∞), u = χ_Mγ. For i ≥ 1, ‖(Δ^iχ_M)Δ^{m−i}γ‖_2 ≤ CM^{−i}M^{1/2}‖γ‖_∞ → 0, so ‖Δ^mu‖_2 ≤ ‖Δ^mγ‖_2 + o(1) as M → ∞.
*m = 2:* the claim with p = 3, r = 6, s = 2 gives ‖Δu‖_3² ≤ C‖γ‖_6(‖Δ²γ‖_2 + o(1)); let M → ∞.
*m = 3:* the claim with p = 4, r = 8, s = 8/3, and for Δu with p = 8/3, r = 4, s = 2, gives ‖Δu‖_4² ≤ C‖u‖_8‖Δ²u‖_{8/3} and ‖Δ²u‖_{8/3}² ≤ C‖Δu‖_4‖Δ³u‖_2, hence ‖Δu‖_4³ ≤ C‖u‖_8²‖Δ³u‖_2, and again M → ∞. ∎

*Proof of Theorem 3.* By Proposition 5 we have to show that ΣM_k < ∞ is equivalent to (C).

*(i) ΣM_k < ∞ implies (C).* For h ∈ ℋ_c put β^{(h)}_n = a_h(k)w_h^n for n ∈ B_k, at the critical point θ_h; let β = 0 at the critical points that are not of the form πh/N. Then β^{(−h)} = \overline{β^{(h)}}. (S − w_h)β^{(h)} vanishes except at the last site of a block, where it is w_h^{n+1}(a_h(k+1) − a_h(k)), and |a_h(k+1) − a_h(k)| ≤ P^{−1}Σ_{n∈B_k}|α_{n+P} − α_n|; so (S − w_h)β^{(h)} ∈ ℓ¹ ⊂ ℓ², also (S − w_h)^{m_h}β^{(h)} ∈ ℓ², and β^{(h)} ∈ ℓ^{p_h}. On B_k, α_n − Σ_hβ^{(h)}_n = Σ_{h∉ℋ_c}a_h(k)w_h^n and 𝒩_3(β)_n = Σ_{h∉ℋ_c}𝒯^c_h(a(k))w_h^n (a product of three critical w_{j_i} that is not critical is a w_h with h ∉ ℋ_c). So ρ = α − Σβ^{(h)} − 𝒩_3(β) equals Σ_{h∉ℋ_c}(a_h(k) − 𝒯^c_h(a(k)))w_h^n on B_k, and ρ ∈ ℓ².

*(ii) (C) implies ΣM_k < ∞.* Let α = Σ_kβ^{(k)} + 𝒩_3(β) + ρ as in (C); write w_{(k)} = e^{−iθ_k} for the critical points and γ^{(k)}_n = β^{(k)}_nw_{(k)}^{−n}. Then Δ^{m_k}γ^{(k)} ∈ ℓ², γ^{(k)} ∈ ℓ^{2m_k+2}, so by Lemma 4 Δγ^{(k)} ∈ ℓ^{q_k} with q_k = 2, 3, 4 for m_k = 1, 2, 3. For three critical points, Δ(γ^{(k_1)}γ^{(k_2)}γ^{(k_3)}) ∈ ℓ², since 1/q_{k_1} + 1/(2m_{k_2}+2) + 1/(2m_{k_3}+2) ≥ ¼ + ⅛ + ⅛ = ½.  (6.6)
Let 𝒲 be the finite set of all w_h (h mod P), all w_{(k)} and all products w_{(k_1)}w_{(k_2)}w_{(k_3)}. For w ∈ 𝒲 choose a polynomial F_w with F_w(w) = 1 and with a zero of order 3 at every other point of 𝒲. We apply F_w(S) to the two sides of (C).
 – *To α:* near n ∈ B_k, α is Σ_ha_h(k)w_h^n up to a finite sum of |α_{n'+P}−α_{n'}|, n' near n. So F_w(S)α_n = a_h(k)w_h^n + (ℓ¹) if w = w_h, and F_w(S)α ∈ ℓ¹ if w is no w_h.
 – *To β^{(k)}:* if w ≠ w_{(k)}, then F_w(S) is divisible by (S − w_{(k)})³, and F_w(S)β^{(k)} ∈ ℓ². If w = w_{(k)}, F_w(S) − 1 is divisible by S − w, so F_w(S)β^{(k)} − β^{(k)} ∈ ℓ^{q_k}.
 – *To a term c·Γ_nW^n of 𝒩_3(β)*, W = w_{(k_1)}w_{(k_2)}w_{(k_3)} (not critical), Γ = γ^{(k_1)}γ^{(k_2)}γ^{(k_3)}: ΔΓ ∈ ℓ² by (6.6), so as before it is in ℓ² if w ≠ W, and Γ_nW^n + (ℓ²) if w = W.
 – *To ρ:* F_w(S)ρ ∈ ℓ².
Take first w = w_{(k)} critical. No term of 𝒩_3 has W = w, so: if w is no w_h, then β^{(k)} ∈ ℓ^{q_k} (6.7); if w = w_h, h ∈ ℋ_c, then a_h(k')w_h^n − β^{(h)}_n ∈ ℓ^{q_h} on the blocks B_{k'}, that is, the block sequence a_h satisfies a_h − γ^{(h)} ∈ ℓ^{q_h}, and since q_h ≤ p_h, a_h ∈ ℓ^{p_h}: Σ_{k'}|a_h(k')|^{p_h} < ∞.
Now take w = w_h with h ∉ ℋ_c. Then a_h(k')w_h^n − Σ_{W = w_h}c·Γ_nw_h^n ∈ ℓ², so a_h − Σ_{W=w_h}cΓ ∈ ℓ². Triples with a critical point that is not a θ_j have a factor γ^{(k)} ∈ ℓ^{q_k} by (6.7), and their Γ is in ℓ² by the exponents in (6.6). In the remaining terms replace each γ^{(j)} by the block sequence a_j; by a_j − γ^{(j)} ∈ ℓ^{q_j}, a_j, γ^{(j)} ∈ ℓ^{p_j} and (6.6) this changes the sum by a sequence in ℓ². So a_h − 𝒯^c_h(a) ∈ ℓ², that is, Σ_{k'}|a_h(k') − 𝒯^c_h(a(k'))|² < ∞. Hence ΣM_{k'} < ∞. ∎

*Proof of Corollary 2.* Let P = 2N. In both cases the sequence is a finite sum of terms f_nw_j^n with j ∈ J_0 ⊂ ℋ_c and g_nw_h^n with h ∉ ℋ_c, where f, g are of the form const·(n+1)^{−σ}, σ > 0, so |f_{n+1}−f_n| = O(n^{−1−δ}), δ > 0 (the same for g). Hence a_j(k) = f_{Pk} + O(k^{−1−δ}) for j ∈ J_0, a_h(k) = g_{Pk} + O(k^{−1−δ}) for h ∉ ℋ_c (g = 0 if there is no such term), and a_j(k) = O(k^{−1−δ}) for the other j ∈ ℋ_c. So 𝒯^c_h(a(k)) = 𝒯^c_h(f_{Pk}) + O(k^{−1−δ}), where only the entries with j ∈ J_0 are nonzero in 𝒯^c_h(f). By Proposition 5, Λ_A(J(α)) < ∞ if and only if Σ|f^{(j)}_n|^{p_j} < ∞ for j ∈ J_0 and Σ|g^{(h)}_n − 𝒯^c_h(f_n)|² < ∞ for h ∉ ℋ_c.
(a) J_0 = {±l}, f = c_0r_n. The only noncritical sums of three elements of J_0 are ±3l (l ± l ∓ l = l is critical), with the single triple (l, l, l), and c(w_l,w_l,w_l) = w_l²/(1−w_l²)² = −1/(4sin²θ_0); ±3l are distinct, because 6θ_0 ∉ 2πℤ. So 𝒯^c_{±3l} = −c_0³r_n³/(4sin²θ_0), and g = 0 for α, g^{(±3l)} = −c_0³r_n³/(4sin²θ_0) for α'. In both cases Σ|f|^{p_l} = c_0⁸Σr_n⁸ < ∞ (8s > 1). For α the sum over h ∉ ℋ_c is a multiple of Σr_n⁶ = ∞ (6s ≤ 1), so Λ_A(J(α)) = ∞; for α' it is finite, so Λ_A(J(α')) < ∞. (1.2) holds for α with β^{(±l)}_n = c_0r_ne^{∓iθ_0n} as in 4.4 (a), and P_A(S)α' ∉ ℓ² as in 4.4 (b), since 3θ_0 is noncritical.
(b) J_0 = {0, ±l}, f^{(0)} = b_n, f^{(±l)} = c_n. The noncritical sums of three elements of J_0 are ±2l from the orderings of (0, l, l), with

  c(1,w,w) + c(w,1,w) + c(w,w,1) = [w + w(1+w) + w²]/((1−w)²(1+w)) = 2w/(1−w)² = −1/(2sin²(θ_0/2)), w = w_l,

and possibly ±3l from (l, l, l), with terms O(c_n³) ∈ ℓ² (6s_1 > 1). So 𝒯^c_{±2l}(f) = −b_nc_n²/(2sin²(θ_0/2)) + (ℓ²) and 𝒯^c_h(f) ∈ ℓ² for the other h ∉ ℋ_c. For α, g = 0, and Σb_n²c_n⁴ = ∞; for α'', g^{(±2l)} = −b_nc_n²/(2sin²(θ_0/2)). Moreover Σb_n⁸ < ∞ and Σc_n^{p_l} < ∞ (p_l ∈ {6, 8}). So Λ_A(J(α)) = ∞ and Λ_A(J(α'')) < ∞. (1.2) for α and P_A(S)α'' ∉ ℓ² are proved as in 5.2. ∎

*Proof of Corollary 1.* If (1.2) holds, then (C) holds with the same β^{(k)}, because 𝒩_3(β) ∈ ℓ² (Hölder), and ρ := −𝒩_3(β). If (C) holds, then 𝒩_3(β) + ρ ∈ ℓ², and this real sequence can be added to β^{(k)} at the critical point 0 without changing (1.2). ∎

---

## 7. The corrected criterion: where it comes from, and what was tried

### 7.1 The three-wave normal form

A sum of waves α_n = Σ_ka_kw_k^n (w_k = e^{−iθ_k} critical) has an image J with a gap at every energy 2cos t for which e^{−it} is a product w_1w_2w_3 (the second order does not occur, because the circle functional is invariant under α ↦ e^{iγ}α). Its length at third order is 8|sin t| times the absolute value of T = Σc(w_1,w_2,w_3)a_1a_2a_3 (Lemma 3; before that found numerically, (N2)). If e^{−it} is critical, this is part of the critical component; otherwise it is a gap at a point where A need not vanish, of size a³, and it is square-summable only if the product of the three pieces is in ℓ². Adding 𝒩_3(β) to α cancels these gaps at third order (Lemma 3); the remaining gaps are of fifth order, and for m_k ≤ 3 the products of five pieces are in ℓ².

Exact instances: for one real harmonic at ±θ_0, only w³ and w̄³ are noncritical, with coefficient w²/(1−w²)² = −1/(4sin²θ_0), so 𝒩_3 = −c³cos(3θ_0n+3τ)/(2sin²θ_0); for θ_0 = π/4 this is α' − α of Theorem 1. For b at 0 and c at ±π/3 the noncritical combinations are ±2π/3, from the orderings of (1,w,w), w = e^{iπ/3}: w/((1−w²)(1−w)) + w/(1−w)² + w²/((1−w)(1−w²)) = −2, so 𝒩_3 = −2bc²·2cos(2πn/3), which is α'' − α of Theorem 2 and the exact zero of the leading term of H in 5.1 (ii).

### 7.2 The three suggested approaches

- **(iii) Direct computation (resolvent/Floquet).** This is what works here: Theorem 6 reduces the question, for coefficients of bounded variation modulo a period, to the gaps of the local periodic matrices, and the natural criterion controls only the gaps at the critical energies. It gives the counterexamples and predicts the correction.
- **(i) Inductive renormalisation (removing one zero at a time).** Folding with the Chebyshev polynomial T_N(J) moves the zeros 2cos(πl/N) to the edges ±2; for x⁴ the proof of Theorem 8 in the sheet uses the folded matrix 2−J². For multiplicity 6 it does not remove the obstruction (heuristically): the folded matrix is a block Jacobi matrix, and the third-order gap at 2cos 3θ_0 becomes a gap of the folded matrix at a noncritical energy. We did not find a renormalisation that avoids the normal form.
- **(ii) Large deviations and gems.** In the sum rules of Breuer–Simon–Zeitouni and Yan the sextic coefficient of a mixed resonance is the value of the weight at the three-wave point (Yan, Lemma 4.1). This is the same obstruction as in 7.1, seen from the coefficient side; we used it only as a cross-check.

### 7.3 What is not proved

Conjecture C is proved only for α of bounded variation modulo a period (Theorem 3). For general J the necessity part needs a positivity argument for the full functional, like those in the proofs of Theorem 8; and for multiplicities > 6 the normal form has to be continued beyond third order (remark (iii) in 1.3).

---

## 8. Bearing on N149, and what remains open

1. **The natural criterion is false from multiplicity 6 on.** If A has an interior zero of multiplicity 6 at x_0 = 2cos θ_0 (θ_0 a rational multiple of π, x_0 ∉ {0, ±1}, A(2cos 3θ_0) ≠ 0, all other multiplicities ≤ 6 and μ(±2) ≤ 2), then a decomposition of the coefficients into pieces that oscillate at the zeros of A with Lukic's conditions is neither sufficient nor necessary (Corollary 2 (a)); at √2 this also holds for every higher multiplicity and without restrictions on the other zeros (Theorem 1). It is also false for multiplicity 4 at x_0 together with a zero of multiplicity 2 at the edge 2 (Theorem 2, Corollary 2 (b)).
2. **The right criterion** is (C): decomposition plus the explicit cubic normal form 𝒩_3 plus an ℓ² error. It is proved for all A with interior multiplicities ≤ 6 and μ(±2) ≤ 2 when the Verblunsky coefficients of J are of bounded variation modulo some period (Theorem 3). This class contains the sequences of all examples above, and in it the criterion is explicit in the local Fourier coefficients (Proposition 5). In the same class the natural criterion is correct whenever all interior multiplicities are ≤ 4 and A(±2) ≠ 0 (Corollary 1), consistent with the recorded Theorems 8 and 9 of the sheet.
3. **Open:** (C) for general J(α) (Conjecture C); in particular the natural criterion (LJ) for interior zeros of multiplicity 4 at points other than 0, without a priori assumptions; multiplicities > 6 (normal forms beyond third order); and the version for J with eigenvalues outside [−2,2] (remark (iv) in 1.3).

---

## 9. Literature

Searches on 22 December 2026 (arXiv, August to December 2026, and works citing Lukic 2013, Breuer–Simon–Zeitouni 2018 and Yan 2026): only J. Yan, arXiv:2607.26419, and B. Missaoui, *Killip–Simon sum rules at infinite spectral multiplicity*, arXiv:2612.15714 (A ≡ 1 only) are relevant.

- **J. Yan, *A mixed-resonance counterexample to the Lukic conjecture*, arXiv:2607.26419 (2026), unrefereed**: Lukic's modified conjecture fails for critical points 0, π/2 with multiplicities 3, 3 (sufficiency direction). After rotation by π/4 his sequence is our α of Theorem 1, for the weight without the factor sin²θ. So the mechanism (third-order resonance) and the failure of sufficiency on the circle are **his**. Verdict for our part: *the failure of necessity (Theorem 1 (b)), the Jacobi version, the elementary proof through exact periodic spectra, Theorem 2 and Corollary 2 (edge zero and interior multiplicity 4; multiplicities (3,2,2,1) on the circle; all rational points), the explicit correction 𝒩_3, and the corrected criterion with its proof for bounded variation modulo a period (Theorem 3):* **NEW AS FAR AS WE CAN TELL.**
- M. Lukic, Constr. Approx. 38 (2013), 161–169: the modified conjecture. L. Golinskii, A. Zlatoš (Constr. Approx. 26 (2007)): if α ∈ ℓ⁴, Simon's filter condition is equivalent to the integral condition; no contradiction with Theorem 1, since s ≤ 1/6 there.
- Theorem 6 of the sheet (bounded variation modulo a period) is recorded in this collection.

---

## 10. Steps an auditor should attack hardest

1. **(B1)**, used as a black box: that the condition in (B1) is an equivalence for these J and that the term at a noncritical gap is g² (A ≠ 0 there).
2. **Lemma 3**: the correspondence between the circle and J (Step 1), the exact normal form with mean-one gauge and the treatment of the factors (1−α_n²)^{−1/2} (Step 3), the reindexing that gives c(w_j, w_{−k}, w_l), and the claim that the gap length is 4|v(η_c)| up to relative O(A²) (Step 4). A numerical test is `lemma3_check.py`.
3. **Proposition 5**: the bounds (6.5) and that every error term is o(M_k) or O(M_k); this is where m_k ≤ 3 is used (p_h ≤ 8, 3p_h ≥ 12).
4. **Theorem 3 (ii)**: the filters F_w(S), in particular that no term of 𝒩_3 has a critical product, and the exponents ¼ + ⅛ + ⅛ (Lemma 4).
5. **Lemma 1** and the direct proof of Theorem 1: the coefficients (1.1) for the pattern (index offsets), the splitting under the reflection, and that the gap near −√2 is the difference of one root of Q_1 and one root of Q_2. **Lemma 2 (ii)**: the exact Taylor coefficients (degree ≤ 10) of H, H_1, E_±, and (5.1).
6. The claim that α' and α'' do not satisfy (1.2): P_A(S)α' ∉ ℓ² needs that 3θ_0 (resp. 2θ_0) is not critical.
7. Fact 0, for the statements on the circle.

---

## 11. Proposed sheet text (LaTeX)

**(A) Status line** (``Our progress''), replace the last sentence ``Open: general $J$ for all other $A$ with a zero of multiplicity at least $4$ in $[-2,2]$.'' by:

```latex
For interior zeros of multiplicity $6$ the natural criterion (the analogue of Lukic's modified conjecture: a decomposition of the coefficients into pieces that oscillate at the zeros of $A$) is false in both
directions; if all interior zeros have multiplicity at most $6$ and $\pm2$ are zeros of multiplicity at most $2$, the right criterion contains one explicit cubic term, and it is proved for coefficients whose
Verblunsky coefficients are of bounded variation modulo a period (Theorems~10 and~11). Open: general $J$ for all other $A$ with a zero of multiplicity at least $4$ in $[-2,2]$.
```

**(B) After Theorem 9 and the paragraph following it:**

```latex
\medskip\noindent\textbf{Decomposition of the coefficients.} Let $\alpha=(\alpha_n)_{n\ge0}$ be real with $|\alpha_n|<1$ and $\alpha_n\to0$. Let $J(\alpha)$ be the Jacobi matrix of the image under
$e^{i\theta}\mapsto2\cos\theta$ of the measure on the circle with Verblunsky coefficients $\alpha$, and $w$ the density of its absolutely continuous part with respect to $\frac{d\theta}{2\pi}$. With $\alpha_{-1}=-1$,
\begin{equation}\label{eq:ger}
p_m^2=(1-\alpha_{2m-3})(1-\alpha_{2m-2}^2)(1+\alpha_{2m-1}),\qquad q_m=(1-\alpha_{2m-1})\alpha_{2m}-(1+\alpha_{2m-1})\alpha_{2m-2}
\end{equation}
\cite[Section~13.1]{Simon2}; $J(\alpha)\in\mathcal J$, and $\Lambda_A(J(\alpha))<\infty$ if and only if $\int W_A\log w\,d\theta>-\infty$ with $W_A(\theta)=A(2\cos\theta)\sin^2\theta$. Let $\theta_k$ be the zeros of
$W_A$ (the \emph{critical} points) and $2m_k$ their orders; $0$ and $\pi$ are always critical, $m_k=\frac12\mu(2\cos\theta_k)$ at interior points and $m_k=\mu(\pm2)+1$ at $0,\pi$. The natural analogue of
Lukic's modified conjecture \cite{Lu13} is
\begin{equation}\label{eq:lj}
\Lambda_A(J(\alpha))<\infty\iff\alpha=\sum_k\beta^{(k)}\ \text{ with }\ (S-e^{-i\theta_k})^{m_k}\beta^{(k)}\in\ell^2,\ \ \beta^{(k)}\in\ell^{2m_k+2}.
\end{equation}

\medskip\noindent\textbf{Theorem 10} (multiplicity at least $6$). \emph{Let $A\ge0$ have a zero of multiplicity at least $6$ at $\sqrt2$, and let $A(-\sqrt2)\ne0$; other zeros are arbitrary. Let $\frac18<s\le\frac16$,
$0<c_0\le\frac14$, $r_n=(n+1)^{-s}$, $\alpha_n=2c_0r_n\cos\frac{\pi n}4$ and $\alpha'_n=\alpha_n-c_0^3r_n^3\cos\frac{3\pi n}4$. Then $\alpha$ has a decomposition as in \eqref{eq:lj}, but
$\Lambda_A(J(\alpha))=\infty$; and $\Lambda_A(J(\alpha'))<\infty$, but $\alpha'$ has no such decomposition; even $\prod_k(S-e^{-i\theta_k})^{m_k}\alpha'\notin\ell^2$. In particular Lukic's modified conjecture fails in both
directions for real coefficients and the weight $(1-\cos(\theta-\frac\pi4))^3(1-\cos(\theta+\frac\pi4))^3(1-\cos\theta)(1+\cos\theta)$.}

\medskip\noindent\textbf{Theorem 11} (the corrected criterion). \emph{Let $A\ge0$ be a polynomial with interior zeros of multiplicity at most $6$ and $\mu(\pm2)\le2$. For $w_k=e^{-i\theta_k}$ and $\beta=(\beta^{(k)})$ with
$\beta^{(k')}=\overline{\beta^{(k)}}$ if $\theta_{k'}=-\theta_k$, let
\[
\mathcal N_3(\beta)_n=\sum\frac{w_{k_1}w_{k_2}}{(1-w_{k_2}w_{k_3})(1-w_{k_1}w_{k_2})}\,\beta^{(k_1)}_n\beta^{(k_2)}_n\beta^{(k_3)}_n,
\]
summed over the ordered triples of critical points whose sum is not critical. Let $\alpha$ be real, $|\alpha_n|<1$, $\alpha_n\to0$, and $\sum_n|\alpha_{n+P}-\alpha_n|<\infty$ for some $P\ge1$. Then $\Lambda_A(J(\alpha))<\infty$ if
and only if
\begin{equation}\label{eq:C}
\alpha=\sum_k\beta^{(k)}+\mathcal N_3(\beta)+\rho\quad\text{with }\beta^{(k)}\text{ as in \eqref{eq:lj} and }\rho\in\ell^2 .
\end{equation}
\textup{(a)} If all interior multiplicities are at most $4$ and $A(\pm2)\ne0$, then $\mathcal N_3(\beta)\in\ell^2$, and \eqref{eq:lj} holds for these $\alpha$.
\textup{(b)} If $A$ has a zero of multiplicity $6$ at $x_0=2\cos\theta_0$, $\theta_0\in\pi\mathbb Q$, and $3\theta_0$ is not critical \textup{(}$x_0\ne0,\pm1$ and $A(2\cos3\theta_0)\ne0$\textup{)}, then \eqref{eq:lj} fails in both directions.
\textup{(c)} The same holds if $A$ has a zero of multiplicity $4$ or $6$ at $x_0=2\cos\theta_0$, $\theta_0\in\pi\mathbb Q$, and a zero of multiplicity $2$ at $2$, and $2\theta_0$ is not critical; for $x_0=1$ this is true also for larger
multiplicities and for arbitrary other zeros with $A(-1)\ne0$ \textup{(}for example $A=(2-x)^2(x-1)^4$\textup{)}.}

\medskip We conjecture that \eqref{eq:C} is the criterion for all real $\alpha\to0$ and all $A$ as in Theorem~11. For zeros of multiplicity larger than $6$ the normal form has to be continued to higher odd orders.
For $\alpha$ as in (b), $\mathcal N_3$ is $-c_0^3r_n^3\cos(3\theta_0n)/(2\sin^2\theta_0)$ if $\beta$ is $2c_0r_n\cos(\theta_0n)$; three waves at critical frequencies open a gap of the local periodic matrix at a noncritical energy, and
$\mathcal N_3$ closes it.
```

**(C) Outline of the proofs** (after the outline for Theorems 8 and 9):

```latex
\emph{Theorem 10.} By Theorem~6 only the gaps of the local periodic matrices matter. For the pattern of $\alpha$ with $r_n$ frozen, $u=2c$, $v=\sqrt2c$, the matrix has period $4$ and commutes with a reflection, and its periodic
and antiperiodic characteristic polynomials factor: the edges are exactly $\pm2$, the gap at $0$ is closed, and the gap at $-\sqrt2$, where $A\ne0$, has length $|2v-4u/(s_1+s_2)|$, $s_1^2=(1+u)(2-v^2(1-u))$,
$s_2^2=(1-u)(2-v^2(1+u))$; this is $2\sqrt2c^3+O(c^5)$, and $O(c^5)$ for the pattern of $\alpha'$. The coefficients of the local matrix at site $n$ differ from the frozen ones by $O(n^{-s-1})$. So the terms of Theorem~6 at $-\sqrt2$ are
comparable to $n^{-6s}$ for $\alpha$, and all terms are summable for $\alpha'$.

\emph{Theorem 11.} Let $P=2N$, and let $a_h$ be the Fourier coefficients of $\alpha$ on a block of length $P$, $\theta_h=\frac{\pi h}N$, $A=\max_h|a_h|$. The spectrum of $J(\alpha)$ in $(-2,2)$ is the image of the spectrum on the circle; a mean-one
Floquet normal form of the Szeg\H{o} transfer matrices, computed to third order, shows that for the periodic continuation the gap at $2\cos\theta_h$ has length $8\sin\theta_h|a_h-T_h(a)|+O(A^2|a_h|+A^5)$, and the
edges are $\pm(2-4|a_h-T_h(a)|^2)$ up to such errors, where $T_h(a)$ is the sum of the coefficients of $\mathcal N_3$ over all triples of frequencies with sum $\theta_h$ (none equal to $\pm\theta_h$). By Theorem~6,
$\Lambda_A(J(\alpha))<\infty$ if and only if the block sums of $\sum|a_h|^{2m_h+2}$ over critical $h$ and of $\sum|a_h-T_h|^2$ over the other $h$ converge, where $T_h$ may be restricted to critical triples; the
condition $m_h\le3$ is used here. Conversely, \eqref{eq:C} is translated into these sums by finite difference operators that vanish to third order at all other relevant frequencies, together with the discrete
Gagliardo--Nirenberg inequality ($\Delta\gamma\in\ell^4$ if $\gamma\in\ell^8$ and $\Delta^3\gamma\in\ell^2$). For (b) and (c) one evaluates $T_{3h}$ and $T_{2h}$.
```

**(D) Replacement for item (i) of ``What remains'':**

```latex
(i) Interior zeros of multiplicity at least $4$. Apart from the case in (iii), the condition cannot consist of (r2) and an $\ell^r$ condition. Theorem~8 settles the case that $0$ is the only zero and has multiplicity $4$. For
multiplicities at most $6$ inside $(-2,2)$ and at most $2$ at $\pm2$, \eqref{eq:C} is the conjectured criterion; it is proved if the Verblunsky coefficients are of bounded variation modulo a period (Theorem~11). Open are general $J$ (even
for one zero of multiplicity $4$ at a point $x_0\ne0$), multiplicities larger than $6$, and matrices $J$ with eigenvalues outside $[-2,2]$. For coefficients of bounded variation modulo a period and every $A$ the condition is given by
Theorem~6.
```

**(E) Credits** (add to the paragraph on Theorems 5–9):

```latex
\emph{Theorems 10 and 11.} That Lukic's modified conjecture is false is due to Yan \cite{Yan26} (critical points $0,\frac\pi2$ with multiplicities $3,3$; sufficiency fails); after a rotation his sequence is the
sequence $\alpha$ of Theorem~10. The failure of necessity, the Jacobi version, the proof through exact periodic spectra, the normal form $\mathcal N_3$ and Theorem~11 are new as far as we can tell.
```

**(F) New bibliography entry:**

```latex
\bibitem{Simon2} B.~Simon, \emph{Orthogonal Polynomials on the Unit Circle, Part 2: Spectral Theory}, AMS Colloquium Publications 54, Providence, RI, 2005.
```

---

## 12. Disclosure

While looking for recorded material I opened `targets/jacobi-higher-order-criterion/blind_statements_A.md` by mistake (the statements file of another target, on the edge weight (2−x)⁴: a criterion under a differences condition in ℓ⁶ and an energy of KdV type). Nothing from it is used here.

---

## Errata after the audit (22 December 2026)

The text above is the audited version (md5 ffc2c7d5a1b1d428d22d4e65e5280f51); only this section was added. No statement and no proof of Theorems 1–3, Lemmas 1–4, Proposition 5 and Corollaries 1, 2 changes. The fixes are those of `audit_hostile_A.md`, Section 1. They concern the proposed sheet text of Section 11, the title, one remark and the credits; they are applied on the sheet N149 (Theorems 10 and 11 there).

- **F1** (title, first lines, Section 11 (A)). The natural criterion (1.2) is *in general* false for interior zeros of multiplicity 6, for example for A = (x−√2)⁶. It is not false for every such A: if the only zero of A in [−2,2] is 0, 1 or −1, with multiplicity 6, then (1.2) is the right condition in the class of Theorem 3 (Remark (ii) in 1.3).
- **F2** (Section 11 (A), (D)). The criterion (C) is a condition on the Verblunsky coefficients α of the measure on the circle, for matrices J = J(α), so with spectrum [−2,2]; it is not a condition on p_n, q_n. It is proved only for α of bounded variation modulo a period; for all α → 0 it is Conjecture C. A formulation in terms of p_n and q_n remains open.
- **F3** (Section 9, Section 11 (E)). The mechanism was foreseen by M. Lukic. In the introduction of Constr. Approx. 38 (2013) he writes that he is not confident that the modified conjecture is true: for α ∈ ℓ^p, p > 3, of generalised bounded variation, combinations φ_a+φ_b−φ_c of critical phases can be new exceptional points (Comm. Math. Phys. 306 (2011), Theorem 1.1; also Krüger), and for large multiplicities this could contradict the conjecture. Yan's preprint refutes only the implication "decomposition ⇒ finite integral".
- **F4** (Remark (iii) in 1.3, last paragraph of Section 11 (B)). For multiplicities larger than 6 it is not enough to continue the normal form to higher odd orders. Example (audit): A = x²(x−√2)⁸, α_n = 2c_n cos(πn/4) − c_n³cos(3πn/4) + 2e_n cos(πn/2), c_n = c_0(n+1)^{−s}, e_n = e_0(n+1)^{−t}, s > 1/10, t > 1/4, 4s+2t ≤ 1. Then (C) holds, but the gap at the critical energy 0 has length about 8e_n and is shifted by about 4√2c_n², so that Λ_A(J(α)) = ∞. So the conditions on the pieces β^{(k)} have to change too. The sheet only says that no precise conjecture is known for larger multiplicities.
- **F5** (Section 9). Yan's sequence becomes the sequence α of Theorem 1 after a rotation by −π/4 *and multiplication by the constant* e^{iπ/4}, which does not affect the finiteness of the integral.
