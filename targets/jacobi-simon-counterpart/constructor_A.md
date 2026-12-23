Curated by Paata Ivanisvili

# N149: a Jacobi counterpart of Simon's higher-order Szegő conjecture (constructor A)

Problem N149 (Target H of the fifteenth pass). Started 14:14 PT, Monday 21 December 2026; report complete 15:08 PT.
Source: F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, IMRN 2005, no. 3, 155–186, read in the version arXiv:math/0311469v3
(TeX and PDF; numbers below are those of the v3 PDF). It is quoted as [NPVY].

**STATUS: PARTIAL.** Complete, unconditional characterization for all weights A whose zeros in [−2,2] have multiplicity at most two; a sharp a priori theorem for all weights; a counterexample
showing that the literal counterpart is false as soon as A has an interior zero of multiplicity ≥ 4 (under a mild condition that holds for a single critical point).

* **The main claim of the brief is already in print**: it is Theorem 6.4 of [NPVY] itself (Appendix, a few pages before the passage quoted on the sheet). It is not claimed here. It is re-proved as a special case of Theorem 2.
* **Theorem 1** (every nonnegative polynomial A): if dj ∈ ℓ⁴, then Λ_A(J) < ∞ if and only if the quadratic condition (r2) holds.
* **Theorem 2** (all zeros of A in [−2,2] are interior and double, at arbitrary points): Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ⁴. No a priori assumption.
* **Theorem 3** (A has an interior zero of multiplicity ≥ 4, under a mild condition that holds for a single critical point): (a) (r2) together with dj ∈ ℓ^r for all r > 4 does not imply Λ_A(J) < ∞;
  (b) Λ_A(J) < ∞ implies neither (r2) nor dj ∈ ℓ⁴. So for these A no condition of the form "(r2) and dj ∈ ℓ^r" is a characterization.
* **Theorem 4** (by-product on the circle, the model statement): Simon's conjecture is true when all multiplicities m_k are equal to 1, for any number of points.
* **Theorem 5** (extension of Theorem 2): double zeros at 2 and −2 are also allowed.

*Not claimed:* a characterization when A has a zero of multiplicity ≥ 4 (inside or at ±2); explicit constants.

---

## 0. Claim ledger

| Claim | Tag |
|---|---|
| Main claim of the brief (A = U_l²) | KNOWN: [NPVY], Theorem 6.4; here a special case of Theorem 2 |
| Lemma 3.1 (two-sided sum rule and positivity) | [proved] (standard, included for completeness) |
| Lemma 4.2 (explicit cubic symbol of H_A) | [proved]; checked numerically (`code_A/check_cubic.py`) |
| Theorem 1 (all A, dj ∈ ℓ⁴) | [proved], uses [NPVY] Theorem 1.4 and Corollary 2.3 |
| Proposition 7.1 (lower bound of the resonant quartic form) | [proved]; checked numerically (`check_limit.py`, `check_quartic.py`) |
| Theorem 2 with the two-sided inequality (Proposition 8.1) | [proved], uses in addition Denisov's theorem (Rakhmanov's theorem for Jacobi matrices) |
| Theorem 3(a) (counterexample to sufficiency) | [proved], uses [NPVY] Theorem 1.4; growth checked numerically (`check_limit.py`, part 2) |
| Lemma 9.1 (exact value of F for one frequency) and Theorem 3(b) (counterexample to necessity) | [proved], uses Section 7 and one identity between rational functions of e^{iθ}, proved by exact computer algebra (`quartic_symbolic.py`); uses [NPVY] Theorem 1.4 and Corollary 2.3; checked numerically (`check_necessity.py`) |
| Theorem 4 (circle, all m_k = 1) | [proved], uses Rakhmanov's theorem; independent of [NPVY]; checked numerically (`check_circle.py`) |
| Lemma 11.2 (second KdV energy is coercive) | [proved], one-variable inequality verified by interval arithmetic (`kdv_certificate.py`) |
| Theorem 5 (double zeros at ±2 allowed) | [proved], depends on Section 11; checked numerically (`check_endpoints.py`) |
| Minimization of H_A/(Q+ℓ⁴) over small perturbations stays away from 0 (`check_coercivity.py`) | [numerical] |

---

## 1. Setting and statements

**Matrices.** J is a bounded half-line Jacobi matrix, Je_n = p_n e_{n−1} + q_n e_n + p_{n+1} e_{n+1} (n ≥ 1), Je_0 = q_0e_0 + p_1e_1, with p_n > 0, q_n ∈ ℝ; σ is
the spectral measure of e_0. J_0 is the free matrix (p ≡ 1, q ≡ 0). The perturbation is coded in one real sequence x = dj on ℤ:

  x_{2n} = 2(p_n − 1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0.  (1.1)

𝒥 is the class of [NPVY], Theorem 1.4: the spectrum of J is [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] discrete, with ±2 as its only possible accumulation points. If x_j → 0, then J − J_0 is compact and
J ∈ 𝒥 by Weyl's theorem.

**The functional.** Let A be a polynomial, A ≥ 0 on ℝ, A ≢ 0. For J ∈ 𝒥, [NPVY] define

  Λ_A(J) = Σ_{x∈X} F_A(x) + (1/2π) ∫_{−2}^{2} log( √(4−x²) / (2πσ'_{ac}(x)) ) A(x) √(4−x²) dx ∈ (−∞, +∞],  F_A(x) = |∫_{±2}^{x} A(t)√(t²−4) dt|.

So the condition Λ_A(J) < ∞ contains both the integral condition and the convergence of the sum over the discrete spectrum.

**The quadratic condition.** Put a(φ) = A(2cos φ), 𝕋 = ℝ/2πℤ. By the Fejér–Riesz theorem a(φ) = |b(e^{iφ})|² with a polynomial b with real coefficients. Let (Sx)_j = x_{j+1}. The
condition "⟨A(J_0)dj,dj⟩ < ∞" of [NPVY], (47), is understood as

  (r2)  b(S)x ∈ ℓ²(ℤ).

If the zeros of A in [−2,2] are x_1, …, x_N with multiplicities μ_k (even numbers, since A ≥ 0), (r2) is equivalent to ∏_k(S² − x_kS + 1)^{μ_k/2}x ∈ ℓ²: the two polynomials differ by a factor without zeros on the
unit circle, and such a factor gives a convolution operator that is invertible on ℓ² and on ℓ^∞, with an exponentially decaying convolution inverse. (For x_k = ±2, S² ∓ 2S + 1 = (S ∓ 1)².)
For A = U_l², U_l(2cos φ) = sin lφ / sin φ, l ≥ 2, the zeros are 2cos(πk/l), 1 ≤ k ≤ l−1, all interior and double, and (r2) reads: x_j + x_{j+2} + … + x_{j+2l−2} ∈ ℓ², that is, sums of
l consecutive dp's and of l consecutive dq's are in ℓ².

**Theorem 1.** Let A ≥ 0 be a polynomial, A ≢ 0, with zeros of any multiplicity anywhere (also at ±2). Let J be such that dj ∈ ℓ⁴. Then Λ_A(J) < ∞ if and only if (r2) holds.

**Theorem 2.** Let A ≥ 0 be a polynomial, A(2) ≠ 0, A(−2) ≠ 0, all of whose zeros in (−2,2) are double. Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ⁴.
(For the implication "⇐" the assumption J ∈ 𝒥 is automatic.) Moreover there are δ, c, C > 0, depending on A, such that for all finitely supported real x on ℤ with ‖x‖_∞ ≤ δ

  c( ⟨A(J_0)x,x⟩ + ‖x‖_4^4 ) ≤ H_A(x) ≤ C( ⟨A(J_0)x,x⟩ + ‖x‖_4^4 ),

where H_A(x) is the functional (3.2) of the two-sided matrix J_0 + x.

**Theorem 3.** Let A ≥ 0 be a polynomial with a zero x_0 = 2cos θ ∈ (−2,2) of multiplicity ≥ 4, and suppose that at least one of the numbers A(2), A(−2), A(x_0² − 2), A(2 − x_0²) is different from 0 (this holds if x_0 is the only zero
of A in [−2,2]). Let J be given by

  dj_j = (j+1)^{−1/4} cos(θj + τ_0), j ≥ 1,  τ_0 = 0 if x_0 ≠ 0, τ_0 = π/4 if x_0 = 0.

(a) dj ∈ ℓ^r for every r > 4 and (S² − x_0S + 1)dj ∈ ℓ², so that (r2) holds, but Λ_A(J) = ∞.
(b) There is a Jacobi matrix J' with |dj'_j − dj_j| = O(j^{−1/2}) such that Λ_A(J') < ∞, although dj' ∉ ℓ⁴ and (r2) fails for J'.

**Theorem 4.** Let α = (α_n)_{n≥0} be the Verblunsky coefficients of a probability measure on the unit circle with infinite support and density w of the absolutely continuous part, and let
θ_1, …, θ_N be distinct points of 𝕋. Then

  ∫ ∏_{k=1}^N (1 − cos(θ − θ_k)) log w(θ) dθ/2π > −∞  ⟺  α ∈ ℓ⁴ and ∏_{k=1}^N (S − e^{−iθ_k}) α ∈ ℓ².

**Theorem 5.** The statement of Theorem 2, including the two-sided inequality, holds for every polynomial A ≥ 0 all of whose zeros in [−2,2] have multiplicity 2 (zeros at 2 and −2 allowed).

**What is the correct counterpart?** In the variable φ, x = 2cos φ, an interior zero of A of multiplicity 2m corresponds to m_k = m in Simon's conjecture, whose ℓ^p condition is α ∈ ℓ^{2max m_k + 2}. Theorem 2 is
therefore exactly the counterpart of Simon's conjecture in the case when all m_k = 1, and Theorem 3 shows that for m_k ≥ 2 the counterpart is false in a strong sense: one critical point is enough, no exponent r > 4 makes the conditions sufficient, and (r2) itself is not necessary. By Theorem 1 the exponent 4 is always sufficient. (On the circle one critical point is harmless; the difference is that a Jacobi matrix has quadratic resonances, see Section 9.) A double zero at ±2 has
order 4 in φ, so that the literal analogy (m = 2) would suggest ℓ⁶; by Theorem 5 the right exponent is still 4.

---

## 2. What the source contains, and what is used from it

*Appendix of [NPVY].* Notation there: U_l(ζ^{−1}+ζ) = (ζ^{−l} − ζ^l)/(ζ^{−1} − ζ), so U_l has **degree l − 1**, and T_l(2cos φ) = 2cos lφ. The Appendix works with two-sided matrices ("It is more convenient (uniform) to use two sided
Jacobi matrices acting in l²(ℤ)"), while Λ_A(J) itself is defined only for half-line matrices with spectrum [−2,2] ∪ X; for finite perturbations of J_0 one has H_A = Λ_A.
- *Proposition 6.3.* "Let A(z) = U_l²(z). Then Λ_A(J) < ∞ if and only if T_l(J) − T_l(J_0) is Hilbert–Schmidt."
- *Theorem 6.4.* "Let A(z) = U_n²(z). Then Λ_A(J) < ∞ if and only if {Σ_{k=1}^n u_{j+k}} ∈ l², {Σ_{k=1}^n q_{j+k}} ∈ l², {u_j²} ∈ l², {q_j²} ∈ l², where u_j = p_j² − 1."
This is the main claim of the brief (u_j = 2dp_j + dp_j², so under dp ∈ ℓ⁴ the sums of u and of 2dp differ by ℓ² terms). The proof in [NPVY] is the one sketched in the brief: diagonals l, l−1, l−2 of T_l(J). The Hilbert–Schmidt
condition contains the condition on the discrete spectrum, because Λ_A does. The sheet N149 quotes Proposition 6.3 but not Theorem 6.4 and should be corrected.

*Facts used below as black boxes.*
- **(N1)** [NPVY, Theorem 1.4]: for A ≥ 0 and J ∈ 𝒥, Λ_A(J) < ∞ if and only if the series Σ_{k≥0} h_k(J) converges, where (their (11))
  h_k(J) = −a log p_{k+1} + ⟨(Φ(J) − Φ(J_0))e_k, e_k⟩, and then the sum is Λ_A(J). Here Φ is the polynomial of degree deg A + 2 with Φ'(z) = zA(z) − (1/π)∫_{−2}^2 (A(x)−A(z))/(x−z) √(4−x²)dx, and a = (1/π)∫_{−2}^2 A√(4−x²)dx.
- **(N2)** [NPVY, (10) and the remark after (11)]: if J(n) is the matrix with p(n)_k = p_k, q(n)_k = q_k for k < n and p(n)_k = 1, q(n)_k = 0 for k ≥ n, then Λ_A(J(n)) = Σ_k h_k(J(n)) =: H_A^+(J(n)).
- **(N3)** [NPVY, Corollary 2.3]: lim inf_n Λ_A(J(n)) ≥ Λ_A(J).
- **(N4)** [S. Denisov, Proc. AMS 132 (2004), 847–852]: if the essential spectrum of J is [−2,2] and σ'_{ac} > 0 a.e. on [−2,2], then p_n → 1 and q_n → 0.

If Λ_A(J) < ∞ for some J ∈ 𝒥, then log(1/σ'_{ac}) is integrable with the weight A√(4−x²), which is positive a.e., so σ'_{ac} > 0 a.e. and (N4) applies.

---

## 3. Two-sided finite perturbations: the sum rule

Let 𝓕 be the set of finitely supported real sequences x on ℤ with x_{2n} > −2. J = J_0 + x is the two-sided Jacobi matrix with p_n = 1 + x_{2n}/2, q_n = x_{2n+1} (n ∈ ℤ), J_0 the free two-sided matrix.
Let T_k(2cos φ) = 2cos kφ and write

  4 sin²φ · a(φ) = Σ_{k=0}^{K} s_k cos kφ,  K = deg A + 2,  (3.1)

  H_A(x) := −s_0 Σ_n log p_n − (1/2) Σ_{k=1}^{K} (s_k/k) tr( T_k(J) − T_k(J_0) ).  (3.2)

This is the functional of [NPVY]: a = (1/π)∫_0^π A(2cos φ)4sin²φ dφ = s_0, and Φ = −(1/2)Σ_{k≥1}(s_k/k)T_k + const. Indeed, by their (9), Φ' is the polynomial part at infinity of A(z)√(z²−4). With z = ζ + ζ^{−1}, |ζ| < 1,
A(z)(ζ^{−1}−ζ)² = −(1/2)Σ_k s_k(ζ^k + ζ^{−k}), so A(z)√(z²−4) = −(1/2)Σ_k s_k [U_k(z) + 2ζ^k/(ζ^{−1}−ζ)], and U_k = T_k'/k for k ≥ 1.

**Lemma 3.1.** For x ∈ 𝓕 there are a function α(ζ), analytic in |ζ| < 1 and rational, with |α(e^{iφ})| ≥ 1 for φ ∉ πℤ, and finitely many ζ_j ∈ (−1,1)∖{0} such that

  H_A(x) = (1/2π) ∫_{−π}^{π} a(φ) 4sin²φ log|α(e^{iφ})| dφ + Σ_j G_A(ζ_j),  G_A(±e^{−η}) = ∫_0^η 4 sinh²s · A(±2cosh s) ds ≥ 0 (η > 0).

In particular H_A(x) ≥ 0, and |α(e^{−iφ})| = |α(e^{iφ})|. For 0 < φ < π, α(e^{iφ}) is determined as follows: the solution u of p_{n+1}u_{n+1} + q_nu_n + p_nu_{n−1} = 2cos φ · u_n with u_n = e^{−iφn} for n near −∞ has the form
u_n = α e^{−iφn} + β e^{iφn} for n near +∞.

*Proof.* Let x_j = 0 for |j| ≥ 2L − 2, z = ζ + ζ^{−1}, 0 < |ζ| < 1. Let u^± be the solutions of p_{n+1}u_{n+1} + q_nu_n + p_nu_{n−1} = zu_n with u^−_n = ζ^{−n} for n ≤ −L and u^+_n = ζ^n for n ≥ L. The values u^±_n are Laurent polynomials in ζ with real
coefficients. W = p_{n+1}(u^−_nu^+_{n+1} − u^−_{n+1}u^+_n) does not depend on n; put α = W/(ζ − ζ^{−1}). For n ≥ L, u^−_n = αζ^{−n} + βζ^n with this α.

(i) *Taylor coefficients at 0.* Let J^{(M)} be the restriction of J to [−M,M], M > L. Then det(z − J^{(M)}) = (∏p_n) y_{M+1}, where y is the solution with y_{−M−1} = 0, y_{−M} = 1, i.e. y = (ζ^{−M−1}u^− − ζ^{M+1}ũ)/(ζ^{−1} − ζ), ũ_n = ζ^n for n ≤ −L.
For n ≥ L, ũ_n = γζ^{−n} + γ'ζ^n, with γ, γ' independent of M. Hence y_{M+1} = [αζ^{−2M−2} + β − γ − γ'ζ^{2M+2}]/(ζ^{−1}−ζ), and since for J_0 the same quantity is (ζ^{−2M−2} − ζ^{2M+2})/(ζ^{−1}−ζ),
det(z − J^{(M)})/det(z − J_0^{(M)}) → (∏p_n)α(ζ) as M → ∞, locally uniformly in 0 < |ζ| < 1. On the other hand z − t = ζ^{−1}(1 − tζ + ζ²) and −log(1 − tζ + ζ²) = Σ_{k≥1}T_k(t)ζ^k/k for t in a bounded set and small |ζ|, so
log[det(z − J^{(M)})/det(z − J_0^{(M)})] = −Σ_k (ζ^k/k) tr(T_k(J^{(M)}) − T_k(J_0^{(M)})). For fixed k and M > L + 2k the trace equals τ_k := tr(T_k(J) − T_k(J_0)) (only diagonal entries at distance ≤ k from the support matter, and there the
truncation is not felt), and it is bounded by C^k uniformly in M. So for small |ζ|

  log α(ζ) = −Σ_n log p_n − Σ_{k≥1} (τ_k/k) ζ^k.  (3.3)

In particular the rational function α (its only possible poles are 0 and ±1) is analytic in |ζ| < 1, and α(0) = ∏p_n^{−1} > 0.

(ii) *Zeros.* If α(ζ) = 0, 0 < |ζ| < 1, then u^− is proportional to u^+, so it is an ℓ² eigenvector, z is an eigenvalue of the self-adjoint operator J, z ∈ ℝ∖[−2,2] and ζ ∈ (−1,1)∖{0}. Let ζ_j be the zeros, repeated with
multiplicity; there are finitely many.

(iii) *Boundary values.* For ζ = e^{iφ}, 0 < φ < π, z = 2cos φ is real and u^−, \bar{u^−} are solutions of the same equation. Comparing their Wronskian for n near −∞ and +∞ gives (|α|² − |β|²)(ζ − ζ^{−1}) = ζ − ζ^{−1}, i.e. |α|² = 1 + |β|² ≥ 1. The
coefficients are real, so |α(e^{−iφ})| = |α(e^{iφ})|. At ζ = ±1, α has at most a simple pole, and it does not vanish there by continuity.

(iv) *Jensen's formula.* Let b_j(ζ) = |ζ_j|(1 − ζ/ζ_j)/(1 − ζ_jζ) and g = α/∏b_j. Then g has no zeros in |ζ| ≤ 1 and at most simple poles at ±1, so log g is, up to multiples of log(1 ∓ ζ), analytic in a neighbourhood of the closed disc, and
log|g| = log|α| on the circle. Hence log g(0) = (1/2π)∫log|α|dφ and the k-th Taylor coefficient of log g is (1/π)∫log|α| cos kφ dφ. With (3.3) and log b_j = log|ζ_j| + log(1 − ζ/ζ_j) − log(1 − ζ_jζ),

  (1/2π)∫log|α|dφ = −Σlog p_n + Σ_j log|ζ_j|^{−1},  (1/π)∫log|α|cos kφ dφ = −τ_k/k + Σ_j(ζ_j^{−k} − ζ_j^k)/k.

Multiply the first identity by s_0, the k-th by s_k/2, and add: (1/2π)∫4sin²φ a log|α| dφ = H_A(x) − Σ_jG(ζ_j), G(ζ) = −s_0 log|ζ|^{−1} − (1/2)Σ_k(s_k/k)(ζ^{−k} − ζ^k). For ζ = ±e^{−η}, dG/dη = −Σ_k s_k(±1)^k cosh kη = −[4sin²φ a(φ)] at φ = iη or π + iη,
which is 4sinh²η A(±2cosh η), and G → 0 as η → 0. So G = G_A. ∎

---

## 4. The quadratic and the cubic part of H_A

By (3.2), H_A(x) = Σ_{n∈ℤ} h(x_{2n+i} : |i| ≤ 2K), where h is a polynomial minus s_0log(1 + x_{2n}/2), h(0) = 0. Expanding h at 0 we get, for x ∈ 𝓕 with ‖x‖_∞ ≤ 1,

  H_A(x) = T_2(x,x) + T_3(x,x,x) + T_4(x,x,x,x) + R(x),  |R(x)| ≤ C Σ_j|x_j|^5,  (4.1)

  T_d(y^1,…,y^d) = Σ_{n∈ℤ} Σ_{i} c_d(i_1,…,i_d) y^1_{2n+i_1}⋯y^d_{2n+i_d},  c_d real, symmetric, finitely supported.

(The linear part is a finite sum of shifts of c·x_{2n} + c'·x_{2n+1}; it vanishes because H_A(x) ≥ 0 and H_A(−x) ≥ 0 for small x.) By Hölder, |T_d(y^1,…,y^d)| ≤ C∏‖y^l‖_{r_l} if Σ1/r_l = 1. The *symbol* is
ĉ_d(φ_1,…,φ_d) = Σ_i c_d(i)e^{i(φ_1i_1+…+φ_di_d)}, a trigonometric polynomial. For sequences y^l_j = e^{iφ_lj} the inner sum in T_d equals e^{2inΣ}ĉ_d(φ), Σ = φ_1+…+φ_d, so only the values of ĉ_d on {Σ ∈ πℤ} matter.

**Lemma 4.1.** ĉ_2(φ,−φ) = a(φ) and ĉ_2(φ,π−φ) = 0. Hence T_2(x,x) = Q(x) := (1/4π)∫_{−π}^{π} a(φ)|x̂(φ)|²dφ = (1/2)⟨A(J_0)x,x⟩ = (1/2)‖b(S)x‖_2², x̂(φ) = Σ_jx_je^{−iφj}.

**Lemma 4.2.** Let Σ = φ_1+φ_2+φ_3 and φ_l ∉ πℤ. Then

  ĉ_3(φ_1,φ_2,φ_3) = −(1/12) Σ_{i=1}^3 a(φ_i) ∏_{l≠i} κ_σ(φ_l),  κ_0(φ) = cot(φ/2) if Σ ≡ 0,  κ_π(φ) = tan(φ/2) if Σ ≡ π (mod 2π).

*Proof of both lemmas.* (Lemma 4.1 is Lemma 6.8 of [NPVY]; we include a proof because it is the same computation.) Extend everything to complex bounded sequences x = Σ_{l=1}^d ξ_le^{iφ_lj} with Σ ∈ πℤ and let F_d(ζ) be the coefficient of ξ_1⋯ξ_d in

  −log p_n − Σ_{k≥1}(ζ^k/k)⟨T_k(J)e_n,e_n⟩ = −log p_n + ⟨log(ζ(z − J))e_n,e_n⟩ (|ζ| small, z = ζ+ζ^{−1}).

Let ℓ_A be the linear functional on power series with ℓ_A(1) = s_0, ℓ_A(ζ^k) = s_k/2 (k ≥ 1). By (3.2), d!·ĉ_d(φ) = ℓ_A(F_d) (this quantity does not depend on n because e^{2inΣ} = 1). Note that

  ℓ_A[ (1+ζe^{iφ})/(1−ζe^{iφ}) + (1+ζe^{−iφ})/(1−ζe^{−iφ}) ] = ℓ_A[2 + 4Σ_kζ^kcos kφ] = 2·4sin²φ a(φ),  (4.2)

  ℓ_A[(1+ζ)/(1−ζ)] = 4sin²0·a(0) = 0,  ℓ_A[(1−ζ)/(1+ζ)] = 4sin²π·a(π) = 0.  (4.3)

*Operators.* Let V_l be the operator J − J_0 for x_j = e^{iφ_lj}, and |ϑ⟩ the sequence e^{iϑn}. Then dp_n = e^{2iφ_ln}/2, dq_n = e^{iφ_l(2n+1)}, and

  V_l|ϑ⟩ = [½e^{−iϑ} + e^{iφ_l} + ½e^{2iφ_l+iϑ}] |ϑ+2φ_l⟩ = e^{iφ_l}(1 + cos(ϑ+φ_l)) |ϑ+2φ_l⟩.  (4.4)

Let R = (z − J_0)^{−1}, R|ϑ⟩ = (z − 2cos ϑ)^{−1}|ϑ⟩, and let tr₀(B) = ⟨Be_n,e_n⟩ for products B of such operators that commute with the translation n → n+1; tr₀(B) = (1/2π)∫B(ϑ)dϑ if B|ϑ⟩ = B(ϑ)|ϑ⟩, and tr₀ is cyclic on such products (shift ϑ). From
(d/ds)tr₀(log(z−J_0−sV)) = −tr₀((z−J_0−sV)^{−1}V) the terms of order 2 and 3 of tr₀(log(z−J)) are −½tr₀((RV)²), −⅓tr₀((RV)³).

*d = 3.* The coefficient of ξ_1ξ_2ξ_3 in −⅓tr₀((RV)³) is −tr₀(RV_3RV_2RV_1) − tr₀(RV_2RV_3RV_1). In −log p_n it is −¼ (third order term −dp_n³/3, dp_n = ½Σξ_le^{2iφ_ln}). Put s = e^{iΣ} = ±1. By (4.4)

  −tr₀(RV_3RV_2RV_1) = (1/2π)∫ s (1+cos(ϑ+φ_1))(1+cos(ϑ+2φ_1+φ_2))(1+cos(ϑ+2φ_1+2φ_2+φ_3)) / [D(ϑ)D(ϑ+2φ_1)D(ϑ+2φ_1+2φ_2)] dϑ, D(ϑ) = 2cos ϑ − z,

(we used 2Σ ∈ 2πℤ). Compute it by residues in u = e^{iϑ}, |u| < 1. At u = 0 the quotient tends to s·(1/8)e^{−i[φ_1+(2φ_1+φ_2)+(2φ_1+2φ_2+φ_3)]}/e^{−i[2φ_1+(2φ_1+2φ_2)]} = s·(1/8)e^{−iΣ} = 1/8. The two terms together give 1/4, which cancels −¼. The other poles are the zeros of the three factors D
with |u| < 1. Let ζ = e^{iτ}. Since (2cos ϑ − z) = (u−ζ)(1 − 1/(uζ)), the pole u = ζ of 1/D(ϑ) contributes (ζ−ζ^{−1})^{−1} = (2i sin τ)^{−1} times s times the remaining quotient at ϑ = τ. For the pole of the factor D that stands between V_b (applied before) and V_a (applied after), and the
third index c, the shift of variables ϑ → state between V_b and V_a gives numerators 1+cos(τ+φ_a), 1+cos(τ−φ_b), 1+cos(τ+2φ_a+φ_c) = 1+s cos(τ+φ_a−φ_b) and denominators 2cos(τ+2φ_a)−2cos τ = −4sin(τ+φ_a)sin φ_a, 2cos(τ−2φ_b)−2cos τ = 4sin(τ−φ_b)sin φ_b. Over the two
cyclic orders (a,b) runs through all six ordered pairs a ≠ b. Hence

  2i sin τ · F_3(ζ) = −(s/16) B(τ),  B(τ) = Σ_{a≠b} cot((τ+φ_a)/2) cot((τ−φ_b)/2) (1 + s cos(τ+φ_a−φ_b)) / (sin φ_a sin φ_b).  (4.5)

This holds for Im τ large, and B is a 2π-periodic meromorphic function of τ. Assume first that φ_1, φ_2, φ_3, −φ_1, −φ_2, −φ_3 are distinct mod 2π. B is even (τ → −τ exchanges the terms (a,b) and (b,a)), has only simple poles at τ ≡ ±φ_i, and B = O(e^{|Im τ|}). Its residue at φ_b is
(2/sin φ_b)Σ_{a≠b}cot((φ_a+φ_b)/2)(1+s cos φ_a)/sin φ_a. If s = 1, then (φ_a+φ_b)/2 ≡ −φ_c/2 (mod π) and (1+cos φ_a)/sin φ_a = cot(φ_a/2), so the residue is −(4/sin φ_b)∏_{l≠b}cot(φ_l/2). If s = −1, then (φ_a+φ_b)/2 ≡ π/2 − φ_c/2 (mod π) and
(1−cos φ_a)/sin φ_a = tan(φ_a/2), so the residue is (4/sin φ_b)∏_{l≠b}tan(φ_l/2). In both cases −(s/16)B has at φ_b the residue (1/(4 sin φ_b))∏_{l≠b}κ_σ(φ_l) =: −4ρ_b sin φ_b, i.e.

  ρ_b = −(1/16) ∏_{l≠b}κ_σ(φ_l) / sin²φ_b.

The function P(τ) = Σ_i 8ρ_i sin²τ/(2cos τ − 2cos φ_i) is even, O(e^{|Im τ|}), and has the same residues at ±φ_i. So −(s/16)B − P is entire, even, 2π-periodic and O(e^{|Im τ|}), that is, equal to c_1 + c_2cos τ. Dividing by 2i sin τ and using
(1−ζ²)/(1−2ζcos φ+ζ²) = −2i sin τ/(2cos τ−2cos φ), i cot(τ/2) = (1+ζ)/(1−ζ), −i tan(τ/2) = (1−ζ)/(1+ζ), we get

  F_3(ζ) = Σ_i ρ_i · 2(1−ζ²)/(1−2ζcos φ_i+ζ²) + c_3(1+ζ)/(1−ζ) + c_4(1−ζ)/(1+ζ).

As 2(1−ζ²)/(1−2ζcos φ+ζ²) is the function in (4.2), (4.2)–(4.3) give 6ĉ_3 = ℓ_A(F_3) = Σ_i ρ_i·8sin²φ_i a(φ_i) = −½Σ_i a(φ_i)∏_{l≠i}κ_σ(φ_l). For other φ with φ_l ∉ πℤ the identity follows by continuity.

*d = 2.* The coefficient of ξ_1ξ_2 in −log p_n is +¼ and in −½tr₀((RV)²) it is −tr₀(RV_2RV_1) = −(1/2π)∫s(1+cos(ϑ+φ_1))(1+cos(ϑ+2φ_1+φ_2))/[D(ϑ)D(ϑ+2φ_1)]dϑ. The residue at u = 0 gives −¼. The two other poles give, with γ_l = cos(τ+φ_l),
2i sin τ F_2 = (s/4)Σ_{l=1,2}(1+γ_l)(1+sγ_l)/(sin(τ+φ_l)sin φ_l). If s = −1, φ_2 ≡ π − φ_1, this is −¼[sin(τ+φ_1) − sin(τ−φ_1)]/sin φ_1 = −½cos τ, so ℓ_A(F_2) = 0. If s = 1, φ_2 ≡ −φ_1 = −φ, it is (4 sin φ)^{−1}[(1+cos(τ+φ))cot((τ+φ)/2) − (1+cos(τ−φ))cot((τ−φ)/2)], an even function with
residue 1/sin φ at τ = −φ and growth O(e^{|Im τ|}); as above F_2 = ρ·2(1−ζ²)/(1−2ζcos φ+ζ²) + (terms (4.3)) with ρ = 1/(4sin²φ), and 2ĉ_2(φ,−φ) = ρ·8sin²φ a(φ) = 2a(φ).
Finally T_2(x,x) = (2π)^{−2}∬ĉ_2(φ_1,φ_2)x̂(φ_1)x̂(φ_2)Σ_ne^{2in(φ_1+φ_2)} = (1/4π)Σ_{σ∈{0,π}}∫ĉ_2(φ,σ−φ)x̂(φ)x̂(σ−φ)dφ = (1/4π)∫a|x̂|². ∎

*Remark.* `code_A/check_cubic.py` confirms Lemmas 4.1 and 4.2 to 12 digits for a random A of degree 4 and six triples.

---

## 5. Frequency decomposition

Let Θ = {ω ∈ 𝕋 : a(ω) = 0}; it is finite and Θ = −Θ. For ω ∈ Θ write a(ω+ξ) = ξ^{2m_ω}g_ω(ξ), g_ω analytic near 0, g_ω(0) > 0. If ω ∉ πℤ and 2cos ω is a zero of A of multiplicity μ (even, since A ≥ 0), then m_ω = μ/2 ≥ 1.
If ω ∈ πℤ and ±2 is a zero of multiplicity μ (again even), then m_ω = μ ≥ 2, because 2cos ω' ∓ 2 vanishes to second order. Clearly m_{−ω} = m_ω.

**Cut-offs.** Fix m ∈ C_c^∞(ℝ) even, 0 ≤ m ≤ 1, m = 1 on [−1/2,1/2], supp m ⊂ [−1,1]. For 0 < κ ≤ κ_0 ≤ 1 (κ_0 depends only on A and is chosen small below) and x ∈ 𝓕 put

  z^{(ω)}(t) = (1/2π)∫ m(ξ/κ) x̂(ω+ξ) e^{iξt} dξ (ω ∈ Θ, t ∈ ℝ),  X_j = Σ_{ω∈Θ} e^{iωj}z^{(ω)}(j),  v = x − X.  (5.1)

z^{(ω)} is a Schwartz function whose Fourier transform is supported in [−κ,κ] ("band-limited to [−κ,κ]"); z^{(−ω)} is the complex conjugate of z^{(ω)}, and X, v are real. Moreover v̂ = (1−M)x̂, X̂ = Mx̂ with M(φ) = Σ_ω m((φ−ω)/κ) ∈ [0,1].

**(5.2)** ‖z^{(ω)}‖_{L^p(ℝ)} + ‖X‖_p + ‖v‖_p ≤ C‖x‖_p, 1 ≤ p ≤ ∞, with C independent of κ. *Proof.* z^{(ω)}(t) = Σ_j x_je^{−iωj} κm^∨(κ(t−j)) with m^∨ Schwartz; since κ ≤ 1, Σ_jκ|m^∨(κ(t−j))| and ∫κ|m^∨(κ(t−j))|dt are bounded uniformly; use the Schur test.

**(5.3)** Let F be Schwartz and band-limited to [−λ,λ], λ < π. Then Σ_nF(2n) = ½∫F dt, Σ_jF(j) = ∫F dt; Σ_nF(2n)e^{2inω} = 0 if dist(ω,πℤ) > λ; Σ_jF(j)e^{ijω} = 0 if dist(ω,2πℤ) > λ (Poisson summation). Also Σ_j|F(j+s)|^p ≤ C∫|F|^p dt for 1 ≤ p < ∞, |s| ≤ s_0
(write F = F∗k with a fixed Schwartz function k whose Fourier transform is 1 on [−π,π], and use Hölder), and ‖F''‖_2 ≤ λ‖F'‖_2.

**(5.4)** Q(X) + Q(v) ≤ Q(x) ≤ 2Q(X) + 2Q(v); ‖v‖_2² ≤ C_κ Q(v); ‖∂^{m_ω}z^{(ω)}‖_{L²}² ≤ C Q(x). *Proof.* Q(x) = (1/4π)∫a|x̂|² and |x̂|² = (M² + (1−M)² + 2M(1−M))|x̂|² ≥ |X̂|² + |v̂|². On the support of 1−M the distance to Θ is ≥ κ/2, so a ≥ c_κ > 0 there.
Finally ‖∂^{m_ω}z^{(ω)}‖² = (1/2π)∫ξ^{2m_ω}m(ξ/κ)²|x̂(ω+ξ)|²dξ ≤ C∫a|x̂|².

**Lemma 5.1.** Let ω = (ω_1,ω_2,ω_3) ∈ Θ³, Σ_ω = ω_1+ω_2+ω_3 ∈ πℤ, and Π = {ξ ∈ ℝ³ : ξ_1+ξ_2+ξ_3 = 0}. In a neighbourhood of 0 in Π there are smooth functions g_l with

  ĉ_3(ω+ξ) = Σ_{l=1}^3 ξ_l^{m_{ω_l}} g_l(ξ).  (5.5)

If no ω_l is in πℤ, then even ĉ_3(ω+ξ) = Σ_lξ_l^{2m_{ω_l}}g_l(ξ).

*Proof.* We use Lemma 4.2 on Π (where Σ = Σ_ω is constant) and write E = −12ĉ_3(ω+ξ), a trigonometric polynomial, hence analytic.
*Case 1: none of the three factors κ_σ(ω_l+ξ_l) is singular at 0 (for example, if no ω_l is in πℤ).* Then they are analytic near 0, and a(ω_l+ξ_l) = ξ_l^{2m_{ω_l}}g_{ω_l}(ξ_l). So (5.5) holds even with the exponents 2m_{ω_l}.
*Case 2: one of the factors κ_σ(ω_l+ξ_l) is singular at 0 and the two others are not.* cot(φ/2) is singular only at φ ≡ 0 and tan(φ/2) only at φ ≡ π. Say l = 1; then ω_1 ≡ 0, Σ_ω ≡ 0 or ω_1 ≡ π, Σ_ω ≡ π, and in both cases ω_3 ≡ −ω_2; let m = m_{ω_2} = m_{ω_3}. Now
E = a(ω_1+ξ_1)κ_σ(ω_2+ξ_2)κ_σ(ω_3+ξ_3) + κ_σ(ω_1+ξ_1)g(ξ_2,ξ_3), g = a(ω_2+ξ_2)κ_σ(ω_3+ξ_3) + a(ω_3+ξ_3)κ_σ(ω_2+ξ_2). The first term is ξ_1^{2m_{ω_1}} times an analytic function. The function g is analytic, vanishes at 0 to order ≥ 2m, and vanishes for ξ_3 = −ξ_2, because a is even
and κ_σ is odd (as functions on 𝕋). So g = (ξ_2+ξ_3)g_1 = −ξ_1g_1 with g_1 analytic and vanishing to order ≥ 2m−1 at 0, while ξ_1κ_σ(ω_1+ξ_1) is analytic. Every monomial ξ_2^iξ_3^j with i+j ≥ 2m−1 has i ≥ m or j ≥ m. So the second term is of the form ξ_2^mp_2 + ξ_3^mp_3.
*Case 3: at least two singular factors.* If two of the ω_l are ≡ 0 and Σ_ω ≡ 0, so is the third; if two are ≡ π and Σ_ω ≡ π, so is the third. So ω = (0,0,0), Σ_ω ≡ 0, or ω = (π,π,π), Σ_ω ≡ π. Since tan((π+ξ)/2) = −cot(ξ/2), in both cases, with ã(ξ) = a(ω_1+ξ) and m = m_{ω_1} ≥ 2,
E·∏_l tan(ξ_l/2) = Σ_l ã(ξ_l)tan(ξ_l/2). The right side vanishes at 0 to order ≥ 2m+1 and the product of tangents exactly to order 3 (as functions on the plane Π; orders of analytic germs add), so E vanishes to order ≥ 2m−2. Among the monomials ξ_2^iξ_3^j with i+j ≥ 2m−2 only ξ_2^{m−1}ξ_3^{m−1}
has i, j ≤ m−1. It belongs to the ideal generated by ξ_1^m, ξ_2^m, ξ_3^m: in (ξ_2+ξ_3)^mξ_3^{m−2} = Σ_i binom(m,i)ξ_2^iξ_3^{2m−2−i} the term i = m−1 is mξ_2^{m−1}ξ_3^{m−1}, the term i = m contains ξ_2^m, and the terms i ≤ m−2 contain ξ_3^m; and (ξ_2+ξ_3)^m = (−1)^mξ_1^m.
If all ω_l ∈ πℤ but Case 3 does not occur, exactly one or no factor is singular: (0,π,π) and its permutations with Σ_ω ≡ 0, (π,0,0) and its permutations with Σ_ω ≡ π: one singular factor, Case 2. ∎

**Corollary 5.2.** Let z_l (l = 1,2,3) be band-limited to [−κ,κ], κ ≤ κ_0, and y^l_j = e^{iω_lj}z_l(j), ω ∈ Θ³. If Σ_ω ∉ πℤ, then T_3(y^1,y^2,y^3) = 0. If Σ_ω ∈ πℤ, then |T_3(y^1,y^2,y^3)| ≤ CΣ_l‖∂^{m_{ω_l}}z_l‖_2∏_{i≠l}‖z_i‖_4; if moreover no ω_l is in πℤ, m_{ω_l} may be replaced by 2m_{ω_l}. C does not depend on κ.

*Proof.* T_3(y^1,y^2,y^3) = Σ_ic_3(i)e^{iΣω_li_l}Σ_ne^{2inΣ_ω}∏_lz_l(2n+i_l). By (5.3) the inner sum is 0 if dist(Σ_ω,πℤ) > 3κ_0, and ½∫∏z_l(t+i_l)dt if Σ_ω ∈ πℤ. In the second case, by Parseval, T_3 = ½(2π)^{−2}∫_Πĉ_3(ω+ξ)∏ẑ_l(ξ_l)dξ. Insert (5.5), multiplied by a fixed cut-off function
χ_0 ∈ C_c^∞(Π) equal to 1 for |ξ_l| ≤ κ_0. The l-th term is, up to a constant, ∬K_l(s,s')∫(∂^{m_{ω_l}}z_l)(t)z_i(t−s)z_{i'}(t−s')dt ds ds' with K_l = (g_lχ_0)^∨ ∈ L¹(ℝ²). Use Hölder. ∎

(κ_0 is chosen so small that 8κ_0 is less than π, less than the distance from πℤ of every sum of ≤ 4 elements of Θ ∪ (Θ+Θ+{0,π}) that is not in πℤ, less than the distances between distinct points of Θ ∪ {0,π}, and that the functions g_l of Lemma 5.1 exist and are smooth for |ξ_l| ≤ 2κ_0.)

---

## 6. Proof of Theorem 1

**Proposition 6.1.** There is C = C(A) such that for all x ∈ 𝓕 with ‖x‖_∞ ≤ 1

  |H_A(x) − Q(x)| ≤ C( Q(x)^{1/2}‖x‖_4² + ‖x‖_4^4 ).  Hence H_A(x) ≤ 2Q(x) + C'‖x‖_4^4 and Q(x) ≤ 2H_A(x) + C'‖x‖_4^4.  (6.1)

*Proof.* In (4.1), |T_4(x,x,x,x)| + |R(x)| ≤ C‖x‖_4^4. Take κ = κ_0 in (5.1). T_3(x,x,x) − T_3(X,X,X) is a sum of terms with at least one argument v, so it is ≤ C‖v‖_2(‖X‖_4+‖v‖_4)² ≤ CQ(x)^{1/2}‖x‖_4² by (5.2), (5.4). T_3(X,X,X) is a sum over ω ∈ Θ³ of the
expressions in Corollary 5.2, and by (5.2), (5.4) it is also ≤ CQ(x)^{1/2}‖x‖_4². The two inequalities in the second line follow from CQ^{1/2}‖x‖_4² ≤ Q/2 + C²‖x‖_4^4/2. ∎

*Remark.* The bound for H_A from above has a one-line proof: H_A(x) ≤ H_A(x) + H_A(−x) = 2Q(x) + O(‖x‖_4^4), because H_A(−x) ≥ 0 (Lemma 3.1) and the cubic terms cancel. The use of J_0+Q and J_0−Q together was suggested by O. Safronov (2004, Remark 2). The lower bound needs the information on the cubic term.

**Lemma 6.2.** Let J be a half-line Jacobi matrix with p_n → 1, q_n → 0, and fix n_0 ≥ 1. For n > n_0 let x^{(n)} ∈ 𝓕 be given by x^{(n)}_j = x_j if 2n_0 ≤ j < 2n and x^{(n)}_j = 0 otherwise. Then Λ_A(J) < ∞ if and only if sup_n H_A(x^{(n)}) < ∞.

*Proof.* Let H_A^+(J(n)) = Σ_{k≥0}h_k(J(n)) as in (N2). First, |H_A^+(J(n)) − H_A(x^{(n)})| ≤ C with C independent of n: both are sums over k of −s_0log p_{k+1} + ⟨(Φ(·)−Φ(J_0))e_k,e_k⟩, and the k-th terms coincide if k ≥ n_0 + K, because a diagonal entry of Φ(·) at k depends only on the coefficients with
indices in [k−K,k+K], and these agree. The remaining terms (k < n_0+K for the half-line sum, n_0−K−1 ≤ k < n_0+K for the two-sided one; the other two-sided terms vanish) are finitely many, and each is bounded, since the coefficients are bounded and inf p_n > 0.
(⇒) By (N1) the partial sums Σ_{k<m}h_k(J) are bounded. h_k(J(n)) = h_k(J) for k < n−K−1, h_k(J(n)) = 0 for k > n+K, and the ≤ 2K+2 terms in between are bounded uniformly in n. So sup_nH_A^+(J(n)) < ∞. (⇐) sup_nΛ_A(J(n)) = sup_nH_A^+(J(n)) < ∞ by (N2), and (N3) gives Λ_A(J) < ∞. (J ∈ 𝒥 because J−J_0 is compact.) ∎

**Lemma 6.3.** Let x be a bounded sequence on ℤ, x_j = 0 for j ≤ 0. Then b(S)x ∈ ℓ² if and only if sup_nQ(x^{(n)}) < ∞.

*Proof.* Q(x^{(n)}) = ½‖b(S)x^{(n)}‖_2². (b(S)x^{(n)})_j = (b(S)x)_j if 2n_0 ≤ j < 2n − deg b, it vanishes if j ≥ 2n or j < 2n_0 − deg b, and at the remaining ≤ 2deg b indices it is ≤ C‖x‖_∞. ∎

**Proof of Theorem 1.** x = dj ∈ ℓ⁴, so p_n → 1, q_n → 0; choose n_0 with |x_j| ≤ 1 for j ≥ 2n_0. Then ‖x^{(n)}‖_4 ≤ ‖x‖_4, and by (6.1) sup_nH_A(x^{(n)}) < ∞ if and only if sup_nQ(x^{(n)}) < ∞. By Lemmas 6.2 and 6.3 this is the assertion. ∎

---

## 7. The resonant quartic form

Let θ_1,…,θ_N ∈ (0,π) be the angles of the zeros of A in (−2,2) (any multiplicities), Θ_i = {±θ_1,…,±θ_N} (2N distinct points of 𝕋∖{0,π}), and D_k = ½a''(θ_k) = 2sin²θ_k·A''(2cos θ_k) ≥ 0; D_k > 0 iff the zero is double. For ζ ∈ ℂ^N put ζ^{(θ_k)} = ζ_k, ζ^{(−θ_k)} = \bar ζ_k. Define

  L_4(ζ) = Σ ĉ_4(ω_1,…,ω_4) ζ^{(ω_1)}⋯ζ^{(ω_4)}, sum over (ω_1,…,ω_4) ∈ Θ_i⁴ with ω_1+…+ω_4 ∈ πℤ,

  b_ω(ζ) = −(1/8) Σ κ_σ(ω_1)κ_σ(ω_2) ζ^{(ω_1)}ζ^{(ω_2)}, sum over (ω_1,ω_2,σ) ∈ Θ_i²×{0,π} with ω_1+ω_2+σ ≡ ω,  Ω = {ω_1+ω_2+σ},

  F(ζ) = ½L_4(ζ) − ½Σ_{ω∈Ω} a(ω)|b_ω(ζ)|².  (7.1)

L_4 is real, b_{−ω} is the conjugate of b_ω. From Lemma 4.2, for ω_1, ω_2 ∈ Θ_i, σ ∈ {0,π}, ω ≡ ω_1+ω_2+σ,

  ĉ_3(ω_1,ω_2,−ω) = −(1/12) a(ω) κ_σ(ω_1)κ_σ(ω_2).  (7.2)

(If ω ∉ πℤ this is Lemma 4.2 with a(ω_1) = a(ω_2) = 0. If ω ∈ πℤ, let φ_1 = ω_1, φ_2 = ω_2+δ, φ_3 = −ω−δ, δ → 0: the two other terms contain a(ω_1) = 0 or a(ω_2+δ) = O(δ²), and the third factor κ_σ is O(1/δ).)

**Proposition 7.1.** F(ζ) ≥ Σ_{k=1}^N D_k|ζ_k|⁴/(4sin²θ_k) for all ζ ∈ ℂ^N. In particular F ≥ 0 for every A.

*Proof.* Let R ≥ 1 and let χ ∈ C_c^∞(ℝ) be supported in [−1,R+1], 0 ≤ χ ≤ 1, χ = 1 on [0,R], where χ on [−1,0] and χ(R+·) on [0,1] do not depend on R. For ε ∈ (0,1) let

  x^ε = X^ε + V^ε,  X^ε_j = εΣ_{ω∈Θ_i}ζ^{(ω)}χ(εj)e^{iωj},  V^ε_j = −ε²Σ_{ω∈Ω}b_ω(ζ)χ(εj)²e^{iωj}.

**Step 1: lim_{ε→0} ε^{−3}H_A(x^ε) = Σ_kD_k|ζ_k|²∫χ'² dt + F(ζ)∫χ⁴ dt.** We use: for G ∈ C_c^∞(ℝ), Σ_jG(εj)e^{ijω} = O(ε²) if ω ∉ 2πℤ, and = ε^{−1}∫G + O(ε²) if ω ∈ 2πℤ, and similarly Σ_nG(2εn)e^{2inω} = O(ε²) or (2ε)^{−1}∫G + O(ε²) if ω ∉ πℤ or ω ∈ πℤ (Poisson summation; ε → 0 with everything
else fixed). The support contains O(1/ε) integers.
- *Q(X^ε).* A(J_0) is a convolution, and A(J_0)(e^{iωj}G(εj)) = e^{iωj}[a(ω)G − iεa'(ω)G' − (ε²/2)a''(ω)G''](εj) + O(ε³). For ω ∈ Θ_i, a(ω) = a'(ω) = 0. So A(J_0)X^ε = −(ε³/2)Σ_ωa''(ω)ζ^{(ω)}χ''(εj)e^{iωj} + O(ε⁴), and Q(X^ε) = ½⟨A(J_0)X^ε,X^ε⟩ = −(ε⁴/4)·ε^{−1}Σ_{ω∈Θ_i}a''(ω)|ζ^{(ω)}|²∫χ''χ + O(ε⁴) = ε³Σ_kD_k|ζ_k|²∫χ'² + O(ε⁴).
- *Q(x^ε) − Q(X^ε).* ⟨A(J_0)X^ε,V^ε⟩ = O(ε³ε²ε^{−1}), and Q(V^ε) = ½ε³Σ_{ω∈Ω}a(ω)|b_ω(ζ)|²∫χ⁴ + O(ε⁴).
- *Cubic terms.* T_3(X^ε,X^ε,X^ε) = ε³Σ_{ω∈Θ_i³}∏ζ^{(ω_l)}Σ_ic_3(i)e^{iΣω_li_l}Σ_ne^{2inΣ_ω}∏_lχ(2εn+εi_l). If Σ_ω ∉ πℤ the inner sum is O(ε²). If Σ_ω ∈ πℤ it is (2ε)^{−1}∫∏_lχ(t+εi_l)dt + O(ε²) = (2ε)^{−1}[∫χ³ + ε(i_1+i_2+i_3)∫χ'χ² + O(ε²)], where ∫χ'χ² = 0 and the factor of ∫χ³ is ĉ_3(ω) = 0
 (Lemma 4.2). So T_3(X^ε,X^ε,X^ε) = O(ε⁴). Next, by (7.2) and the definition of b_ω, 3T_3(X^ε,X^ε,V^ε) = −3ε⁴Σ_{ω_1,ω_2,σ}ĉ_3(ω_1,ω_2,−ω)ζ^{(ω_1)}ζ^{(ω_2)}b_{−ω}(ζ)·(2ε)^{−1}∫χ⁴ + O(ε⁴) = (ε³/8)Σ_{ω}a(ω)b_{−ω}(ζ)·(−8b_ω(ζ))∫χ⁴ + O(ε⁴) = −ε³Σ_ωa(ω)|b_ω(ζ)|²∫χ⁴ + O(ε⁴). The terms with two or three arguments V^ε are O(ε⁵ε^{−1}).
- *Quartic terms.* T_4(x^ε,…) = T_4(X^ε,…) + O(ε⁵ε^{−1}) = ε⁴(2ε)^{−1}L_4(ζ)∫χ⁴ + O(ε⁴); R(x^ε) = O(ε⁵ε^{−1}).
Adding up, the coefficients of Σa|b_ω|²∫χ⁴ are ½ − 1 = −½, and Step 1 is proved.

**Step 2: transfer matrices near θ_k.** Fix k with D_k > 0 and λ ∈ ℝ, and let φ = θ_k + ελ. Let u be as in Lemma 3.1 for J_0 + x^ε and write (u_n, p_nu_{n−1}) = f_ne^{iφn}(1,e^{−iφ}) + g_ne^{−iφn}(1,e^{iφ}). Then (f,g) = (0,1) near −∞ and (f,g) = (β,α) near +∞, α = α^ε(e^{iφ}). The vector (u_n,p_nu_{n−1}) is multiplied at
each step by p_{n+1}^{−1}[[2cos φ−q_n, −1],[p_{n+1}²,0]], and for x = 0 the vectors (1,e^{∓iφ}) are eigenvectors with eigenvalues e^{±iφ}. A direct computation of the terms linear in x gives (f,g)^T_{n+1} = (1 + M_n + O(|x_{2n+1}|²+|x_{2n+2}|²))(f,g)^T_n with

  M_n = [[ m_n, m'_n ],[ \bar{m'_n}, \bar{m_n} ]],  m_n = (i/(2sin φ))(x_{2n+1} + cos φ·x_{2n+2}),  m'_n = (ie^{iφ}/(2sin φ))( x_{2n+1}e^{−iφ(2n+1)} + x_{2n+2}e^{−iφ(2n+2)} ).  (7.3)

[Check: the linear part of the step matrix is [[−q_n−2cos φ d, d],[d,0]], d = dp_{n+1} = x_{2n+2}/2. The first coordinate of (v_1,v_2) in the basis (1,e^{−iφ}), (1,e^{iφ}) is (v_1e^{iφ}−v_2)/(2i sin φ). Applied to (1,e^{iφ}): v = (−q_n−de^{−iφ}, d), first coordinate −(q_ne^{iφ}+2d)/(2i sin φ), to be multiplied by e^{−iφ(2n+1)}. Applied to
(1,e^{−iφ}): v = (−q_n−de^{iφ}, d), first coordinate −e^{iφ}(q_n+2d cos φ)/(2i sin φ), to be multiplied by e^{−iφ}. The second row is conjugate to the first because the step matrix is real.]

Insert x = x^ε. The remainders and V^ε contribute O(ε) to the sum over all n. Partial sums (over 2n ≤ s/ε, uniformly in s) of εζ^{(ω)}χ(εj)e^{iωj} times a fixed exponential e^{iνj} (or over j of fixed parity) are O(ε) if the total frequency is not in 2πℤ (respectively πℤ), by summation by parts. In m_n the frequencies are ω ∈ Θ_i, ω ∉ πℤ; in m'_n they are
ω − θ_k (all j occur, j = 2n+1, 2n+2) plus the slow factor e^{−iελj}, and ω − θ_k ∈ 2πℤ only for ω = θ_k. So, uniformly in s,

  Σ_{2n≤s/ε}M_n → ∫_{−∞}^s 𝒢(t)dt,  𝒢 = [[0, wχe^{−iλt}],[\bar wχe^{iλt}, 0]],  w = ie^{iθ_k}ζ_k/(2sin θ_k).  (7.4)

Since Σ_n|M_n| stays bounded, the discrete solutions converge to the solution of (f,g)' = 𝒢(f,g), (f,g)(−∞) = (0,1). [Let Y^ε be the discrete solution as a step function, S^ε(s) the partial sums including remainders, S = ∫𝒢, Y the limit solution. Y^ε is bounded by Gronwall's inequality, and Y^ε−Y = ∫dS^ε(Y^ε−Y)(t−) + ∫d(S^ε−S)Y, where the last term is
(S^ε−S)Y − ∫(S^ε−S)Y'dt → 0 uniformly; use Gronwall again.] Hence |α^ε(e^{i(θ_k+ελ)})| → |g_{k,R}(λ)|, g_{k,R}(λ) := g(+∞).

**Step 3: growth of the limit system.** |g|² − |f|² = 1 for all t. *Claim:* lim inf_{R→∞} R^{−1}log|g_{k,R}(λ)| ≥ (|w|² − λ²/4)^{1/2} for |λ| < 2|w|. Let w = |w|e^{iγ}, r = e^{−iγ}e^{iλt}f/g, |r| < 1. Then (log|g|)' = |w|χ Re r and r' = iλr + |w|χ(1−r²). On [0,R] (χ = 1) this Riccati equation has the fixed points
r_± = (iλ ± √(4|w|²−λ²))/(2|w|), |r_±| = 1, and (r−r_+)/(r−r_−) is multiplied by e^{−t√(4|w|²−λ²)}. Since |r(0)| < 1, r(0) ≠ r_−, and r(0) does not depend on R, r(t) → r_+ as t → ∞ at a rate independent of R, so R^{−1}∫_0^R|w|Re r dt → |w|Re r_+ = (|w|²−λ²/4)^{1/2}. Finally log|g(0)| ≥ 0 and log|g| decreases by at most |w| on [R,R+1].

**Step 4: conclusion.** By Lemma 3.1, all terms being nonnegative, H_A(x^ε) ≥ (1/π)Σ_{k:D_k>0}∫_{|φ−θ_k|<ρ}a(φ)4sin²φ log|α^ε(e^{iφ})|dφ for small ρ. Substitute φ = θ_k+ελ; ε^{−2}a(θ_k+ελ) → D_kλ². Fatou's lemma and Steps 1, 2 give

  Σ_kD_k|ζ_k|²∫χ'² + F(ζ)∫χ⁴ ≥ (1/π)Σ_kD_k4sin²θ_k∫_ℝλ²log|g_{k,R}(λ)|dλ.

Divide by R and let R → ∞; ∫χ'² is bounded and ∫χ⁴ = R + O(1). Fatou's lemma and Step 3 give F(ζ) ≥ (1/π)Σ_kD_k4sin²θ_k∫_{|λ|<2|w_k|}λ²(|w_k|²−λ²/4)^{1/2}dλ = Σ_kD_k4sin²θ_k|w_k|⁴ (put λ = 2|w_k|s; ∫_{−1}^1s²√(1−s²)ds = π/8), and |w_k| = |ζ_k|/(2sin θ_k). ∎

*Remark.* For one frequency there is equality, F(ζ) = D_k|ζ_k|⁴/(4sin²θ_k) = ½A''(x_k)|ζ_k|⁴ (Lemma 9.1). For Theorems 2, 3(a) and 5 only the inequality is used.

---

## 8. Proof of Theorem 2

Let A(±2) ≠ 0 and let all zeros of A in (−2,2) be double. If there are none, then A ≥ c > 0 near [−2,2], (r2) means dj ∈ ℓ², and the statement is the theorem of Killip and Simon (Λ_A and Λ_1 are finite together by the comparison
principle in Section 12); the two-sided inequality holds because then Q(x) ≍ ‖x‖_2² and, by (4.1), H_A(x) = Q(x) + O(‖x‖_∞‖x‖_2²). So let N ≥ 1. Now Θ = Θ_i, all m_ω = 1, all D_k > 0; put c_1 = min_k D_k min{1, 1/(4sin²θ_k)} > 0.

**Proposition 8.1.** There are δ, c > 0 such that H_A(x) ≥ c(Q(x) + ‖x‖_4^4) for all x ∈ 𝓕 with ‖x‖_∞ ≤ δ.

*Proof.* Let ‖x‖_∞ ≤ δ ≤ 1, 0 < κ ≤ κ_0, 0 < η ≤ 1/2, and use the decomposition (5.1). C denotes constants that depend only on A (not on κ, η, δ, x); C_κ may depend on κ. Write z_k = z^{(θ_k)}, z = (z_1,…,z_N), ‖z‖_4^4 = Σ_k∫|z_k|⁴, ‖z'‖_2² = Σ_k∫|z_k'|². Recall ‖z‖_∞, ‖X‖_∞, ‖v‖_∞ ≤ C‖x‖_∞.

(a) *Quadratic part.* Q(x) ≥ Q(X) + Q(v) by (5.4). The supports of ẑ^{(ω)}(·−ω), ω ∈ Θ, are disjoint, and a(ω+ξ) ≥ (1−Cκ)D_kξ² for |ξ| ≤ κ, ω = ±θ_k. So Q(X) = (1/4π)Σ_ω∫a(ω+ξ)|ẑ^{(ω)}(ξ)|²dξ ≥ (1−Cκ)Σ_kD_k∫|z_k'|²dt.

(b) *Cubic part in X.* By Corollary 5.2 (no element of Θ is in πℤ, 2m_ω = 2), |T_3(X,X,X)| ≤ C‖z''‖_2‖z‖_4² ≤ Cκ‖z'‖_2‖z‖_4².

(c) *Quartic part in X.* T_4(X,X,X,X) = Σ_{ω∈Θ⁴}Σ_ic_4(i)e^{iΣω_li_l}Σ_ne^{2inΣ_ω}∏_lz^{(ω_l)}(2n+i_l). By (5.3) the terms with Σ_ω ∉ πℤ vanish, and for Σ_ω ∈ πℤ the inner sum is ½∫∏_lz^{(ω_l)}(t+i_l)dt. Since ‖z(·+i)−z‖_2 ≤ |i|‖z'‖_2 and ‖ |z|³ ‖_2 ≤ ‖z‖_∞‖z‖_4²,
  T_4(X,X,X,X) = ½∫L_4(z(t))dt + O(‖x‖_∞‖z'‖_2‖z‖_4²).

(d) *Small terms.* 3T_3(X,v,v) + T_3(v,v,v) = O(‖x‖_∞‖v‖_2²). The part of T_4(x,x,x,x) with at least one argument v is O(‖v‖_2(‖X‖_6+‖v‖_6)³) = O(‖x‖_∞‖v‖_2(‖z‖_4²+‖v‖_2)), because ‖·‖_6³ ≤ ‖·‖_∞‖·‖_4², ‖v‖_4² ≤ ‖v‖_∞‖v‖_2 and ‖X‖_4 ≤ C‖z‖_4 by (5.3). R(x) = O(‖x‖_∞‖x‖_4^4) = O(‖x‖_∞(‖z‖_4^4+‖v‖_2²)).

(e) *The term linear in v.* 3T_3(X,X,v) = Σ_jW_jv_j + O(‖x‖_∞‖z'‖_2‖v‖_2), W_j = Σ_{ω∈Ω}a(ω)b_ω(z(j))e^{iωj}. Indeed 3T_3(X,X,v) = 3Σ_jv_jΣ_{i: i_3≡j mod 2}c_3(i)X_{j+i_1−i_3}X_{j+i_2−i_3}. Insert X_{j+r} = Σ_ωe^{iω(j+r)}z^{(ω)}(j+r) and replace z^{(ω)}(j+r) by z^{(ω)}(j); by (5.3), applied to the
band-limited function z^{(ω)}(·+r)−z^{(ω)}, the ℓ²-norm of the error is O(‖z‖_∞‖z'‖_2). Since 1_{i_3≡j} = ½Σ_{σ∈{0,π}}e^{iσ(j−i_3)}, the main term is Σ_jv_jΣ_{ω_1,ω_2,σ}(3/2)ĉ_3(ω_1,ω_2,−(ω_1+ω_2+σ))e^{i(ω_1+ω_2+σ)j}z^{(ω_1)}(j)z^{(ω_2)}(j), and by (7.2) this is Σ_jW_jv_j.

(f) *Completing the square.* Let y_j = −(1−η)^{−1}Σ_{ω∈Ω}b_ω(z(j))e^{iωj}, a real sequence, ‖y‖_2 ≤ C‖z‖_4². Since A(J_0) is a convolution with finitely supported kernel and symbol a, (1−η)A(J_0)y = −W + ρ with ‖ρ‖_2 ≤ C‖x‖_∞‖z'‖_2 (again by (5.3)). From 0 ≤ (1−η)Q(v−y) = (1−η)[Q(v) − ⟨A(J_0)y,v⟩ + ½⟨A(J_0)y,y⟩],

  (1−η)Q(v) + ⟨W,v⟩ ≥ ⟨ρ,v⟩ + ½⟨W,y⟩ − ½⟨ρ,y⟩.

By (5.3) (band limit 4κ_0) only ω' ≡ −ω survives in ½⟨W,y⟩ = −½(1−η)^{−1}Σ_jΣ_{ω,ω'}a(ω)b_ω(z(j))b_{ω'}(z(j))e^{i(ω+ω')j}, so it is equal to −½(1−η)^{−1}∫Σ_ωa(ω)|b_ω(z(t))|²dt ≥ −½∫Σ_ωa(ω)|b_ω(z(t))|²dt − Cη‖z‖_4^4.

(g) *Sum.* H_A(x) = Q(x) + T_3(x,x,x) + T_4(x,x,x,x) + R(x) and (a)–(f) give, with the definition (7.1) of F,

  H_A(x) ≥ Σ_kD_k∫|z_k'|²dt + ∫F(z(t))dt + ηQ(v) − C(κ+η+‖x‖_∞)(‖z'‖_2²+‖z‖_4^4) − C‖x‖_∞‖v‖_2².

By Proposition 7.1, ∫F(z(t))dt ≥ Σ_k D_k(4sin²θ_k)^{−1}∫|z_k|⁴dt. Hence H_A(x) ≥ (c_1 − C(κ+η+δ))(‖z'‖_2²+‖z‖_4^4) + ηQ(v) − CδC_κQ(v). Choose first κ = η so small that 2Cκ ≤ c_1/4, then δ so small that Cδ ≤ c_1/4 and CδC_κ ≤ η/2. Then
H_A(x) ≥ (c_1/2)(‖z'‖_2²+‖z‖_4^4) + (η/2)Q(v). Finally Q(x) ≤ 2Q(X)+2Q(v) ≤ C‖z'‖_2²+2Q(v) and ‖x‖_4^4 ≤ C(‖z‖_4^4+‖v‖_∞²‖v‖_2²) ≤ C‖z‖_4^4 + C_κQ(v). ∎

**Proof of Theorem 2.** The two-sided inequality is Proposition 8.1 together with (6.1). (⇐) is contained in Theorem 1. (⇒) Let J ∈ 𝒥 and Λ_A(J) < ∞. By (N4), x_j → 0. Choose n_0 with |x_j| ≤ δ for j ≥ 2n_0. By Lemma 6.2, sup_nH_A(x^{(n)}) < ∞, so sup_n(Q(x^{(n)})+‖x^{(n)}‖_4^4) < ∞ by Proposition 8.1.
Hence x ∈ ℓ⁴, and (r2) holds by Lemma 6.3. ∎

**The case A = U_l², l ≥ 2.** It is covered: the zeros 2cos(πk/l), 1 ≤ k ≤ l−1, are interior and double. The points on which the brief asks for care are handled as follows. J is bounded by assumption (its spectrum is in a compact set). A lower bound for p_n is not assumed; p_n → 1 comes from (N4) in the implication "⇒" and from dj ∈ ℓ⁴ in "⇐".
The boundary of the half-line enters only through Lemma 6.2. The case l = 2 plays no special role. As an independent check, here is the direct argument (that of [NPVY]). From 4sin²φ·a = 4sin²lφ = 2−2cos 2lφ we get s_0 = 2, s_{2l} = −2 and, since T_{2l} = T_l²−2,

  H_A(x) = (1/2l)tr(T_l(J)²−T_l(J_0)²) − 2Σlog p_n = (1/l)[ ½Σ_n‖(entries of row n of T_l(J) on the diagonals |d| ≤ l−1)‖² + Σ_n(t_n²−1−log t_n²) ],  t_n = p_{n+1}⋯p_{n+l}.

Let Λ_d(n) = (T_l(J))_{n,n+d}. By induction on l (T_l = JT_{l−1}−T_{l−2}), Λ_l(n) = p_{n+1}⋯p_{n+l}, Λ_{l−1}(n) = p_{n+1}⋯p_{n+l−1}(q_n+…+q_{n+l−1}), Λ_{l−2}(n) = p_{n+1}⋯p_{n+l−2}[Σ_{i=n}^{n+l−1}(p_i²−1) + h_2(q_n,…,q_{n+l−2})], h_2(q) = ½Σq_i²+½(Σq_i)² (for l = 2 this is the main diagonal p_n²+p_{n+1}²+q_n²−2, and it
gets contributions from both neighbours, i.e. from p_n and p_{n+1}). `code_A/lns_symbolic.py` verifies the three formulas symbolically for l = 2, 3, 4, 5. If H_A(x^{(n)}) is bounded and p_n → 1, then t_n−1, Σ_lq ∈ ℓ² and Σ(p_i²−1)+h_2(q) ∈ ℓ²; subtracting 2log t_n ∈ ℓ² leaves a sum of the nonnegative terms p_i²−1−2log p_i and h_2(q), so
q², (p−1)² ∈ ℓ², and then (r2). Conversely, if (r2) and dj ∈ ℓ⁴ hold, every entry of T_l(J)−T_l(J_0) is an ℓ² sequence along diagonals: the linear part of the entry on the diagonal d is 1 or 2 times a sum of l consecutive dp's, or a sum of l consecutive dq's (also checked in the script), the rest is at least quadratic.

---

## 9. Proof of Theorem 3

**Proof of (a).**
Let ζ_0 = ½e^{iτ_0}, ρ(j) = (j+1)^{−1/4}, so x_j = dj_j = ρ(j)(ζ_0e^{iθj}+\bar ζ_0e^{−iθj}) for j ≥ 1. Then |x_j| ≤ 1, p_n ≥ 1/2, x ∈ ℓ^r for r > 4. As e^{2iω}−2cos θ·e^{iω}+1 = 0 for ω = ±θ, (S²−x_0S+1)(e^{iωj}ρ(j)) = O(|ρ(j+1)−ρ(j)|+|ρ(j+2)−ρ(j)|) = O(j^{−5/4}), so (S²−x_0S+1)x ∈ ℓ².
The polynomial b of (r2) is divisible by s²−x_0s+1, so (r2) holds (and also (S²−x_0S+1)^{μ/2}x ∈ ℓ², μ the multiplicity of x_0).

Suppose Λ_A(J) < ∞. Since x_j → 0, Lemma 6.2 (with n_0 = 1) gives sup_nH_A(x^{(n)}) < ∞. We compute H_A(x^{(n)}) by (4.1), with O(1) uniform in n.
- R(x^{(n)}) = O(Σj^{−5/4}) = O(1), and Q(x^{(n)}) = O(1) by Lemma 6.3.
- T_3(x^{(n)},x^{(n)},x^{(n)}) = O(1): up to O(1) boundary terms it is Σ_{ω∈{±θ}³}∏ζ_0^{(ω_l)}Σ_ic_3(i)e^{iΣω_li_l}Σ_{1≤k<n}e^{2ikΣ_ω}∏_lρ(2k+i_l), and ∏_lρ(2k+i_l) = ρ(2k)³+O(k^{−7/4}). If Σ_ω ∉ πℤ, Σ_ke^{2ikΣ_ω}ρ(2k)³ is bounded (Abel summation, ρ is monotone). If Σ_ω ∈ πℤ, the coefficient of Σ_kρ(2k)³ is ĉ_3(ω) = 0 by
 Lemma 4.2, because a(±θ) = 0. (Here ζ_0^{(θ)} = ζ_0, ζ_0^{(−θ)} = \bar ζ_0.)
- T_4(x^{(n)},…) = L_4(ζ)Σ_{1≤k<n}ρ(2k)⁴ + O(1) = L_4(ζ)Σ_{1≤k<n}(2k+1)^{−1} + O(1) in the same way, where ζ ∈ ℂ^N has the component ζ_0 at the angle θ and zeros elsewhere (if N > 1).

By Proposition 7.1, F(ζ) ≥ 0, so (7.1) gives L_4(ζ) ≥ Σ_{ω∈Ω}a(ω)|b_ω(ζ)|². For our ζ only the pairs (±θ,±θ) contribute to b_ω.
*x_0 ≠ 0.* Then ζ_0 = ½, θ ≠ π/2 and 2θ ∉ πℤ, so the frequencies ±2θ, ±2θ+π are different from 0 and π. Hence b_0(ζ) = −⅛·2cot(θ/2)cot(−θ/2)·¼ = (1/16)cot²(θ/2) > 0, b_π(ζ) = (1/16)tan²(θ/2) > 0, and for ω ∈ {±2θ,±2θ+π} the number b_ω(ζ) is −1/32 times a nonempty sum of terms cot²(θ/2) or tan²(θ/2), so b_ω(ζ) < 0.
Since a(0) = A(2), a(π) = A(−2), a(±2θ) = A(2cos 2θ) = A(x_0²−2) and a(±2θ+π) = A(2−x_0²), the assumption of the theorem gives L_4(ζ) > 0.
*x_0 = 0.* Then θ = π/2, ζ_0 = ½e^{iπ/4}, ζ_0² + \bar ζ_0² = 0, cot(π/4) = tan(π/4) = 1. For ω = π: the triples (θ,θ,0), (−θ,−θ,0) contribute ζ_0²+\bar ζ_0² = 0, and (θ,−θ,π), (−θ,θ,π) contribute −2|ζ_0|² = −½, so b_π(ζ) = 1/16. For ω = 0: (θ,θ,π), (−θ,−θ,π) contribute 0, (θ,−θ,0), (−θ,θ,0) contribute −½, so b_0(ζ) = 1/16.
The four points of the assumption are now 2 and −2, so a(0)+a(π) > 0 and L_4(ζ) > 0.

In both cases H_A(x^{(n)}) = L_4(ζ)·½log n + O(1) → ∞, a contradiction. So Λ_A(J) = ∞. If x_0 is the only zero of A in [−2,2], then A(2) ≠ 0. ∎

For (b) we need the exact value of F for a single frequency.

**Lemma 9.1.** Let A ≥ 0 be a polynomial with a zero of multiplicity ≥ 2 at x_0 = 2cos θ ∈ (−2,2), and let ζ ∈ ℂ^N have only one non-zero component ζ_0, at the angle θ. Then F(ζ) = ½A''(x_0)|ζ_0|⁴. In particular F(ζ) = 0 if the multiplicity is ≥ 4.

*Proof.* Let 𝒜 be the vector space of all real polynomials A with A(x_0) = A'(x_0) = 0. For A ∈ 𝒜 define H_A by (3.2). All coefficients c_d, ĉ_d are linear in A, Lemmas 4.1 and 4.2 hold for all real polynomials A, T_1 = 0 (every real polynomial is a difference of two non-negative ones), and for frequencies in {±θ} the numbers b_ω(ζ) do not
depend on A. So F_A(ζ_0) := ½L_4(ζ)−½Σ_{ω∈Ω}a(ω)|b_ω(ζ)|², where Ω and all sums are formed with {±θ} only, is a linear functional of A ∈ 𝒜. If A ∈ 𝒜 is ≥ 0 on [−2−ε_0,2+ε_0] for some ε_0 > 0, then F_A(ζ_0) ≥ ½A''(x_0)|ζ_0|⁴: this is the proof of Proposition 7.1 with ζ supported at θ (for small ε the spectrum of J_0+x^ε lies in [−2−ε_0,2+ε_0], so G_A(ζ_j) ≥ 0; and
D_k/(4sin²θ) = ½A''(x_0)). Hence 𝓕(A) := F_A(ζ_0)−½A''(x_0)|ζ_0|⁴ is linear on 𝒜 and ≥ 0 for A ≥ 0 near [−2,2].
*Claim:* 𝓕(A_1) = 0 for A_1 = (x−x_0)². By homogeneity let ζ_0 = e^{iτ}. Average F_{A_1}(e^{iτ}) over τ. In L_4 only the terms with two factors ζ_0 and two factors \bar ζ_0 survive. In b_ω the terms with ζ_0², \bar ζ_0², |ζ_0|² have different phases, and the two terms with ζ_0² (σ = 0, π) belong to different ω; so the average of Σ_ωa(ω)|b_ω|² is
S(θ) = 2a(2θ)(cot²(θ/2)/8)²+2a(2θ+π)(tan²(θ/2)/8)²+a(0)(cot²(θ/2)/4)²+a(π)(tan²(θ/2)/4)², a(φ) = (2cos φ−2cos θ)². The average of ½L_4 is ½L_4^0(θ), where L_4^0 is the coefficient of e^{0·in} in the quartic part of the density of
H_{A_1} = −(2+2x_0²)Σlog p_n+2x_0τ_1+(x_0²/2)τ_2−(2x_0/3)τ_3+¼τ_4 at x_j = e^{iθj}+e^{−iθj}. This is a finite computation with Laurent polynomials in E = e^{iθ}; the script `code_A/quartic_symbolic.py` (exact arithmetic) gives ½L_4^0 = (2cos 2θ+6)(2cos 2θ+13)/32 and proves the identity ½L_4^0(θ) = 1+½S(θ) as an identity of rational functions of E. So the
average of F_{A_1}(e^{iτ}) over τ is 1 = ½A_1''(x_0). Since F_{A_1}(e^{iτ}) ≥ 1 for all τ and F_{A_1} is continuous, F_{A_1}(e^{iτ}) = 1 for all τ. This proves the claim.
Now let A be as in the lemma. A/(x−x_0)² is a polynomial, so CA_1−A ≥ 0 on [−3,3] for some C, and 0 ≤ 𝓕(A) ≤ C𝓕(A_1) = 0. (F_A(ζ_0) is the number F(ζ) of (7.1), because the other components of ζ vanish.) ∎

**Proof of (b).** Let ζ, ζ_0, ρ be as in the proof of (a) and put, for j ≥ j_0,

  x'_j = ρ(j)(ζ_0e^{iθj}+\bar ζ_0e^{−iθj}) − ρ(j)²Σ_{ω∈Ω}b_ω(ζ)e^{iωj},

and x'_j = 0 for j < j_0, where j_0 is so large that |x'_j| ≤ 1. Let J' be the matrix with dj' = x'. We compute H_A(x'^{(n)}) by (4.1), with 2n_0 ≥ j_0 and s_n = Σ_{2n_0≤j<2n}ρ(j)⁴ = log n+O(1); O(1) is uniform in n. Write X, V for the two parts of x'^{(n)}. As in (a), sums over j of e^{iνj} times a monotone function of size O(j^{−1/2}) or smaller are bounded if ν ∉ 2πℤ.
- b(S)x' : since b(e^{±iθ}) = 0, b(S)(ρe^{±iθj}) = O(j^{−5/4}), and b(S)(ρ²e^{iωj}) = b(e^{iω})ρ²e^{iωj}+O(j^{−3/2}). So Q(x'^{(n)}) = ½Σ_ωa(ω)|b_ω(ζ)|²s_n+O(1).
- T_3(X,X,X) = O(1), as in (a). 3T_3(X,X,V) = −Σ_ωa(ω)|b_ω(ζ)|²s_n+O(1): this is the computation of Step 1 in Section 7, with (7.2), where ε^{−1}∫χ⁴ is replaced by s_n (= 2Σ_kρ(2k)⁴+O(1)). The terms with two or three V's are O(Σρ⁵) = O(1).
- T_4(x'^{(n)},…) = ½L_4(ζ)s_n+O(1), R(x'^{(n)}) = O(Σρ⁵) = O(1).
Hence H_A(x'^{(n)}) = F(ζ)s_n+O(1) = O(1) by Lemma 9.1, because A''(x_0) = 0. By Lemma 6.2, Λ_A(J') < ∞. On the other hand Σ_j|x'_j|⁴ = ∞, and (b(S)x')_j = −ρ(j)²Σ_ωb(e^{iω})b_ω(ζ)e^{iωj}+O(j^{−5/4}), so Σ_{j<2n}|(b(S)x')_j|² = Σ_ωa(ω)|b_ω(ζ)|²log n+O(1) → ∞, since Σ_ωa(ω)|b_ω(ζ)|² > 0 was shown in the proof of (a). So (r2) fails. ∎

*Where the multiplicity enters.* The computation is valid for multiplicity 2 as well (and consistent with Theorem 2). For multiplicity ≥ 4 it is the ℓ⁴ condition that is no longer natural: Simon's exponent would be 2m+2 = μ+2 ≥ 6. The mechanism is quadratic resonance: the products x_jx_{j'} contain the frequencies ±2θ, 0 (mod π), at which A does not vanish,
with amplitude ρ² ∉ ℓ². On the circle the functional is invariant under α → e^{iγ}α, there are no quadratic terms, and one critical point produces no new frequency at all.

---

## 10. The circle: proof of Theorem 4

**Setting.** Let P(z) = ∏_{k=1}^N(z−e^{iθ_k}), |P(e^{iθ})|² = 2^N∏(1−cos(θ−θ_k)) = Σ_{|j|≤N}c_je^{ijθ}, c_{−j} = \bar c_j, c_0 > 0, and D_k = ∏_{l≠k}|e^{iθ_k}−e^{iθ_l}|² > 0, so |P(e^{i(θ_k+ξ)})|² = D_kξ²+O(|ξ|³). dm = dθ/2π. The condition on the right side of Theorem 4 is P̄(S)α ∈ ℓ², P̄(s) = ∏(s−e^{−iθ_k}).
Let f_n be the Schur function with Schur parameters α_n, α_{n+1}, …; by Geronimus' theorem f_0 is the Schur function of the measure, i.e. w = (1−|f_0|²)/|1−zf_0|² a.e. on |z| = 1, and

  f_n = (α_n+zf_{n+1})/(1+\bar α_nzf_{n+1}).  (10.1)

Since 1−zf_0 is an outer function with log|1−zf_0| ∈ L¹(dm), the left side of Theorem 4 is finite iff Z(f_0) := −∫|P|²log(1−|f_0|²)dm < ∞.

**Step-by-step sum rule.** On |z| = 1, (10.1) gives 1−|f_n|² = (1−|α_n|²)(1−|f_{n+1}|²)/|1+\bar α_nzf_{n+1}|². The function E_n(z) = log(1+\bar α_nzf_{n+1}(z)) = Σ_{j≥1}E_{n,j}z^j is analytic and bounded in the disc, so ∫|P|²·2Re E_n dm = 2ReΣ_{j=1}^Nc_{−j}E_{n,j}. E_{n,j} is a polynomial in α_n,…,α_{n+j} and their conjugates. Hence, with

  h(α_n,…,α_{n+N}) := −c_0log(1−|α_n|²) + 2ReΣ_{j=1}^Nc_{−j}E_{n,j},

we have for every n, both sides being in [0,∞],

  Z(f_0) = Σ_{k=0}^{n−1}h(α_k,…,α_{k+N}) + Z(f_n),  Z(f_n) ≥ 0.  (10.2)

h is real-analytic, h(0) = 0, and h(e^{iγ}α) = h(α) (replace f_n by e^{iγ}f_n in (10.1)).

**Finite sequences.** For α : ℤ → 𝔻 with finite support let H(α) = Σ_{n∈ℤ}h(α_n,…,α_{n+N}). By (10.2) (started far to the left; f_n = 0 far to the right) H(α) = −∫|P|²log(1−|f|²)dm ≥ 0, f = f_{−M}, M large. Write f_n = F_n/G_n with (F_n,G_n)^T = (1−|α_n|²)^{−1/2}[[z,α_n],[\bar α_nz,1]](F_{n+1},G_{n+1})^T, (F,G) = (0,1) far to the
right. On |z| = 1, |G_n|²−|F_n|² = 1, so with F_n = z^{−n}φ_n and g_n = G_n:

  H(α) = ∫|P|²·2log|g_{−∞}|dm,  φ_n = (1−|α_n|²)^{−1/2}(φ_{n+1}+α_nz^ng_{n+1}),  g_n = (1−|α_n|²)^{−1/2}(g_{n+1}+\bar α_nz^{−n}φ_{n+1}),  |g|²−|φ|² = 1.  (10.3)

**Expansion.** By the invariance only monomials with as many α's as \bar α's occur. For ‖α‖_∞ ≤ 1/2,

  H(α) = Q(α) + T_4(α) + O(Σ|α_n|⁶),  Q(α) = ∫|P(e^{iθ})|²|Σ_nα_ne^{inθ}|²dm = Σ_n|(P̄(S)α)_n|²,

  T_4(α) = Σ_nΣ_ic(i)α_{n+i_1}\bar α_{n+i_2}α_{n+i_3}\bar α_{n+i_4} (finite sum over i).

(Q: replace α by εα in (10.3), g = 1+O(ε²), φ_{−∞} = εΣα_nz^n+O(ε³), 2log|g| = log(1+|φ|²); divide by ε² and let ε → 0. The second formula for Q: Σ_n(Sα)_nz^n = z^{−1}Σα_nz^n and |P̄(\bar z)| = |P(z)| for |z| = 1.)

**The quartic form.** Let ω_k = −θ_k, ζ ∈ ℂ^N, and L(ζ) = ΣC(ω_a,ω_b,ω_c,ω_d)ζ_a\bar ζ_bζ_c\bar ζ_d over the quadruples of indices with ω_a−ω_b+ω_c−ω_d ∈ 2πℤ, C(ω_a,…,ω_d) = Σ_ic(i)e^{i(ω_ai_1−ω_bi_2+ω_ci_3−ω_di_4)}. *Claim:* L(ζ) ≥ Σ_kD_k|ζ_k|⁴.
*Proof.* Take χ = χ_R as in Section 7 and α^ε_n = εΣ_kζ_kχ(εn)e^{iω_kn}. By Poisson summation, as in Step 1 of Section 7 but without cubic terms, ε^{−3}H(α^ε) → Σ_kD_k|ζ_k|²∫χ'²+L(ζ)∫χ⁴ (Q(α^ε) = ε³ΣD_k|ζ_k|²∫χ'²+O(ε⁴) since |P|² has the double zero D_kξ² at θ_k). For z = e^{i(θ_k+ελ)} the partial sums of α^ε_nz^n over n ≥ s/ε converge to
ζ_k∫_s^∞χ(t)e^{iλt}dt, uniformly in s: the other terms have frequencies ω_l+θ_k = θ_k−θ_l ∉ 2πℤ. The factors (1−|α_n|²)^{−1/2} contribute O(ε) in total. So (φ,g) converges to the solution of −φ' = ζ_kχe^{iλt}g, −g' = \bar ζ_kχe^{−iλt}φ, (φ,g)(+∞) = (0,1), and |g_{−∞}| converges to its value at −∞. After t → −t this is the
system of Step 2, Section 7, with w = ζ_k (and χ reflected). By Step 3 there, R^{−1}log|g| is asymptotically at least (|ζ_k|²−λ²/4)_+^{1/2}. By (10.3) and Fatou's lemma, as in Step 4,

  L(ζ) ≥ Σ_kD_k(1/2π)∫λ²·2(|ζ_k|²−λ²/4)_+^{1/2}dλ = Σ_kD_k|ζ_k|⁴. ∎

**Coercivity.** *There are δ, c > 0 with H(α) ≥ c(Q(α)+‖α‖_4^4) for all finitely supported α : ℤ → ℂ with ‖α‖_∞ ≤ δ.* Decompose as in Section 5: z_k(t) = (1/2π)∫m(ξ/κ)α̂(ω_k+ξ)e^{iξt}dξ, α̂(φ) = Σα_ne^{−iφn}, X_n = Σ_kz_k(n)e^{iω_kn}, v = α−X. As there, Q(α) ≥ Q(X)+Q(v), Q(X) ≥ (1−Cκ)Σ_kD_k∫|z_k'|²dt, ‖v‖_2² ≤ C_κQ(v). For small κ_0 the sums over
the nonresonant quadruples vanish, and T_4(X) = ∫L(z(t))dt+O(‖z'‖_2‖α‖_∞‖z‖_4²) (sums Σ_n over all integers, so the factor is 1). The part of T_4 with at least one v is O(‖α‖_∞‖v‖_2(‖z‖_4²+‖v‖_2)), and ‖α‖_6^6 ≤ ‖α‖_∞²‖α‖_4^4. With the claim,

  H(α) ≥ (1−Cκ)Σ_kD_k∫|z_k'|²+Q(v)+Σ_kD_k∫|z_k|⁴−C‖α‖_∞(‖z'‖_2²+‖z‖_4^4+‖v‖_2²),

and for κ small and then δ small the assertion follows as at the end of Section 8. (There is no analogue of W here, because there are no cubic terms.) The opposite inequality H(α) ≤ C(Q(α)+‖α‖_4^4) for ‖α‖_∞ ≤ 1/2 is clear from the expansion.

**Proof of Theorem 4.** (⇒) Let Z(f_0) < ∞. Then w > 0 a.e., so α_n → 0 by Rakhmanov's theorem. By (10.2), Σ_{k<n}h(α_k,…,α_{k+N}) ≤ Z(f_0) for all n. Choose n_0 with |α_n| ≤ δ for n ≥ n_0 and let α^{(n)} = α on [n_0,n), 0 elsewhere. H(α^{(n)}) differs from Σ_{n_0≤k<n−N}h(α_k,…,α_{k+N}) by at most 2N+1 bounded terms, so H(α^{(n)}) is bounded in n. By coercivity
‖α^{(n)}‖_4 and Q(α^{(n)}) are bounded, so α ∈ ℓ⁴, P̄(S)α ∈ ℓ².
(⇐) (Known: Golinskii–Zlatoš, Theorem 1.4.) α_n → 0. Q(α^{(n)}) and ‖α^{(n)}‖_4 are bounded, hence so is H(α^{(n)}), and so is Σ_{k<n}h(β^{(n)}_k,…) for β^{(n)} = α1_{[0,n)}, that is Z(f_0^{(n)}), where f_0^{(n)} is the Schur function with parameters β^{(n)} (use (10.2) with f_n^{(n)} = 0). f_0^{(n)} → f_0 locally uniformly in the disc and |f_0^{(n)}| ≤ 1, so
(f_0^{(n)})^k → f_0^k weakly in L²(|P|²dm) for each k, and Z(f) = Σ_k(1/k)∫|P|²|f|^{2k}dm is lower semicontinuous. So Z(f_0) ≤ lim inf Z(f_0^{(n)}) < ∞. ∎

---

## 11. Double zeros at ±2 allowed: proof of Theorem 5

Theorem 5 contains Theorem 2; it is proved separately, so that Theorems 1–4 do not depend on this section. Let A ≥ 0 be a polynomial all of whose zeros in [−2,2] have multiplicity 2, with at least one zero at 2 or −2. Notation: Θ_i, θ_k, D_k, κ_σ, Ω, b_ω as in Section 7 (Θ_i may be empty), Θ_e = Θ∩{0,π}, Θ = Θ_i∪Θ_e.
Near the points of Θ_e

  a(ξ) = B_0ξ⁴ + O(ξ⁶), B_0 = ½A''(2) > 0 (if 0 ∈ Θ);  a(π+ξ) = B_πξ⁴ + O(ξ⁶), B_π = ½A''(−2) > 0 (if π ∈ Θ),

so m_ω = 2 for ω ∈ Θ_e. We write the proof for Θ_e = {0,π}; if one of the two points is missing, omit the corresponding variable (U, u or W, w below) everywhere. For ζ ∈ ℂ^N, U, W ∈ ℝ put ζ^{(0)} = U, ζ^{(π)} = W and

  L_4(ζ,U,W) = Σĉ_4(ω_1,…,ω_4)ζ^{(ω_1)}⋯ζ^{(ω_4)} over (ω_l) ∈ Θ⁴ with Σω_l ∈ πℤ,  F(ζ,U,W) = ½L_4(ζ,U,W) − ½Σ_{ω∈Ω}a(ω)|b_ω(ζ)|²,

with b_ω(ζ) and Ω formed, as before, only with Θ_i. Let ν_k = ν_k(U,W) = ¼( cot(θ_k/2)U − tan(θ_k/2)W ).

**(11.1)** *If ω_1, ω_2 ∈ Θ, σ ∈ {0,π}, ω ≡ ω_1+ω_2+σ and ω_1 ∈ Θ_e or ω_2 ∈ Θ_e, then ĉ_3(ω_1,ω_2,−ω) = 0.* Let ω_1 ∈ Θ_e. If ω ∈ Θ this follows from Lemma 5.1. Let ω ∉ Θ. If ω_1 = 0, then σ = π (otherwise ω = ω_2 ∈ Θ), so the factors are tangents; take φ = (δ, ω_2, −ω−δ) if ω_2 ∉ {0,π}, φ = (δ,δ,−π−2δ) if ω_2 = 0 (ω_2 = π would give ω = 0 ∈ Θ),
and let δ → 0 in Lemma 4.2: the terms with a(φ_1), a(φ_2) tend to 0 (a(δ) = O(δ⁴), a(ω_2) = 0, and the only possibly singular factor is O(1/δ)), and the term with a(φ_3) contains tan(δ/2) → 0. If ω_1 = π, then σ = 0, the factors are cotangents, cot((π+δ)/2) → 0, and the same argument works with (π+δ, ω_2, −ω−δ) or (π+δ,π+δ,−2δ).

**Proposition 11.1.** F(ζ,U,W) ≥ Σ_kD_k[ |ζ_k|⁴/(4sin²θ_k) + 4ν_k²|ζ_k|² ] + (5/8)B_0U⁴ + (5/8)B_πW⁴.

*Proof.* Take χ = χ_R as in Section 7 and x^ε = X^ε+V^ε with X^ε_j = εΣ_{ω∈Θ}ζ^{(ω)}χ(εj)e^{iωj}, V^ε_j = −ε²Σ_{ω∈Ω}b_ω(ζ)χ(εj)²e^{iωj}.

*Step 1.* As in Section 7, ε^{−3}H_A(x^ε) → Σ_kD_k|ζ_k|²∫χ'²+F(ζ,U,W)∫χ⁴. The changes: the components at Θ_e contribute O(ε²ε⁴ε^{−1}) to Q(X^ε), since a vanishes to order 4; ĉ_3 = 0 at all resonant triples of Θ³ by Lemma 5.1; and in 3T_3(X^ε,X^ε,V^ε) the pairs with an element of Θ_e do not contribute to the leading term by (11.1).

*Step 2 (near θ_k).* In (7.3) the sum of m_n now has a limit different from 0: on the support of χ, x_{2n+1} = ε(U−W)χ+…, x_{2n+2} = ε(U+W)χ+…, the dots being oscillating or O(ε²), so Σ_{2n≤s/ε}m_n → iν_k∫_{−∞}^sχ dt, because (U−W+cos θ_k(U+W))/(4sin θ_k) = ν_k. The off-diagonal limits are unchanged (−θ_k, π−θ_k ∉ 2πℤ). The limit system is
f' = iν_kχf+wχe^{−iλt}g, g' = −iν_kχg+\bar wχe^{iλt}f. Now r satisfies r' = i(λ+2ν_kχ)r+|w|χ(1−r²), (log|g|)' = |w|χRe r, and Step 3 of Section 7 gives the growth rate (|w|²−(λ+2ν_k)²/4)_+^{1/2}. The contribution of a neighbourhood of θ_k to lim inf_R R^{−1}lim inf_ε ε^{−3}H_A(x^ε) is at least
(1/π)D_k4sin²θ_k∫λ²(|w|²−(λ+2ν_k)²/4)_+^{1/2}dλ = (1/π)D_k4sin²θ_k(π|w|⁴+4ν_k²π|w|²) = D_k[|ζ_k|⁴/(4sin²θ_k)+4ν_k²|ζ_k|²], |w| = |ζ_k|/(2sin θ_k).

*Step 3 (near the point 2).* We show that the part of H_A(x^ε) that comes in Lemma 3.1 from φ ∈ (0,ρ) and from the ζ_j > 0 contributes at least (5/8)B_0U⁴ to the same lower limit. Let h = ε^{1/2}.

*(3a) U > 0.* Let N_ε(e) be the number of eigenvalues of J_0+x^ε in (2+εe,∞). Every eigenvalue 2cosh η, η > 0, is a zero ζ_j = e^{−η} of α. So Σ_{ζ_j>0}G_A(ζ_j) ≥ ∫_0^∞4sinh²s A(2cosh s)·#{eigenvalues > 2cosh s}ds, and with s = hk, A(2cosh hk) = B_0h⁴k⁴(1+O(h²k²)), 2cosh hk = 2+ε(k²+o(1)),

  lim inf_ε ε^{−3}Σ_{ζ_j>0}G_A(ζ_j) ≥ ∫_0^{√(2U)}4B_0k⁶ lim inf_ε hN_ε(k²+o(1))dk

by Fatou's lemma. *Claim:* lim inf_ε hN_ε(e) ≥ (R/2π)(2U−e)^{1/2} for 0 < e < 2U (N_ε is monotone, so the o(1) is harmless). Let e < e' < 2U, M > 1, ℓ = ⌊M/h⌋. The sites n with [2n−2,2n+2] ⊂ [0,R/ε] contain at least R/(2ε(ℓ+2))−2 disjoint blocks of ℓ+1 consecutive sites. On a block with first site n_1 consider the span of the functions
ψ_{n_1+i} = sin(πmi/ℓ), 0 ≤ i ≤ ℓ, 1 ≤ m ≤ m_0 := ⌊(ℓ/π)(ε(2U−e'))^{1/2}⌋. The functions vanish at both ends of the block, so ⟨Jψ,ψ'⟩ = 0 for functions of different blocks. For ψ in the span of one block

  ⟨(J−2)ψ,ψ⟩ = −Σ(ψ_{n+1}−ψ_n)² + Σ_n[x_{2n+1}ψ_n²+x_{2n+2}ψ_nψ_{n+1}] ≥ ‖ψ‖²[2εU−(πm_0/ℓ)²−Cε^{3/2}] ≥ ‖ψ‖²(εe'−Cε^{3/2}) > εe‖ψ‖²

for small ε: Σ(ψ_{n+1}−ψ_n)² ≤ (πm_0/ℓ)²‖ψ‖² ≤ Cε‖ψ‖²; the non-oscillating parts of x_{2n+1}, x_{2n+2} are ε(U−W), ε(U+W), with sum 2εU; Σψ_nψ_{n+1} = ‖ψ‖²−½Σ(ψ_{n+1}−ψ_n)²; and for the oscillating parts |Σ_ne^{2iωn}ψ_n²| ≤ C_ωΣ|ψ_{n+1}²−ψ_n²| ≤ Ch‖ψ‖², similarly for ψ_nψ_{n+1} (ω ∈ Θ_i, 2ω ∉ 2πℤ). By the min-max principle
hN_ε(e) ≥ h(R/(2ε(ℓ+2))−2)m_0 ≥ (R/2M)[(M/π)(2U−e')^{1/2}−2]−o(1); let ε → 0, then M → ∞, then e' → e. This proves the claim. Since ∫_0^{√(2U)}k⁶(2U−k²)^{1/2}dk = (2U)⁴·5π/256, the contribution is at least 4B_0(R/2π)(2U)⁴5π/256 = (5/8)B_0U⁴R.

*(3b) U < 0.* Let φ = hk, 0 < k² < 2|U|, Γ = (2|U|−k²)^{1/2}. *Claim:* lim inf_ε h log|α^ε(e^{ihk})| ≥ RΓ/2 − C with C independent of R and k. For a real or complex solution u of p_{n+1}u_{n+1}+q_nu_n+p_nu_{n−1} = 2cos(hk)u_n put Y_n = (u_n, (u_n−p_nu_{n−1})/h). With d = x_{2n+2}/2 one finds
u_{n+1} = u_n+h(Y_n)_2+O(h²|Y_n|) and (Y_{n+1})_2 = (Y_n)_2−h[k²+(x_{2n+1}+x_{2n+2})/ε]u_n+O(h²|Y_n|), i.e. Y_{n+1} = (1+hE_n+O(h²))Y_n, E_n = [[0,1],[−k²−(x_{2n+1}+x_{2n+2})/ε, 0]], and (x_{2n+1}+x_{2n+2})/ε = 2Uχ(2εn)+(oscillating terms with frequencies 2ω, ω ∈ Θ_i)+O(ε).
So all transfer matrices over n-length ℓ, and their inverses, have norm ≤ e^{Chℓ}. Fix S ≥ 1. Over any block of n-length ⌊S/h⌋ inside {χ = 1} the transfer matrix is e^{SE}+o(1), E = [[0,1],[Γ²,0]], uniformly in the block, by the averaging argument of Section 7 (the partial sums of h·(oscillating terms) are O(h), uniformly). e^{SE} has the eigenvalues e^{±SΓ}. In
eigen-coordinates the cone {|y_2| ≤ |y_1|} is mapped into itself by all block matrices if ε is small (S, k fixed), and |y_1| grows at least by the factor e^{SΓ}−o(1). There are at least R/(2ε)·h/S−2 = R/(2hS)−2 such blocks, so the transfer matrix 𝒯_0 over {χ = 1} satisfies lim inf h log‖𝒯_0‖ ≥ RΓ/2 (the possible incomplete block at the end costs O(1)). The two transition layers have
n-length ≤ 1/ε, so the full transfer matrix 𝒯 satisfies lim inf h log‖𝒯‖ ≥ RΓ/2−C. Finally, in the basis of the free solutions e^{±iφn} (Y-vectors (1,(1−e^{∓ihk})/h)e^{±ihkn}, a basis of ℂ² that stays bounded with bounded inverse as h → 0, k fixed) 𝒯 has the matrix [[\bar α, β],[\bar β, α]] up to unimodular factors, so ‖𝒯‖ ≤ C_k|α|. This proves the claim. Since
ε^{−3}(1/π)∫_0^ρa(φ)4sin²φ log|α|dφ = (4B_0/π)∫k⁶(1+o(1))h log|α^ε(e^{ihk})|dk (φ = hk, ε^{−3}h⁷ = h), Fatou's lemma (ε → 0, then after division by R, R → ∞) gives the contribution (4B_0/π)∫_0^{√(2|U|)}k⁶Γ/2 dk = (2B_0/π)(2|U|)⁴5π/256 = (5/8)B_0U⁴.

*Step 4 (near −2).* Conjugation by the unitary map e_n ↦ (−1)^ne_n and multiplication by −1 turn J into the matrix with the same p_n and with −q_n, i.e. x_j into (−1)^jx_j, A(x) into A(−x), ω into ω+π, and exchange U and W. So Step 3 gives (5/8)B_πW⁴ from the neighbourhood of −2.

All these contributions come from disjoint parts of the nonnegative expression in Lemma 3.1. Dividing by R and letting R → ∞ in Step 1 we get the proposition. ∎

**Lemma 11.2 (coercivity of the second KdV energy).** There is c_K > 0 such that 𝒦(u) := ∫(u''²−5uu'²+(5/4)u⁴)dt ≥ c_K∫(u''²+u⁴)dt for all real u ∈ H²(ℝ).

*Proof.* Let ρ(u,p) = (u⁶+p⁴)^{1/12}, S(X) = −1.08+1.8X+0.45X²+0.25X³+0.55X⁴ and γ(u,p) = pρ⁴S(u/ρ²), γ(0,0) = 0. γ is smooth outside 0 and homogeneous: γ(s²u,s³p) = s⁷γ(u,p) for s > 0; so γ ∈ C¹(ℝ²) and |γ_u| ≤ Cρ⁵, |γ_p| ≤ Cρ⁴. For u ∈ H²(ℝ) the function γ(u,u') is locally absolutely continuous, tends to 0 at ±∞, and
its derivative γ_uu'+γ_pu'' is integrable, because ρ(u,u')⁸ ≤ C(u⁴+|u'|^{8/3}) ∈ L¹. So its integral is 0 and

  𝒦(u) = ∫[ u''²+γ_p(u,u')u''+γ_u(u,u')u'−5uu'²+(5/4)u⁴ ]dt.

For 0 ≤ c < 1 the minimum over u'' of (1−c)u''²+γ_pu'' is −γ_p²/(4(1−c)). So it suffices that f_c(u,p) := (5/4)u⁴−5up²+γ_up−γ_p²/(4(1−c)) ≥ cρ⁸ for some c > 0. Both sides are homogeneous of degree 8 and even in p, so it suffices to look at the compact curve ρ = 1, p ≥ 0, where p² = √(1−u⁶), and, f_c being continuous in c uniformly there, it suffices that f_0 > 0 on this curve.
On the curve, with v = 1−u⁶: γ_up = √v(2u⁵S+vS'), γ_p = (1+4v/3)S−(2/3)uvS' (S, S' at u). The script `code_A/kdv_certificate.py` proves f_0 ≥ 1/25 for all u ∈ [−1,1] with interval arithmetic (and tests the two derivative formulas). Then 𝒦(u) ≥ c∫(u''²+ρ⁸) ≥ c∫(u''²+u⁴). ∎
(For A = (4−x²)² this coercivity is contained in the Main Lemma of Kupin's 2004 paper, which is proved there for q = 0 and for p = 1.)

**Proposition 11.3.** Proposition 8.1 holds for A.

*Proof.* We follow the proof of Proposition 8.1 and indicate the changes. Write u = z^{(0)}, w = z^{(π)} (real functions), z = (z_1,…,z_N), ν_k(t) = ν_k(u(t),w(t)), and

  𝓡 = ‖z'‖_2²+‖z‖_4^4+‖u''‖_2²+‖u‖_4^4+‖w''‖_2²+‖w‖_4^4.

For a real band-limited u: ‖u'‖_4 ≤ Cκ‖u‖_4, ‖u'''‖_2 ≤ κ‖u''‖_2, and ‖u'‖_4² ≤ 3‖u‖_∞‖u''‖_2, because ∫u'⁴ = −3∫uu'²u''.

(a) Q(x) ≥ Q(X)+Q(v), Q(X) ≥ (1−Cκ)[Σ_kD_k∫|z_k'|²+½B_0∫u''²+½B_π∫w''²].

(b) *Cubic part.* T_3(X,X,X) = −4Σ_kD_k∫ν_k Im(z_k'\bar z_k)dt−(5/2)B_0∫uu'²dt−(5/2)B_π∫ww'²dt+O((κ+‖x‖_∞)𝓡).
 We go through the resonant triples ω ∈ Θ³ and expand E = −12ĉ_3(ω+ξ) on Π at ξ = 0, as in the proof of Lemma 5.1. By the argument of Corollary 5.2 a term ξ_2^iξ_3^jg(ξ) with g smooth gives an integral bounded by the product of the norms ‖∂^iz_2‖‖∂^jz_3‖‖z_1‖ with Hölder exponents 2,4,4 or 2,2,∞.
 – *ω ∈ Θ_i³*: O(κ‖z'‖_2‖z‖_4²), as before.
 – *One element of Θ_e, no singular factor* (ω_1 = 0, Σ_ω ≡ π, or ω_1 = π, Σ_ω ≡ 0): E = ΣP_l with P_1 divisible by ξ_1⁴ and P_2, P_3 by ξ_2², ξ_3²; the bound is C(‖u''''‖_2‖z‖_4²+‖z''‖_2‖u‖_4‖z‖_4) and the same with w, which is O(κ𝓡).
 – *(0,ω,−ω), ω ∈ Θ_i, Σ ≡ 0.* Let D = D_k, ω = ±θ_k. In the notation of Case 2 of Lemma 5.1, g = a(ω+ξ_2)cot((−ω+ξ_3)/2)+a(−ω+ξ_3)cot((ω+ξ_2)/2) = D cot(ω/2)(ξ_3²−ξ_2²)+O(|ξ|³), so g_1 = D cot(ω/2)(ξ_3−ξ_2)+O(|ξ|²) and E = −ξ_1cot(ξ_1/2)g_1+O(ξ_1⁴) = −2D cot(ω/2)(ξ_3−ξ_2)+(terms ξ_2²g, ξ_2ξ_3g, ξ_3²g).
 The last terms are bounded by C(‖u‖_4‖z''‖_2‖z‖_4+‖u‖_∞‖z'‖_2²) = O((κ+‖x‖_∞)𝓡). The six orderings of (0,θ_k,−θ_k) give equal contributions; with ξ_l ↔ −i∂ on the l-th factor, (ξ_3−ξ_2) acts on z_k⊗\bar z_k as −i(z_k\bar z_k'−z_k'\bar z_k) = −2Im(z_k'\bar z_k), so the main term gives 6·½·(1/6)D_kcot(θ_k/2)·(−2)∫u Im(z_k'\bar z_k)dt = −D_kcot(θ_k/2)∫u Im(z_k'\bar z_k)dt.
 – *(π,ω,−ω), Σ ≡ π.* Now κ_π(π+ξ_1) = −cot(ξ_1/2) and the other factors are tangents; the same computation gives +D_ktan(θ_k/2)∫w Im(z_k'\bar z_k)dt. Together with the previous item this is −4D_k∫ν_kIm(z_k'\bar z_k)dt.
 – *(0,0,0).* E∏tan(ξ_l/2) = Σa(ξ_l)tan(ξ_l/2) = ½B_0Σξ_l⁵+O(|ξ|⁷). On Π, Σξ_l⁵ = (5/2)(Σξ_l²)ξ_1ξ_2ξ_3 (Newton's identities with ξ_1+ξ_2+ξ_3 = 0). So E = 10B_0Σξ_l²+O(|ξ|³), and T_3 gets ½·(−10B_0/12)·∫(−3u''u²)dt = (5/4)B_0∫u''u² = −(5/2)B_0∫uu'². The terms of order ≥ 3 are bounded by C(‖u'''‖_2‖u‖_4²+‖u''‖_2‖u'‖_4‖u‖_4) = O(κ𝓡).
 – *(π,π,π)*: the same with B_π, w (tan((π+ξ)/2) = −cot(ξ/2) enters quadratically).
 – *(0,π,π), (π,0,0) and permutations.* By Case 2 of Lemma 5.1 (m = 2) E vanishes to order ≥ 3, so the contribution is bounded by products such as ‖w'''‖_2‖w‖_4‖u‖_4 and ‖w''‖_2‖w'‖_4‖u‖_4, i.e. O(κ𝓡).

(c) T_4(X,X,X,X) = ½∫L_4(z,u,w)dt+O((κ+‖x‖_∞)𝓡): replacing z^{(ω)}(t+i) by z^{(ω)}(t) costs O(‖z'‖_2‖x‖_∞𝓡^{1/2}) for ω ∈ Θ_i and O(κ𝓡) for ω ∈ Θ_e, since ‖u(·+i)−u‖_4 ≤ C‖u'‖_4 ≤ Cκ‖u‖_4.

(d) As before, with ‖X‖_4 ≤ C𝓡^{1/4}.

(e) 3T_3(X,X,v) = Σ_jW_jv_j+O(‖x‖_∞^{1/2}(𝓡+‖v‖_2²)), W_j = Σ_{ω∈Ω}a(ω)b_ω(z(j))e^{iωj}: by (11.1) the pairs with an element of Θ_e do not contribute to the main term. The error is ‖v‖_2 times the ℓ²-norm of products with one difference; these norms are ≤ C(‖x‖_∞‖z'‖_2+‖u'‖_4𝓡^{1/4}+‖w'‖_4𝓡^{1/4}) ≤ C‖x‖_∞^{1/2}𝓡^{1/2}, because
 ‖u'‖_4 ≤ C‖u‖_∞^{1/2}‖u''‖_2^{1/2} ≤ C‖x‖_∞^{1/2}𝓡^{1/4}.

(f) Unchanged (y contains only the interior components).

(g) Adding up and using Proposition 11.1 pointwise for ∫F(z,u,w)dt, we get (with 4D_kν_k²|z_k|²−4D_kν_kIm(z_k'\bar z_k)+D_k|z_k'|² = D_k|z_k'−2iν_kz_k|²)

  H_A(x) ≥ Σ_kD_k∫[ |z_k'−2iν_kz_k|²+|z_k|⁴/(4sin²θ_k) ]dt + ½B_0𝒦(u)+½B_π𝒦(w)+ηQ(v)−C(κ+η+‖x‖_∞^{1/2})𝓡−C‖x‖_∞^{1/2}‖v‖_2².

By Lemma 11.2 and ∫|z_k'|² ≤ 2∫|z_k'−2iν_kz_k|²+8∫ν_k²|z_k|² ≤ 2∫|z_k'−2iν_kz_k|²+C(‖u‖_4²+‖w‖_4²)‖z_k‖_4², the sum of the first three terms is ≥ c_2𝓡 with c_2 > 0. Choose κ = η small, then δ small, as in (g) of Section 8. Finally Q(x) ≤ 2Q(X)+2Q(v) ≤ C𝓡+2Q(v) and ‖x‖_4^4 ≤ C𝓡+C_κQ(v). ∎

**Proof of Theorem 5.** Replace Proposition 8.1 by Proposition 11.3 in the proof of Theorem 2. ∎

---

## 12. Comparison principle

Let A, B ≥ 0 be polynomials and B ≤ C_0A on [−2−ε,2+ε]. If J ∈ 𝒥 and Λ_A(J) < ∞, then Λ_B(J) < ∞. Indeed, log^+(2πσ'_{ac}/√(4−x²))·√(4−x²) ≤ 2πσ'_{ac} is integrable, so the finiteness of the integral in Λ_A is equivalent to
∫A√(4−x²)log^+(√(4−x²)/(2πσ'_{ac}))dx < ∞, which is monotone in A; and F_B ≤ C_0F_A on [−2−ε,2+ε], outside of which X is finite. In particular the finiteness of Λ_A depends only on the zeros of A in [−2,2] and their multiplicities. (Used only for A without zeros in [−2,2] at the beginning of Section 8.)

---

## 13. How this bears on the sheet, and what stays open

The sheet asks for a characterization of Λ_A(J) < ∞ by ⟨A(J_0)dj,dj⟩ < ∞ together with suitable ℓ^p conditions, and says that finding the correct formulation is part of the problem.
- If all zeros of A in [−2,2] have multiplicity 2, the answer is: (r2) and dj ∈ ℓ⁴ (Theorems 2, 5). This is the hoped-for counterpart of the case "all m_k = 1".
- If A has an interior zero x_0 of multiplicity ≥ 4 (and at least one of A(2), A(−2), A(x_0²−2), A(2−x_0²) is not 0), then no condition of the form "(r2) and dj ∈ ℓ^r" characterizes Λ_A(J) < ∞: for r > 4 it is not sufficient (Theorem 3(a)), and (r2) is not necessary (Theorem 3(b)). For r = 4 it is sufficient (Theorem 1).
- Open: (1) the right nonlinear condition for interior zeros of multiplicity ≥ 4. Lemma 4.2 suggests that at order two x must be replaced by x + N(x,x), where the bilinear map N has the symbol −⅛κ_σ(φ_1)κ_σ(φ_2) (the correction added to the pure wave X in Theorem 3(b) is −N(X,X)). (2) Zeros of multiplicity ≥ 4 at ±2 when there are no interior zeros of multiplicity ≥ 4: Theorem 1 is all I have; the natural guess is ℓ^{μ+2} for multiplicity μ
 (constant perturbations give H_A ≍ |u|^{μ+2} per unit length); compare Kupin's work on (4−x²)^{m}. (3) The exceptional case in Theorem 3 (A = 0 at each of the four points 2, −2, x_0²−2, 2−x_0²).

---

## 14. Literature

*Read:* [NPVY] in full; Kupin 2004, Lukić 2013 and Yan 2026 in full or nearly; the other papers below at the level of introductions and theorem statements, H. Krüger 2012 only through its abstract and main statement. Proofs in these papers were not checked. *Searched* (21 Dec 2026): OpenAlex citations of [NPVY] (20 works) and of Laptev–Naboko–Safronov 2003 (42 works); citations of Safronov 2004, Golinskii–Zlatoš, Breuer–Simon–Zeitouni, Simon–Zlatoš, Kupin 2004/2005, Lukić 2013/2016, Yan 2018;
arXiv listings for "Verblunsky", "Killip–Simon", "sum rules" + "Jacobi matrices", "higher order Szegő", "Lukic conjecture", authors Kupin, Safronov, Lukić, Simonov, Denisov; web searches for each claim. Not accessible: Section 2.8 of Simon's books *OPUC, Part 1* and *Szegő's theorem and its descendants* (known only through quotations in the papers).

| Claim | Verdict | Closest results |
|---|---|---|
| Main claim of the brief | KNOWN | [NPVY], Theorem 6.4. For l = 2 (A = x²): A. Laptev, S. Naboko, O. Safronov, CMP 241 (2003), 91–110, Theorem 1.2. Hilbert–Schmidt form also in D. Damanik, R. Killip, B. Simon, Ann. of Math. 171 (2010), Theorem 12.3 |
| Theorem 1 | NEW AS FAR AS WE CAN TELL; partly known | O. Safronov, Ark. Mat. 42 (2004), 363–377, Theorem 0.1: the same equivalence under the stronger assumption J − J_0 ∈ S_3 (dj ∈ ℓ³) and A(±2) ≠ 0, any interior zeros. His Remark 1 says, without proof, that the result can be generalized to weights that vanish at ±2. His Remark 2: "The question whether the condition (0.5) can be substituted by a weaker assumption is still open. However one can try to work with the class S_4 using two trace formulas for J_0 + Q and J_0 − Q simultaneously." A related one-sided result with ℓ⁴ potentials: O. Safronov, arXiv:2509.20320 (2025), Theorem 1.1 (Schrödinger operators with point interactions; from the coefficients to a local logarithmic integral, away from the critical points, with the pair V, −V). On the circle: L. Golinskii, A. Zlatoš, Constr. Approx. 26 (2007), 361–382, Theorem 1.4 (α ∈ ℓ⁴, all multiplicities) |
| Theorem 2 | NEW AS FAR AS WE CAN TELL | Without a priori assumption known only for A = x² and A = U_l² (see line 1). P. Yuditskii (arXiv:1505.00972) writes in 2015 that only for the family related to Chebyshev polynomials the general criterion could be converted into explicit relations on the coefficients. The two-sided inequality for A = x² is in the proof of Theorem 1.2 of Laptev–Naboko–Safronov |
| Theorem 3 (a), (b) | NEW AS FAR AS WE CAN TELL | Counterexamples on the circle (to sufficiency), for two critical points: M. Lukić, Constr. Approx. 38 (2013), 161–169 (multiplicities (2,1), Simon's form); J. Yan, arXiv:2607.26419 (unrefereed, 2026; multiplicities (3,3), Lukić's form). The mechanism (new frequencies produced by products) is the one behind these examples and was described by Lukić (2013, end of Section 1; and CMP 306 (2011), Theorem 1.2, for the location of possible pure points of Jacobi matrices); see also H. Krüger, J. Math. Anal. Appl. 395 (2012), 776–787, for embedded eigenvalues at higher harmonics of slowly decaying oscillating potentials. For one critical point on the circle the implication is true (J. Yan, Constr. Approx. 48 (2018), Theorem 4), so the failure at one point is specific to Jacobi matrices |
| Theorem 4 | "⇐" KNOWN (Golinskii–Zlatoš, Theorem 1.4). "⇒": KNOWN for N = 1 (Simon) and N = 2 (B. Simon, A. Zlatoš, JAT 134 (2005), 114–129, Theorem 1.3); for N ≥ 3 NEW AS FAR AS WE CAN TELL | For N ≥ 3 only conditional results were found: Golinskii–Zlatoš (α ∈ ℓ⁴ assumed; "It remains open for N ≥ 3"), J. Breuer, B. Simon, O. Zeitouni, Duke Math. J. 167 (2018), Theorem 7.1 (roots of unity, α ∈ ℓ⁴ assumed), Z. Du, arXiv:2312.01323, Theorems 4.12 and 4.14 (cube roots of unity, conditional). A preprint claiming the full conjecture (D. Piao, arXiv:2601.12332) was withdrawn by its author |
| Theorem 5 | NEW AS FAR AS WE CAN TELL; KNOWN for A = (4−x²)² | S. Kupin, Proc. AMS 132 (2004), 1377–1383, Theorem 0.1 and Main Lemma. For dj ∈ ℓ³ and weights vanishing at ±2 see Remark 1 of Safronov 2004 (stated without proof). The weight 4−x² (simple zeros at ±2) is not in the class considered here, because it is negative outside [−2,2]; for it see A. Zlatoš, J. Funct. Anal. 225 (2005), 371–382, Theorem 3 (dj ∈ ℓ³ assumed) |

*Credit for the method.* Sum rules with positive terms: K. Case, R. Killip–B. Simon, [NPVY], Laptev–Naboko–Safronov, Kupin. Reduction to finite truncations: [NPVY]. The use of J_0 ± Q: Safronov. Step-by-step sum rules on the circle: Simon, Golinskii–Zlatoš, Denisov–Kupin. What seems to be new here: (i) the explicit cubic symbol (Lemma 4.2), which shows
that the cubic term is controlled by ‖b(S)x‖_2‖x‖_4²; (ii) the lower bound for the resonant quartic form by the growth of solutions (a semiclassical limit of the sum rule itself) instead of algebraic manipulation of the coefficients.

---

## 15. Steps an auditor should attack hardest

1. **Proposition 7.1** (heart of Theorems 2, 3, 5): Step 1 (all terms of order ε³, in particular 3T_3(X,X,V) = −Σa|b_ω|² and the disappearance of T_3(X,X,X)), Step 2 (averaging with the correct w), Step 3 (r(0) is independent of R), and the two uses of Fatou's lemma. The same for the circle (Section 10).
2. **Lemma 4.2**: the residue computation, the growth bound O(e^{|Im τ|}) and the functional ℓ_A killing (1±ζ)/(1∓ζ). Everything about the cubic term rests on it.
3. **Lemma 5.1**, Cases 2 and 3 (division by ξ_1; the ideal (ξ_1^m,ξ_2^m,ξ_3^m) contains all germs of order ≥ 2m−2).
4. **Proposition 8.1**, items (e), (f): the term linear in v is not small; it is compared with the second term in (7.1) with the exact constant. Check that C does not depend on κ, and the order of the choices κ = η, then δ.
5. **Lemma 6.2** (passage between the half-line and the two-sided functional) and the use of [NPVY], Theorem 1.4, as a black box; for Theorem 4 the identity (10.2).
6. **Section 11**: Step 3 of Proposition 11.1 (behaviour near ±2), the certificate in Lemma 11.2, and the constants in (b) of Proposition 11.3 (the cross term −4D_kν_kIm(z_k'\bar z_k) must match 4ν_k²|z_k|² exactly). `check_endpoints.py` tests these constants.
7. **Theorem 3(b)**: Lemma 9.1 (linearity in A, positivity for A ≥ 0 only near [−2,2], the averaging over the phase for the special angles, and the script `quartic_symbolic.py`).
8. **Theorem 3(a)**: L_4(ζ) > 0, i.e. the values of b_0, b_π, b_{±2θ}, b_{±2θ+π}, and the coincidences of frequencies (θ = π/4, 3π/4, π/2, π/3, 2π/3).

---

## 16. Proposed sheet text

*Correction of "Previous results", first item:* replace "and, for the Laptev–Naboko–Safronov case …, the Appendix proposition" by the following.

```latex
and, for the Laptev--Naboko--Safronov case $A=U_l^2$ ($U_l(2\cos\varphi)=\sin l\varphi/\sin\varphi$), the Appendix results:
$\Lambda_A(J)<\infty$ iff $T_l(J)-T_l(J_0)$ is Hilbert--Schmidt (Proposition~6.3 of arXiv v3) iff the sums of $l$ consecutive
$p_j^2-1$ and of $l$ consecutive $q_j$ are in $\ell^2$ and $(p_j^2-1)^2,\,q_j^2\in\ell^2$ (Theorem~6.4). So for these weights the
characterization by $\langle A(J_0)dj,dj\rangle<\infty$ and $dj\in\ell^4$ is already in \cite{NPVY}.
\item \emph{A priori $\ell^3$.} Safronov \cite{Saf}: if $J-J_0\in\mathfrak S_3$ and $A(\pm2)\ne0$, then
$\Lambda_A(J)<\infty$ iff $\langle A(J_0)dj,dj\rangle<\infty$. For $A=(4-x^2)^2$ Kupin \cite{Ku04} proved without a priori
assumption that $\Lambda_A(J)<\infty$ iff $dj\in\ell^4$ and the second differences of $p,q$ are in $\ell^2$.
```

*"Our progress":*

```latex
\section{Our progress}
Write $x=dj$, $a(\varphi)=A(2\cos\varphi)=|b(e^{i\varphi})|^2$; the condition $\langle A(J_0)dj,dj\rangle<\infty$ means
\[ \text{(r2)}\qquad b(S)\,dj\in\ell^2 . \]
\begin{theorem*}[A priori $\ell^4$] For every polynomial $A\ge0$ and every $J$ with $dj\in\ell^4$:
$\Lambda_A(J)<\infty$ if and only if \textup{(r2)} holds.\end{theorem*}
\begin{theorem*}[Double zeros] Let all zeros of $A\ge0$ in $[-2,2]$ have multiplicity two (at arbitrary points, $\pm2$ allowed),
and let $J$ have spectrum $[-2,2]\cup X$, $X$ accumulating only at $\pm2$. Then $\Lambda_A(J)<\infty$ if and only if
\textup{(r2)} holds and $dj\in\ell^4$. For small finitely supported $x$,
$H_A(J_0+x)\asymp\langle A(J_0)x,x\rangle+\|x\|_4^4$.\end{theorem*}
\begin{theorem*}[Higher multiplicity] Let $x_0=2\cos\theta\in(-2,2)$ be a zero of $A$ of multiplicity at least $4$, and let at least one
of the numbers $A(2),A(-2),A(x_0^2-2),A(2-x_0^2)$ be nonzero (for example, let $x_0$ be the only zero). Then for
$dj_j=(j+1)^{-1/4}\cos(\theta j+\tau_0)$ ($\tau_0=0$ if $x_0\neq0$, $\tau_0=\pi/4$ if $x_0=0$) \textup{(r2)} holds and
$dj\in\ell^r$ for all $r>4$, but $\Lambda_A(J)=\infty$. Moreover, there is $J'$ with $dj'_j-dj_j=O(j^{-1/2})$ such that
$\Lambda_A(J')<\infty$, while $dj'\notin\ell^4$ and \textup{(r2)} fails for $J'$.\end{theorem*}
So the literal counterpart of Simon's conjecture is true when all zeros of $A$ are double (the case $m_k=1$), and false in both directions for interior
zeros of higher multiplicity, even for one critical point. By-product on the circle: Simon's conjecture holds when all $m_k=1$, for any
number of points (the implication from the integral to the coefficients seems to be new for three or more points).

\emph{Idea of the proof.} $H_A(J_0+x)=\frac12\langle A(J_0)x,x\rangle+T_3(x)+T_4(x)+O(\|x\|_5^5)$. The cubic symbol is explicit: on
$\varphi_1+\varphi_2+\varphi_3\in\pi\mathbb Z$ it is $-\frac1{12}\sum_i a(\varphi_i)\prod_{l\ne i}\kappa(\varphi_l)$ with
$\kappa=\cot(\cdot/2)$ or $\tan(\cdot/2)$, so $|T_3(x)|\le C\langle A(J_0)x,x\rangle^{1/2}\|x\|_4^2+C\|x\|_4^4$; this gives the first
theorem. For the second one, after completing the square in the non-resonant components, a quartic form $F(\zeta)$ in the resonant
amplitudes remains. Testing the sum rule on long slowly modulated perturbations and using the exponential growth of solutions
in the gaps gives $F(\zeta)\ge\sum_k\frac12A''(x_k)|\zeta_k|^4$. If $A$ vanishes to order $4$ at $x_0$, the square cannot be completed
for the pure wave $\zeta e^{i\theta j}$, and the quadratic resonances at the energies $\pm2,\pm(x_0^2-2)$ make $H_A$ infinite; adding the
quadratic correction makes $H_A$ finite but destroys \textup{(r2)}.

\emph{What remains.} The correct (nonlinear) condition for zeros of multiplicity at least $4$.
```

New bibliography entries (data checked on the published first pages or arXiv):

```latex
\bibitem{Saf} O.~Safronov, \emph{The spectral measure of a Jacobi matrix in terms of the Fourier transform of the perturbation},
Ark.\ Mat.\ \textbf{42} (2004), 363--377.
\bibitem{Ku04} S.~Kupin, \emph{On a spectral property of Jacobi matrices}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{132} (2004), 1377--1383.
\bibitem{GZ} L.~Golinskii, A.~Zlato\v{s}, \emph{Coefficients of orthogonal polynomials on the unit circle and higher-order Szeg\H{o}
theorems}, Constr.\ Approx.\ \textbf{26} (2007), 361--382; arXiv:math/0509192.
\bibitem{SZ} B.~Simon, A.~Zlato\v{s}, \emph{Higher-order Szeg\H{o} theorems with two singular points}, J.\ Approx.\ Theory
\textbf{134} (2005), 114--129; arXiv:math-ph/0409065.
```

Check of the constant in the text: D_k/(4sin²θ_k) = ½A''(x_k).
