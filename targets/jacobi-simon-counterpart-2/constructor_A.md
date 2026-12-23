Curated by Paata Ivanisvili

# The Killip–Simon functional with polynomial weight: slowly varying perturbations and zeros of high multiplicity (problem N149)

Target `jacobi-simon-counterpart-2`, constructor A. Work started 23:15 PT, main version complete 23:50 PT, Monday 21 December 2026. The claims (Theorems 1–3, Corollary 1) were formulated by a colleague (21 December, 22:00 PT); this file contains complete proofs of them and two further theorems, marked (+).
Source: F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, Int. Math. Res. Not. 2005, no. 3, 155–186, arXiv:math/0311469 (v3) = [NPVY]; numbers below are those of the arXiv version.

**STATUS: all claims of `blind_statements_A.md` are PROVED (Theorems 1–5, Corollary 1); for the question of the sheet the result is PARTIAL.**
- For every weight A ≥ 0 and all J with first differences in ℓ²: Λ_A(J) < ∞ if and only if the two edges of the local spectrum, 2(p_n−1)+q_n and 2(p_n−1)−q_n, are in ℓ^{μ_++2} and ℓ^{μ_-+2} (Theorem 1). For A = (4−x²)^{2k} this is the exponent 2k+2 (Corollary 1).
- (+) For every weight A ≥ 0 and all J whose coefficients are of bounded variation modulo a period N: a complete characterization of Λ_A(J) < ∞ in terms of the gaps of the local periodic matrices, for zeros of A of every multiplicity (Theorem 4). This contains a full answer for interior zeros of multiplicity ≥ 4 in this class.
- No exponent r makes "(r2) and dj ∈ ℓ^r" a characterization if A vanishes at all points 2cos(πl/N), 0 ≤ l ≤ N, with multiplicities that are not all equal (Theorem 5 (+); special case Theorem 2). This settles the exceptional configuration of the sheet for x_0 = 0 in the negative unless the three multiplicities agree.
- For A = x⁴, q = 0 and spectrum [−2,2]: (r2) and dj ∈ ℓ⁶ suffice (Theorem 3).

Not claimed: a characterization for general J when A has an interior zero of multiplicity ≥ 4 or a zero of multiplicity ≥ 4 at ±2.

---

## 1. Setting and claims

**Matrices.** J is a bounded half-line Jacobi matrix, Je_0 = q_0e_0+p_1e_1, Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1} (n ≥ 1), p_n > 0, q_n ∈ ℝ; σ is the spectral measure of e_0; J_0 is the free matrix (p ≡ 1, q ≡ 0). 𝒥 is the class of J with spectrum [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] discrete, with ±2 as the only possible accumulation points.
If p_n → 1 and q_n → 0, then J−J_0 is compact and J ∈ 𝒥 by Weyl's theorem. x = dj is the sequence x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0; (Sx)_j = x_{j+1}; Dp_n = p_{n+1}−p_n, Dq_n = q_{n+1}−q_n.

**Weights.** A is a real polynomial, A ≥ 0 on ℝ, A ≢ 0; a(φ) = A(2cos φ) = |b(e^{iφ})|² with a real polynomial b (Fejér–Riesz). Condition **(r2)**: b(S)x ∈ ℓ²(ℤ). μ(t) is the multiplicity of t ∈ ℝ as a zero of A (0 if A(t) ≠ 0; it is always even); μ_± = μ(±2), μ_0 = μ(0). As in [NPVY], for J ∈ 𝒥

  Λ_A(J) = Σ_{t∈X}F_A(t)+(1/2π)∫_{−2}^2 log(√(4−t²)/(2πσ'_ac(t)))A(t)√(4−t²)dt ∈ (−∞,+∞],  F_A(t) = |∫_{±2}^tA(s)√(s²−4)ds| for ±t > 2, F_A = 0 on [−2,2].

**Theorem 1 (differences in ℓ²).** Let J ∈ 𝒥 and Σ_n(|Dp_n|²+|Dq_n|²) < ∞. Then Λ_A(J) < ∞ if and only if Σ_n|2(p_n−1)+q_n|^{μ_++2} < ∞ and Σ_n|2(p_n−1)−q_n|^{μ_-+2} < ∞.

**Corollary 1.** Let A(x) = (4−x²)^{2k}, k ≥ 1, J ∈ 𝒥, Dp, Dq ∈ ℓ². Then Λ_A(J) < ∞ if and only if (p_n−1) and (q_n) are in ℓ^{2k+2}.

**Theorem 2.** Let A(0) = A(2) = A(−2) = 0 and μ_0 ≠ min(μ_+,μ_-), for example A = x⁴(4−x²)². Then for no r ∈ [1,∞) is the statement "for all J ∈ 𝒥: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^r" true. More precisely, within the matrices J ∈ 𝒥 with q ≡ 0: if the equivalence holds for some r, then (a) r = min(μ_+,μ_-)+2, and (b) r = μ_0+2.

**Theorem 3.** Let A(x) = x⁴, and let J have q_n = 0 for all n and spectrum exactly [−2,2]. If (r2) holds and dj ∈ ℓ⁶, then Λ_A(J) < ∞. (Here (r2) means p_n+2p_{n+1}+p_{n+2}−4 ∈ ℓ².)

**Theorem 4 (+) (bounded variation modulo a period).** Let N ≥ 1, x_l = 2cos(πl/N), and let J satisfy p_n → 1, q_n → 0 and Σ_n(|p_{n+N}−p_n|+|q_{n+N}−q_n|) < ∞. For k ≥ 0 let J_k be the two-sided N-periodic Jacobi matrix whose coefficients with indices kN+1,…,(k+1)N are those of J. For large k the spectrum of J_k is an interval [E_-(k),E_+(k)] without
N−1 open, possibly empty, intervals (a_l(k),b_l(k)), 1 ≤ l ≤ N−1, a_l(k) ≤ b_l(k), with E_±(k) → ±2, a_l(k), b_l(k) → x_l. Put g_l(k) = b_l(k)−a_l(k) and d_l(k) = dist(x_l,[a_l(k),b_l(k)]). Then for every A: Λ_A(J) < ∞ if and only if

  Σ_k { |E_+(k)−2|^{μ_++2}+|E_-(k)+2|^{μ_-+2}+Σ_{l=1}^{N−1}g_l(k)²(g_l(k)+d_l(k))^{μ(x_l)} } < ∞  (sum over large k; 0⁰ = 1).

**Theorem 5 (+) (when can an exponent exist?).** Let N ≥ 1 and let A vanish at all points x_l = 2cos(πl/N), 0 ≤ l ≤ N, with multiplicities μ_l = μ(x_l). (a) If the numbers μ_0,…,μ_N are not all equal, then for no r ∈ [1,∞) is the statement "for all J ∈ 𝒥: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^r" true.
(b) If all μ_l are equal to μ, then for all J as in Theorem 4 (with this N) condition (r2) holds automatically, and Λ_A(J) < ∞ if and only if dj ∈ ℓ^{μ+2}.

(In Theorem 5 μ_0 is the multiplicity of x_0 = 2 and μ_N that of x_N = −2; elsewhere μ_0 is the multiplicity of 0.)

## 2. Claim ledger and black boxes

| Claim | Tag |
|---|---|
| Lemma 1 (truncation) | [proved] from (N1)–(N3) |
| Lemma 2 (energy per period of a periodic matrix), Lemma 3 (its size near the free matrix) | [proved]; formula tested numerically (Section 9) |
| Lemma 4 (slowly varying sequences, differences in ℓ²) | [proved]; tested numerically |
| Theorem 1, Corollary 1 | [proved], use (N1)–(N4) |
| Theorem 2, Theorem 4, Theorem 5 | [proved], use (N1)–(N3) |
| Theorem 3 | [proved], uses [BSZ], Theorem 9.1 |

*Black boxes.*
- **(N1)** [NPVY, Theorem 1.4]: for J ∈ 𝒥, Λ_A(J) < ∞ if and only if the series Σ_{k≥0}h_k^+(J) converges; then the sum is Λ_A(J). Here h_k^+(J) = −a_0log p_{k+1}+⟨(Φ(J)−Φ(J_0))e_k,e_k⟩, a_0 = (1/π)∫_{−2}^2A(t)√(4−t²)dt, and Φ is a polynomial of degree m+2, m = deg A, with Φ'(z) = zA(z)−(1/π)∫_{−2}^2(A(t)−A(z))/(t−z)·√(4−t²)dt.
- **(N2)** [NPVY, (10) and the remark after (11)]: for the matrix J(n) with the coefficients p_k, q_k for k < n and 1, 0 for k ≥ n, Λ_A(J(n)) = Σ_kh_k^+(J(n)) (a finite sum).
- **(N3)** [NPVY, Corollary 2.3]: lim inf_nΛ_A(J(n)) ≥ Λ_A(J).
- **(N4)** [S. A. Denisov, Proc. Amer. Math. Soc. 132 (2004), 847–852]: if the essential spectrum of J is [−2,2] and σ'_ac > 0 a.e. on [−2,2], then p_n → 1, q_n → 0. If J ∈ 𝒥 and Λ_A(J) < ∞, then log σ'_ac is finite a.e. on [−2,2] (A(t)√(4−t²) > 0 a.e.), so (N4) applies.
- **[BSZ]** J. Breuer, B. Simon, O. Zeitouni, *Large deviations and the Lukic conjecture*, Duke Math. J. 167 (2018), 2857–2902, arXiv:1703.00653, Theorem 9.1: let ν be a probability measure on the unit circle with density w of its absolutely continuous part and with real Verblunsky coefficients (α_n)_{n≥0} (infinite support) such that (S−1)²(S+1)α ∈ ℓ², (S−1)²α ∈ ℓ⁴, α ∈ ℓ⁶. Then
 ∫(1−cos θ)²(1+cos θ)log w(θ)dθ > −∞.

---

## 3. The two-sided functional and truncations

For a two-sided bounded Jacobi matrix J (coefficients p_n > 0, q_n, n ∈ ℤ) let

  h_n(J) = −a_0log p_{n+1}+⟨(Φ(J)−Φ(J_0))e_n,e_n⟩, n ∈ ℤ,

where J_0 is now the two-sided free matrix. Put K = m+2. As Φ has degree K, h_n(J) is a real-analytic function of the coefficients p_j, q_j with |j−n| ≤ K, the same function for all n (shift invariance). On the set {p_j ∈ [1/2,2], |q_j| ≤ 1} it is bounded, and

  |h_n(J)−h_n(J')| ≤ C Σ_{|j−n|≤K}(|p_j−p'_j|+|q_j−q'_j|).  (3.1)

If J is a finite perturbation of J_0, put H_A(J) = Σ_{n∈ℤ}h_n(J) = −a_0Σlog p_n+tr(Φ(J)−Φ(J_0)). This number is invariant under the reflection e_n ↦ e_{−n}.

**Lemma 1 (truncation).** Let J be a half-line Jacobi matrix with p_n → 1, q_n → 0. For 1 ≤ n_0 < n let J^{(n_0,n)} be the two-sided matrix with the coefficients p_j, q_j for n_0 ≤ j < n and 1, 0 for all other j. For every n_0 such that p_j ∈ [1/2,2], |q_j| ≤ 1 for j ≥ n_0: Λ_A(J) < ∞ if and only if sup_{n>n_0}H_A(J^{(n_0,n)}) < ∞.

*Proof.* If k ≥ n_0+K, the coefficients of J(n) and of J^{(n_0,n)} with indices in [k−K,k+K] agree, so h_k^+(J(n)) = h_k(J^{(n_0,n)}). There are at most finitely many (a number independent of n) further nonzero terms in the two sums, and they are bounded uniformly in n (inf p_n > 0). So

  |Σ_kh_k^+(J(n))−H_A(J^{(n_0,n)})| ≤ C, C independent of n.  (3.2)

(⇒) J ∈ 𝒥. By (N1) the partial sums of Σh_k^+(J) are bounded. h_k^+(J(n)) = h_k^+(J) for k < n−K−1, h_k^+(J(n)) = 0 for k ≥ n+K, and the terms in between are bounded uniformly in n. So sup_nΣ_kh_k^+(J(n)) < ∞; use (3.2). (⇐) By (3.2) and (N2), sup_nΛ_A(J(n)) < ∞, and (N3) gives Λ_A(J) < ∞. ∎

---

## 4. The energy per period of a periodic matrix

Let Y = (p_i,q_i)_{1≤i≤N}, p_i > 0, and let J_Y be the two-sided N-periodic Jacobi matrix with these coefficients. Put

  F_N(Y) = Σ_{n=1}^Nh_n(J_Y).

By periodicity the sum over any N consecutive n is the same. For κ ∈ ℝ let J_Y(κ) be the Hermitian N×N matrix that describes J_Y on the sequences with u_{n+N} = e^{iκ}u_n. The discriminant Δ_Y is the polynomial of degree N with leading coefficient (p_1⋯p_N)^{−1} for which det(z−J_Y(κ)) = (p_1⋯p_N)(Δ_Y(z)−2cos κ) for all κ (trace of the transfer matrix over a period). Hence for w ∈ [−2,2] all zeros of Δ_Y−w
are real, and σ(J_Y) = Σ_Y := {t ∈ ℝ : |Δ_Y(t)| ≤ 2}. For the free matrix Y_0 = (1,0)^N, Δ_{Y_0}(2cos k) = 2cos Nk.

*Density of states.* Let ω_Y be the probability measure with ∫f dω_Y = (1/N)Σ_{n=1}^N⟨f(J_Y)e_n,e_n⟩ = (1/(2πN))∫_0^{2π}tr f(J_Y(κ))dκ (f a polynomial). It is supported by Σ_Y, and by the substitution 2cos κ = Δ_Y(λ) (every λ in the interior of a band corresponds to two values of κ)

  dω_Y(λ) = |Δ_Y'(λ)|/(πN(4−Δ_Y(λ)²)^{1/2})dλ on Σ_Y.  (4.1)

*Lyapunov exponent.* For z ∈ ℂ write Δ_Y(z) = w+w^{−1}, |w| ≥ 1, and γ_Y(z) = (1/N)log|w| ≥ 0. Then

  ∫log|z−λ|dω_Y(λ) = (1/(2πN))∫_0^{2π}log|det(z−J_Y(κ))|dκ = (1/N)log(p_1⋯p_N)+γ_Y(z),  (4.2)

because (1/2π)∫_0^{2π}log|w+w^{−1}−2cos κ|dκ = (1/2π)∫log|w−e^{iκ}|dκ+(1/2π)∫log|1−w^{−1}e^{−iκ}|dκ = log|w|. (The first equality in (4.2) is the definition of ω_Y, extended from polynomials to log|z−·| for z ∉ Σ_Y by approximation, and then to all z by continuity: by (4.1) the potential of ω_Y is continuous.) For real t, γ_Y(t) = 0 if |Δ_Y(t)| ≤ 2 and γ_Y(t) = (1/N)arccosh(|Δ_Y(t)|/2) otherwise.

**Lemma 2.** Let dρ(t) = π^{−1}A(t)√(4−t²)dt on [−2,2] (total mass a_0). For all N and Y

  F_N(Y) = N( ∫F_A dω_Y+∫_{−2}^2γ_Y dρ ) ≥ 0.  (4.3)

*Proof.* (i) *There is a constant c_0 with Φ(t) = c_0+F_A(t)+∫log|t−s|dρ(s) for all t ∈ ℝ.* Since (1/π)∫_{−2}^2√(4−s²)/(s−z)ds = √(z²−4)−z (branch ~ z at ∞), the definition of Φ' gives, for z ∉ [−2,2],

  Φ'(z) = zA(z)−∫dρ(s)/(s−z)+A(z)(√(z²−4)−z) = A(z)√(z²−4)+∫dρ(s)/(z−s)

(this is [NPVY], (9)). Let U(z) = Re(Φ(z)−∫log(z−s)dρ(s)) for Im z > 0. The derivative of the analytic function in the brackets is A(z)√(z²−4), which is continuous up to the real line, so U extends continuously to ℝ, U(t) = Φ(t)−∫log|t−s|dρ(s), and U(t)−U(2) = Re∫_2^tA(s)(√(s²−4))_{+}ds with the boundary values from above. These are positive for s > 2, purely imaginary on (−2,2)
and negative for s < −2. So U = U(2) =: c_0 on [−2,2], U = c_0+F_A for t > 2, and for t < −2 U(t) = c_0+∫_t^{−2}A(s)|s²−4|^{1/2}ds = c_0+F_A(t).

(ii) By (i), Fubini's theorem and (4.2), ∫Φ dω_Y = c_0+∫F_Adω_Y+∫[(1/N)log(p_1⋯p_N)+γ_Y(s)]dρ(s) = c_0+∫F_Adω_Y+(a_0/N)log(p_1⋯p_N)+∫γ_Ydρ. For the free matrix γ_{Y_0} = 0 and F_A = 0 on Σ_{Y_0} = [−2,2], so ∫Φ dω_{Y_0} = c_0. Therefore

  F_N(Y) = −a_0log(p_1⋯p_N)+N∫Φ dω_Y−N∫Φ dω_{Y_0} = N(∫F_Adω_Y+∫γ_Ydρ). ∎

**Lemma 3 (size near the free matrix).** There are a neighbourhood 𝒰 of Y_0 in ℝ^{2N} and c, C > 0 such that for Y ∈ 𝒰 the spectrum Σ_Y is an interval [E_-,E_+] without N−1 (possibly empty) open intervals (a_l,b_l) near x_l = 2cos(πl/N), 1 ≤ l ≤ N−1; E_±, a_l, b_l depend continuously on Y, with the values ±2, x_l, x_l at Y_0; and with g_l = b_l−a_l, d_l = dist(x_l,[a_l,b_l])

  c𝒬(Y) ≤ F_N(Y) ≤ C𝒬(Y), 𝒬(Y) = |E_+−2|^{μ_++2}+|E_-+2|^{μ_-+2}+Σ_{l=1}^{N−1}g_l²(g_l+d_l)^{μ(x_l)}.

*Proof.* The coefficients of Δ_Y are continuous in Y. The function Δ_{Y_0} takes the value (−1)^l2 at x_l with Δ'_{Y_0}(x_l) = 0, (−1)^lΔ''_{Y_0}(x_l) < 0 for 1 ≤ l ≤ N−1; Δ_{Y_0}(2) = 2, Δ_{Y_0}(−2) = (−1)^N2 with nonzero derivatives; |Δ_{Y_0}| < 2 at the other points of [−2,2] and |Δ_{Y_0}| > 2 on ℝ∖[−2,2]. Let η > 0 be small. By Hurwitz' theorem, for Y close to Y_0 the polynomial Δ_Y−(−1)^l2 has exactly
two zeros in |z−x_l| < η; they are real, a_l ≤ b_l, and Δ_Y(t)−(−1)^l2 = (t−a_l)(t−b_l)R_l(t), where R_l is a polynomial with coefficients continuous in Y and (−1)^lR_l < 0 on [x_l−η,x_l+η]. In the same way Δ_Y−2 has exactly one zero E_+ near 2, Δ_Y(t)−2 = (t−E_+)R_+(t), R_+ > 0 near 2, and Δ_Y−(−1)^N2 has exactly one zero E_- near −2. Outside these neighbourhoods |Δ_Y| < 2 on [−2,2] and |Δ_Y| > 2 on ℝ∖[−2,2].
This gives the description of Σ_Y. By (4.3) F_N(Y)/N is the sum of the following nonnegative terms.

*Interior gaps.* On (a_l,b_l), |Δ_Y|/2−1 is comparable to (t−a_l)(b_l−t), and arccosh(1+ε) is comparable to ε^{1/2} for 0 ≤ ε ≤ 1. The density of ρ is comparable to |t−x_l|^{μ}, μ = μ(x_l), near x_l. So the contribution is comparable to I = ∫_{a_l}^{b_l}((t−a_l)(b_l−t))^{1/2}|t−x_l|^μdt. As |t−x_l| ≤ g_l+d_l and ∫_{a}^{b}((t−a)(b−t))^{1/2}dt = πg²/8, I ≤ g_l²(g_l+d_l)^μ. If d_l ≥ g_l, then |t−x_l| ≥ d_l ≥ (g_l+d_l)/2
and I ≥ c g_l²(g_l+d_l)^μ. If d_l < g_l, then |t−x_l| ≥ g_l/16 ≥ (g_l+d_l)/32 outside a set of length ≤ g_l/8, and the integral of ((t−a_l)(b_l−t))^{1/2} over a set of length ≥ 7g_l/8 is at least c g_l²; so again I ≥ c g_l²(g_l+d_l)^μ.

*The edge at 2.* Let u = E_+−2. If u < 0, the contribution of (E_+,2] is ∫_{E_+}^2γ_Ydρ, where γ_Y(t) is comparable to (t−E_+)^{1/2} and the density of ρ to (2−t)^{μ_++1/2}; the integral is comparable to ∫_0^{|u|}s^{1/2}(|u|−s)^{μ_++1/2}ds = C|u|^{μ_++2}. If u > 0, the contribution of (2,E_+] is ∫_2^{E_+}F_Adω_Y. For t ∈ (2,2+η], A(t) is comparable to (t−2)^{μ_+} (η small, so that A has no zero in (2,2+η]), so
F_A(t) is comparable to (t−2)^{μ_++3/2}, and by (4.1) the density of ω_Y is comparable to (E_+−t)^{−1/2}. The integral is comparable to ∫_0^us^{μ_++3/2}(u−s)^{−1/2}ds = Cu^{μ_++2}. The edge at −2 is treated in the same way. ∎

*Example N = 1.* J_Y = q+pJ_0 has the spectrum [q−2p,q+2p]. So E_+−2 = 2(p−1)+q =: u, −2−E_- = 2(p−1)−q =: v, and Lemma 3 reads: for (p,q) near (1,0)

  F_1(p,q) is comparable to |2(p−1)+q|^{μ_++2}+|2(p−1)−q|^{μ_-+2}.  (4.4)

---

## 5. Slowly varying sequences: proof of Theorem 1

**Lemma 4.** There are δ > 0 and C, depending only on A, such that for every two-sided finite perturbation J of J_0 with |p_n−1|+|q_n| ≤ δ for all n

  | H_A(J)−½Σ_{n∈ℤ}[F_1(p_n,q_n)+F_1(p_{n+1},q_n)] | ≤ C E, E = Σ_n(|Dp_n|²+|Dq_n|²).

*Proof.* Write Y_n = (p_n,q_n) ∈ ℝ², DY_n = Y_{n+1}−Y_n, and h_n(J) = h(Y_{n−K},…,Y_{n+K}), h real-analytic near ((1,0),…,(1,0)). Then h(Y,…,Y) = F_1(Y). Let G_i(Y) = (∂h/∂Y_{n+i})(Y,…,Y) ∈ ℝ², |i| ≤ K. By Taylor's formula

  h_n(J) = F_1(Y_n)+Σ_{|i|≤K}G_i(Y_n)·(Y_{n+i}−Y_n)+O(Σ_{|i|≤K}|Y_{n+i}−Y_n|²).

The sum over n of the last terms is O(E). For i > 0, Y_{n+i}−Y_n = Σ_{s=0}^{i−1}DY_{n+s}, and G_i(Y_n)·DY_{n+s} = G_i(Y_{n+s})·DY_{n+s}+O(|Y_{n+s}−Y_n||DY_{n+s}|) because G_i is Lipschitz; summing over n we get Σ_nG_i(Y_n)·(Y_{n+i}−Y_n) = iΣ_nG_i(Y_n)·DY_n+O(E). For i < 0 the same formula holds. With V = Σ_iiG_i,

  H_A(J) = Σ_nF_1(Y_n)+Σ_nV(Y_n)·DY_n+O(E).  (5.1)

(All sums are finite, since F_1(1,0) = 0.) Now apply (5.1) to the reflected matrix J~, which is unitarily equivalent to J by e_n ↦ e_{−n}: p~_n = p_{1−n}, q~_n = q_{−n}, H_A(J~) = H_A(J), and E is the same for J~. With m = −n: Y~_n = (p_{m+1},q_m), DY~_n = −(Dp_m,Dq_{m−1}). By the Lipschitz property of V = (V_1,V_2),

  Σ_nV(Y~_n)·DY~_n = −Σ_m[V_1(p_{m+1},q_m)Dp_m+V_2(p_{m+1},q_m)Dq_{m−1}] = −Σ_m[V_1(Y_m)Dp_m+V_2(Y_{m−1})Dq_{m−1}]+O(E) = −Σ_mV(Y_m)·DY_m+O(E).

So H_A(J) = Σ_mF_1(p_{m+1},q_m)−Σ_mV(Y_m)·DY_m+O(E). The mean of this and (5.1) is the assertion. ∎

*Remark.* The one-sided formula H_A = ΣF_1(p_n,q_n)+O(E) is false in general: the numerical test in Section 9 shows a deviation of order 1 for closed paths of the point (p_n,q_n) that enclose an area, while E → 0.

**Proof of Theorem 1.** Let u_n = 2(p_n−1)+q_n, v_n = 2(p_n−1)−q_n. In both directions p_n → 1 and q_n → 0: if Λ_A(J) < ∞, this is (N4); if the two sums converge, then u_n, v_n → 0. Choose n_0 such that |p_n−1|+|q_n| ≤ δ for n ≥ n_0, with δ ≤ 1/2 so small that Lemma 4 and (4.4) apply (also with p_{n+1} in place of p_n). Consider J^{(n_0,n)}. Its differences are those of J, except for two jumps at the ends, so its E is
bounded independently of n. The terms of the sum in Lemma 4 that involve the ends are bounded. So by Lemma 4

  H_A(J^{(n_0,n)}) = ½Σ_{n_0≤k<n}F_1(p_k,q_k)+½Σ_{n_0≤k<n−1}F_1(p_{k+1},q_k)+O(1), n → ∞.  (5.2)

(⇒) By Lemma 1 the left side is bounded in n. As F_1 ≥ 0, ΣF_1(p_k,q_k) < ∞, and (4.4) gives the convergence of the two sums.
(⇐) By (4.4) ΣF_1(p_k,q_k) < ∞. Moreover 2(p_{k+1}−1)±q_k = (2(p_k−1)±q_k)+2Dp_k, so by (4.4) and |s+t|^r ≤ 2^r(|s|^r+|t|^r), F_1(p_{k+1},q_k) ≤ C(|u_k|^{μ_++2}+|v_k|^{μ_-+2}+|Dp_k|²) (|2Dp_k|^{μ_±+2} ≤ C|Dp_k|², because Dp_k is bounded and μ_± ≥ 0). So the right side of (5.2) is bounded, and Λ_A(J) < ∞ by Lemma 1. ∎

**Proof of Corollary 1.** μ_+ = μ_- = 2k, and u_n+v_n = 4(p_n−1), u_n−v_n = 2q_n. ∎

---

## 6. Bounded variation modulo a period: proof of Theorem 4

**Lemma 5.** Let N ≥ 1, p_n → 1, q_n → 0, 𝒱 := Σ_n(|p_{n+N}−p_n|+|q_{n+N}−q_n|) < ∞, and Y_k = (p_j,q_j)_{kN<j≤(k+1)N}. Then Λ_A(J) < ∞ if and only if Σ_kF_N(Y_k) < ∞.

*Proof.* Choose k_0 ≥ 1 such that p_j ∈ [1/2,2], |q_j| ≤ 1 for j > k_0N, let n_0 = k_0N+1, n = MN+1, M > k_0. Let B_k = {kN+1,…,(k+1)N} and let K' be an integer with K'N ≥ K+N. For k_0+K' ≤ k < M−K' and i ∈ B_k the numbers h_i(J^{(n_0,n)}) and h_i(J_{Y_k}) (J_{Y_k} with the coefficients Y_k at the indices of B_k, continued periodically) are compared by (3.1): for |j−i| ≤ K the coefficients of the two matrices at j differ by at most the sum of
|p_{s+N}−p_s|+|q_{s+N}−q_s| over the at most K'+1 steps s ≡ j (mod N) that lead from j to B_k. Hence

  |Σ_{i∈B_k}h_i(J^{(n_0,n)})−F_N(Y_k)| ≤ CΣ_{|s−kN|≤(K'+2)N}(|p_{s+N}−p_s|+|q_{s+N}−q_s|),

and the sum over k of the right sides is at most C'𝒱. The other blocks contribute zero (far from [n_0,n)) or belong to a set of at most 4K'+4 blocks with bounded contributions. So H_A(J^{(n_0,n)}) = Σ_{k_0≤k<M}F_N(Y_k)+O(1), uniformly in M; for n not of the form MN+1, H_A(J^{(n_0,n)}) differs from the value for the next such n by O(1), by (3.1) and the boundedness of the h_i. As F_N ≥ 0, Lemma 1 gives the assertion. ∎

**Proof of Theorem 4.** Y_k → Y_0 as k → ∞. Combine Lemma 5 with Lemma 3. ∎

*What the theorem says.* A zero of A at x_l helps only if the gap of the local periodic matrix that is opened by the perturbation is short *and* close to x_l. For a pure wave x_j = ρ(j)cos(πlj/N) the gap at x_l has length of order ρ, but terms of order ρ² move the edges ±2 and open or move the other gaps; if A does not vanish there, these effects cost Σρ⁴. This is the mechanism behind Theorem 3 of the project's first paper on N149, now with an exact formula for all orders (for the angles πl/N).

---

## 7. Theorems 2 and 5: there is no exponent in general

**First order perturbation theory.** Let x_j be a real 2N-periodic sequence and Y = Y(h) the N-periodic matrix with 2(p_n−1) = h x_{2n}, q_n = h x_{2n+1}. On sequences, J_{Y(h)}−J_0 = hV, (Vu)_n = ½x_{2n}u_{n−1}+x_{2n+1}u_n+½x_{2n+2}u_{n+1}. For x_j = e^{iφj} and u_n = e^{iϑn},

  (Vu)_n = e^{iφ}(1+cos(ϑ+φ))e^{i(ϑ+2φ)n}.  (7.1)

Let θ_l = πl/N and x_j = cos θ_lj, 0 ≤ l ≤ N.

**Lemma 6.** For the matrix Y^{(l)}(h) given by x_j = h cos θ_lj, h → 0+: (i) if 1 ≤ l ≤ N−1, then g_l = 2h+O(h²), d_l = 0 for small h, and |E_+−2|, |E_-+2|, g_i, d_i (i ≠ l) are O(h²); (ii) if l = 0, then E_+−2 = 2h, E_- = −2, and all gaps are empty; (iii) if l = N, then E_+ = 2, E_- = −2−2h, and all gaps are empty.

*Proof.* (ii), (iii): the matrix is constant, p = 1+h/2, q = ±h, with spectrum [q−2p,q+2p]. (i) The numbers a_i, b_i are the two eigenvalues near x_i of the Hermitian matrix J_{Y(h)}(πi) = J_0(πi)+hV(πi) (multiplier e^{iπi} = (−1)^i), and x_i is a double eigenvalue of J_0(πi) with the eigenvectors e^{±iθ_in}, 1 ≤ i ≤ N−1. So a_i, b_i = x_i+hν+O(h²), where ν runs through the eigenvalues of the 2×2 matrix of V on the span of e^{±iθ_in} (normalized).
By (7.1), with cos θ_lj = ½(e^{iθ_lj}+e^{−iθ_lj}), V maps e^{iϑn} to a combination of e^{i(ϑ+2θ_l)n} and e^{i(ϑ−2θ_l)n} with the coefficients ½e^{iθ_l}(1+cos(ϑ+θ_l)) and ½e^{−iθ_l}(1+cos(ϑ−θ_l)). Since 2θ_l ∉ 2πℤ, the diagonal entries vanish. The off-diagonal entry from e^{iθ_in} to e^{−iθ_in} is nonzero only if 2θ_i+2θ_l ∈ 2πℤ or 2θ_i−2θ_l ∈ 2πℤ, that is θ_i = π−θ_l or θ_i = θ_l. In the first case the coefficient is
½e^{iθ_l}(1+cos π) = 0. In the second case it is ½e^{−iθ_l}(1+cos 0) = e^{−iθ_l}, of modulus 1 (if θ_i = θ_l = π/2 both cases occur, and the first contributes 0). So ν = ±1 for i = l and ν = 0 for i ≠ l. This gives the statements on g_i, d_i. E_+ is the eigenvalue near 2 of J_{Y(h)}(0), a simple eigenvalue of J_0(0) (if N ≥ 2) with the eigenvector 1, and V1 is orthogonal to 1; so E_+ = 2+O(h²). In the same way E_- is the eigenvalue near −2 of
J_{Y(h)}(πN) with the eigenvector (−1)^n, and V maps it to frequencies π±2θ_l ≢ π. ∎

**The test matrices.** For s > 0, N ≥ 1, 0 ≤ l ≤ N let J^{[l,s]} be given by

  x_j = dj_j = ½j^{−s}cos(θ_lj), j ≥ 2 (x_1 = q_0 = 0).

Then |x_j| ≤ 1/2, p_n > 0, p_n → 1, q_n → 0, J^{[l,s]} ∈ 𝒥, and:
 (1) dj ∈ ℓ^r if and only if sr > 1 (|cos θ_lj| = 1 for j ∈ 2Nℤ).
 (2) If A(x_l) = 0, then (r2) holds for every s > 0: b(e^{±iθ_l}) = 0, because |b(e^{iθ_l})|² = A(x_l), so b(S)(j^{−s}e^{±iθ_lj}) = Σ_kb_k((j+k)^{−s}−j^{−s})e^{±iθ_l(j+k)} = O(j^{−s−1}) ∈ ℓ².
 (3) |x_{j+2N}−x_j| = O(j^{−s−1}), so Theorem 4 and Lemma 5 apply. Let h_k = ½(2kN)^{−s}. The coefficients in Y_k differ from those of Y^{(l)}(h_k) by O(k^{−s−1}) (the block k of J corresponds to 2N consecutive indices j close to 2kN, and cos θ_lj is 2N-periodic). As F_N is Lipschitz near Y_0, Λ_A(J^{[l,s]}) < ∞ if and only if Σ_kF_N(Y^{(l)}(h_k)) < ∞.
 (4) Let μ_i = μ(x_i), 0 ≤ i ≤ N (so μ_0 = μ_+, μ_N = μ_-), μ_* = min_iμ_i. By Lemmas 3 and 6, for small h

  c h^{μ_l+2} ≤ F_N(Y^{(l)}(h)) ≤ C(h^{μ_l+2}+h^{2(μ_*+2)}).  (7.2)

**Proof of Theorem 5 (a).** Suppose that the equivalence holds for some r. Let μ_i = μ_* and μ_l > μ_*. For J^{[i,s]}, F_N(Y^{(i)}(h)) is comparable to h^{μ_*+2} by (7.2), so Λ_A < ∞ if and only if s(μ_*+2) > 1; (r2) holds by (2), and dj ∈ ℓ^r if and only if sr > 1. This for all s > 0 gives r = μ_*+2. Now take J^{[l,s]} with s = 1/r. By (7.2) F_N(Y^{(l)}(h)) ≤ Ch^{r'}, r' = min(μ_l+2,2(μ_*+2)) > r,
so Σ_kF_N(Y^{(l)}(h_k)) ≤ CΣk^{−r'/r} < ∞ and Λ_A(J^{[l,s]}) < ∞, although dj ∉ ℓ^r. Contradiction. ∎

**Proof of Theorem 5 (b).** b vanishes at all 2N-th roots of unity e^{±iθ_l}, so b(S) = b_1(S)(S^{2N}−1) with a polynomial b_1, and b(S)x ∈ ℓ¹ ⊂ ℓ², because (S^{2N}−1)x ∈ ℓ¹ by assumption. *Claim:* for Y near Y_0, |Y−Y_0| is comparable to |E_+−2|+|E_-+2|+Σ_{l=1}^{N−1}g_l. Let x_j = Σ_{l=−N+1}^{N}ξ_le^{iθ_lj} be the 2N-periodic sequence that belongs to Y (θ_{−l} = −θ_l, ξ_{−l} is the conjugate of ξ_l). By (7.1) and first order perturbation
theory: the diagonal and off-diagonal entries of V on the span of e^{±iθ_in}, 1 ≤ i ≤ N−1, come from frequencies φ with 2φ ≡ 0 and with 2φ ≡ ∓2θ_i (mod 2π). The off-diagonal entry from e^{iθ_in} to e^{−iθ_in} has the contributions φ = −θ_i: ξ_{−i}e^{−iθ_i}·2, and φ = π−θ_i: coefficient 1+cos(θ_i+π−θ_i) = 0. The two diagonal entries are real and equal to each other: φ = 0 gives ξ_0(1+cos θ_i), φ = π gives ξ_Ne^{iπ}(1+cos(θ_i+π)). So
g_i = 4|ξ_i|+O(|x|²). Similarly E_+−2 = 2ξ_0+O(|x|²) (φ = 0: ξ_0(1+cos 0); φ = π: factor 1+cos π = 0) and E_-+2 = −2ξ_N+O(|x|²) (from ϑ = π, φ = 0: factor 0; φ = π: ξ_Ne^{iπ}(1+cos 2π)). Hence |x| ≤ C(|E_+−2|+|E_-+2|+Σg_l)+C|x|², and the claim follows for small |x| (the opposite inequality is clear). With μ_l = μ for all l, 𝒬(Y) in Lemma 3 is at least
c(|E_+−2|+|E_-+2|+Σg_l)^{μ+2} ≥ c|Y−Y_0|^{μ+2} and at most C|Y−Y_0|^{μ+2} (d_l = O(|Y−Y_0|)). So by Theorem 4 Λ_A(J) < ∞ if and only if Σ_k|Y_k−Y_0|^{μ+2} < ∞, that is dj ∈ ℓ^{μ+2}. ∎

**Proof of Theorem 2.** The first assertion is Theorem 5 (a) with N = 2 (x_0 = 2, x_1 = 0, x_2 = −2), because μ_0 ≠ min(μ_+,μ_-) implies that the three multiplicities are not all equal; it also follows from (a) and (b), since the two values of r are different. We prove (a) and (b), which use only q ≡ 0.
(a) Let q ≡ 0, p_n = 1−½n^{−s}, n ≥ 1, s > 0 (p_n ≥ 1/2). p_n is monotone, so Lemma 5 with N = 1 applies: Λ_A(J) < ∞ if and only if ΣF_1(p_n,0) < ∞. By (4.4) with 2(p_n−1) = −n^{−s} this is comparable to n^{−s(μ+2)}, μ = min(μ_+,μ_-). So Λ_A(J) < ∞ if and only if s(μ+2) > 1. (r2): x_{2n} = −n^{−s}, x_{2n+1} = 0; b(1) = b(−1) = 0 implies Σ_{k even}b_k = Σ_{k odd}b_k = 0, so (b(S)x)_j = O(j^{−s−1}) ∈ ℓ².
dj ∈ ℓ^r if and only if sr > 1. The equivalence for all s > 0 forces r = μ+2.
(b) Let q ≡ 0, p_n = 1+½(−1)^nn^{−s}. Here N = 2, Y_k = (p_{2k+1},p_{2k+2}), and Y_k differs by O(k^{−s−1}) from (1−a,1+a), a = a_k = ½(2k+1)^{−s}. For p_1 = 1−a, p_2 = 1+a, q = 0 the discriminant is Δ(t) = (t²−p_1²−p_2²)/(p_1p_2), so the spectrum is {2a ≤ |t| ≤ 2}: E_± = ±2, a_1 = −2a, b_1 = 2a, g_1 = 4a, d_1 = 0. By Lemma 3 F_2 is comparable to a^{μ_0+2}. So Λ_A(J) < ∞ if and only if s(μ_0+2) > 1. (r2): x_{2n} = (−1)^nn^{−s}, x_{2n+1} = 0,
b(i) = b(−i) = 0 (A(0) = 0), so Σ_{k even}b_ki^k = Σ_{k odd}b_ki^k = 0 and (b(S)x)_j = O(j^{−s−1}). dj ∈ ℓ^r if and only if sr > 1. So r = μ_0+2. ∎

---

## 8. Theorem 3: A = x⁴, q = 0, spectrum [−2,2]

*Step 0: reduction to the circle.* Let σ be the spectral measure, a symmetric probability measure on [−2,2] with infinite support (q ≡ 0). Let ν be the probability measure on the unit circle, invariant under conjugation, with ∫g(2cos θ)dν(θ) = ∫g dσ (Szegő map), β_n its Verblunsky coefficients (real), β_{−1} = −1. By the Geronimus relations (B. Simon, *Orthogonal Polynomials on the Unit Circle*, Sect. 13.1; see also M. Lukic, Constr. Approx. 44 (2016), Section 4)

  p_{n+1}² = (1−β_{2n−1})(1−β_{2n}²)(1+β_{2n+1}), n ≥ 0.

As σ is symmetric, ν is also invariant under z → −z, hence β_{2n} = 0, and ν is the 2-sieved measure of a probability measure ν_1 (the image of ν under z → z²) with Verblunsky coefficients α_n = β_{2n+1} ∈ (−1,1). So

  p_{n+1}² = (1−α_{n−1})(1+α_n), n ≥ 0, α_{−1} = −1.  (8.1)

The densities (with respect to dθ/2π) are related by v(θ) = 2π|sin θ|σ'_ac(2cos θ) and v(θ) = w(2θ), w the density of ν_1. With t = 2cos θ and no eigenvalues outside [−2,2],

  Λ_A(J) = (1/2π)∫_0^π log(2sin²θ/w(2θ))A(2cos θ)4sin²θ dθ, A(2cos θ)·4sin²θ = 64cos⁴θ sin²θ = 8(1+cos 2θ)²(1−cos 2θ).

As log(2sin²θ) is integrable, Λ_A(J) < ∞ if and only if ∫_0^{2π}(1+cos φ)²(1−cos φ)log w(φ)dφ > −∞. Let ν_2 be the rotation of ν_1 by the angle π. Its density is w(φ+π) and its Verblunsky coefficients are α~_n = (−1)^{n+1}α_n, so S acts on α~ as −S on α. By [BSZ], Theorem 9.1, applied to ν_2, it suffices to show

  (S+1)²(S−1)α ∈ ℓ², (S+1)²α ∈ ℓ⁴, α ∈ ℓ⁶.  (8.2)

*Step 1: α_n → 0.* By assumption p_n → 1. Suppose α_n does not tend to 0. By compactness and a diagonal argument there are n_i → ∞ with α_{n_i+k} → α^{(k)} for all k ∈ ℤ and α^{(0)} ≠ 0. By (8.1) (1−α^{(k−1)})(1+α^{(k)}) = 1, so α^{(k)} = α^{(k−1)}/(1−α^{(k−1)}); hence all α^{(k)} ≠ 0 and 1/α^{(k)} = 1/α^{(k−1)}−1, 1/α^{(k)} = 1/α^{(0)}−k for all k ∈ ℤ. But |1/α^{(k)}| ≥ 1 for all k, while some integer k has |1/α^{(0)}−k| ≤ 1/2. Contradiction.

*Step 2: a difference equation.* For n ≥ 1 let g_n = (α_n+α_{n−1})/2, d_n = (α_n−α_{n−1})/2, t_n = p_n−1. Then (8.1) reads (1+t_{n+1})² = (1+d_n)²−g_n², i.e. (d_n−t_{n+1})(2+d_n+t_{n+1}) = g_n², so

  d_n = t_{n+1}+½g_n²(1+ε_n), ε_n → 0; g_{n+1}−g_n = d_n+d_{n+1}.  (8.3)

(r2) for A = x⁴, b(z) = (z²+1)², says f_n := t_n+2t_{n+1}+t_{n+2} ∈ ℓ². So

  g_{n+2}−g_n = d_n+2d_{n+1}+d_{n+2} = f_{n+1}+½[(1+ε_n)g_n²+2(1+ε_{n+1})g_{n+1}²+(1+ε_{n+2})g_{n+2}²].  (8.4)

*Step 3: g ∈ ℓ⁴.* Let n_1 be such that |ε_n| ≤ 1/2 for n ≥ n_1; then the last term in (8.4) is at least ¼(g_n²+g_{n+2}²). Multiply (8.4) by w_n = g_{n+2}²+g_{n+2}g_n+g_n²; ½(g_n²+g_{n+2}²) ≤ w_n ≤ (3/2)(g_n²+g_{n+2}²), and (g_{n+2}−g_n)w_n = g_{n+2}³−g_n³. Let S_N = Σ_{n_1≤n≤N}(g_n⁴+g_{n+2}⁴). Summing over n_1 ≤ n ≤ N,

  (1/8)S_N ≤ Σ¼(g_n²+g_{n+2}²)w_n ≤ Σ(g_{n+2}³−g_n³)+Σ|f_{n+1}|w_n ≤ 4sup|g_n|³+3‖f‖_2S_N^{1/2}.

So S_N is bounded and g ∈ ℓ⁴.

*Step 4: (8.2).* By (8.4) and g² ∈ ℓ², (S+1)²d = (g_{n+2}−g_n)_n ∈ ℓ². Since α_{n+1}−α_n = 2d_{n+1}, (S+1)²(S−1)α = 2S(S+1)²d ∈ ℓ². Since α_{n+1}+α_n = 2g_{n+1}, (S+1)²α = 2S(S+1)g ∈ ℓ⁴. Finally α_n = g_n+d_n, g ∈ ℓ⁴ ⊂ ℓ⁶, and d_n = t_{n+1}+O(g_n²) ∈ ℓ⁶, because t ∈ ℓ⁶ and g² ∈ ℓ² ⊂ ℓ⁶. ∎

---

## 9. Tests

(Programs in /tmp, not kept; double precision.)
- Lemma 2: both sides of (4.3) for random Y with |p_i−1|, |q_i| about 0.1, N = 1, 2, 3 and A = (4−x²)², x⁴(4−x²)², x⁴: agreement to 8 digits in all nine cases (for example N = 3, A = (4−x²)²: 0.53771601 and 0.53771601).
- Lemma 4: p_n = 1+0.3e^{−(n/M)²}, q_n a second bump, M = 20, 40, 80, 160. (H_A−½Σ[F_1(p_n,q_n)+F_1(p_{n+1},q_n)])/E tends to a constant (−8.1 for (4−x²)², −24.5 for x⁴, −1.87 for (2−x)² with a shifted bump). In the last case the one-sided difference (H_A−ΣF_1(p_n,q_n))/E grows like M (48, 97, 197, 395), as explained in the remark after Lemma 4.
- Consistency with known theorems: A ≡ 1: Theorem 1 gives p−1, q ∈ ℓ² (Killip–Simon, for differences in ℓ²); A = (4−x²)², exponent 4 (Kupin 2004); Theorem 4 with N = 2, A = x²: the condition is Σ[u²+v²+g_1²(g_1+d_1)²] < ∞, which for x small is the condition of Laptev–Naboko–Safronov (sums of two consecutive entries in ℓ², all entries in ℓ⁴).

---

## 10. How the results bear on the question of the sheet

**Verbatim:** "We believe that related to this quadratic form condition ⟨A(J_0)dj,dj⟩ < ∞ should play an important role in a counterpart of Simon's conjecture". The problem on the sheet: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj, with exponents given by the multiplicities of the zeros of A, or, where this is impossible, find the condition that has to replace them.
- *Theorem 1, Corollary 1:* answer for part (ii) of "What remains" (zeros at ±2 of any multiplicity) under the a priori assumption Dp, Dq ∈ ℓ²; the exponent is the expected one, μ_±+2. The sufficiency in Corollary 1 is due to Kupin (2005) under an additional condition; the necessity was not known. *Open:* the same without the assumption on the differences.
- *Theorem 4:* answer for part (i) (interior zeros of any multiplicity) in the class of bounded variation modulo a period, including the condition that has to replace (r2) and ℓ^r: it is a condition on the gaps of the local periodic matrices. *Open:* perturbations with other frequencies, and general J.
- *Theorems 2, 5:* part (iii), the exceptional configuration A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0. For x_0 = 0 the literal counterpart fails unless the multiplicities of 0, 2, −2 are equal; more generally it fails if A vanishes at all 2cos(πl/N) with different multiplicities. If all these multiplicities are equal, the literal counterpart is true in the class of Theorem 4. *Open:* whether it is then true for all J.
- *Theorem 3:* one implication for A = x⁴ in the class q = 0, σ(J) = [−2,2]; so the counterexample of the first paper for x_0 = 0 needs q ≠ 0 or eigenvalues outside [−2,2].

---

## 11. Literature and credit

- S. Kupin, J. Funct. Anal. 227 (2005), 1–29, Theorem 3 and Corollary 4: sufficiency in Corollary 1 (weights (4−x²)^{m−1/2}, m = 2k+1, with an additional condition on the coefficients); he writes that necessary and sufficient conditions are not known.
- On the circle: M. Lukic, Constr. Approx. 44 (2016), 283–296, arXiv:1310.6712, Theorem 1.1 (one critical point, differences in ℓ²: equivalence with α ∈ ℓ^{2m+2}). Theorem 1 is the analogue for Jacobi matrices, for all weights at the same time; for q = 0, σ(J) = [−2,2] and A = (4−x²)^{2k} it follows from his theorem. The proof is different: the coefficient of the lowest order is found from the spectrum of the constant matrix (Lemma 2), not from test sequences.
- The energy formula (4.3) is a form of the variational characterization of the equilibrium measure in an external field; for A = 1 and N-periodic matrices compare Killip–Simon, Ann. of Math. 158 (2003), and the large deviation proofs of sum rules by Gamboa–Nagel–Rouault. NEW AS FAR AS WE CAN TELL in this use.
- Theorems 4 and 5: not found in print. Criteria through gap lengths are standard for periodic KdV and Toda (Marchenko–Ostrovskii, Garnett–Trubowitz, Korotyaev), for fixed period and other functionals.
- Theorem 3: corollary of Breuer–Simon–Zeitouni, Theorem 9.1; compare Lukic, Constr. Approx. 38 (2013), 161–169, Theorem 1.3.
Searches: colleague's list in catalog/recheck/sweep2_E2.md, block N149 (21 December 2026).

---

## 12. Steps an auditor should attack hardest

1. Lemma 4: the first-order terms. The reflection shifts p against q (p~_n = p_{1−n}, q~_n = q_{−n}); this is why the symmetrized sum appears.
2. Lemma 2, part (i): the sign and branch of √(z²−4) for t < −2, and the use of (4.2) on Σ_Y itself.
3. Lemma 3: lower bound for the interior gap when x_l lies inside the gap; upper bound with the factor (g_l+d_l)^{μ}.
4. Lemma 1: passage between the half-line and two-sided functional and the use of [NPVY], Theorem 1.4 and Corollary 2.3, as black boxes.
5. Lemma 6: the vanishing of the coefficient for θ_i = π−θ_l, i.e. a wave of angle θ_l does not open a gap at −x_l in first order.
6. Theorem 5 (a): the inequality 2(μ_*+2) > μ_*+2 and the choice s = 1/r.
7. Theorem 3, Step 0: normalization of the Szegő map and the sign of the rotated coefficients; Step 1 uses α_n ∈ (−1,1) only.

---

## 13. Proposed sheet text

```latex
\medskip\noindent\textbf{Theorem 5} (differences in $\ell^2$). \emph{Let $\mu_\pm$ be the multiplicities of $\pm2$ as zeros of $A$, and let
$J\in\mathcal J$ satisfy $\sum_n|p_{n+1}-p_n|^2+|q_{n+1}-q_n|^2<\infty$. Then
\[
\Lambda_A(J)<\infty\iff\sum_n|2(p_n-1)+q_n|^{\mu_++2}<\infty\ \text{ and }\ \sum_n|2(p_n-1)-q_n|^{\mu_-+2}<\infty .
\]
In particular, for $A=(4-x^2)^{2k}$ the condition is $dj\in\ell^{2k+2}$.}

\medskip\noindent\textbf{Theorem 6} (bounded variation modulo a period). \emph{Let $N\ge1$, $p_n\to1$, $q_n\to0$ and
$\sum_n|p_{n+N}-p_n|+|q_{n+N}-q_n|<\infty$. Let $J_k$ be the $N$-periodic matrix with the coefficients $p_j,q_j$, $kN<j\le(k+1)N$; let
$E_\pm(k)$ be the end-points of its spectrum, $(a_l(k),b_l(k))$ its gap near $x_l=2\cos\frac{\pi l}N$ (possibly empty),
$g_l=b_l-a_l$ and $d_l=\operatorname{dist}(x_l,[a_l,b_l])$, $1\le l\le N-1$. Let $\mu(x)$ be the multiplicity of $x$ as a zero of $A$. Then
$\Lambda_A(J)<\infty$ iff}
\[
\sum_k\Bigl(|E_+(k)-2|^{\mu(2)+2}+|E_-(k)+2|^{\mu(-2)+2}+\sum_{l=1}^{N-1}g_l(k)^2\bigl(g_l(k)+d_l(k)\bigr)^{\mu(x_l)}\Bigr)<\infty .
\]

\medskip\noindent\textbf{Theorem 7} (no exponent). \emph{Let $A$ vanish at all points $2\cos\frac{\pi l}N$, $0\le l\le N$. If the multiplicities are not
all equal, then for no $r$ is ``\textup{(r2)} and $dj\in\ell^r$'' equivalent to $\Lambda_A(J)<\infty$ for all $J\in\mathcal J$; an example is
$A=x^4(4-x^2)^2$. If they are all equal to $\mu$, then in the class of Theorem~6 the condition is $dj\in\ell^{\mu+2}$.}

\medskip\noindent\textbf{Theorem 8.} \emph{Let $A=x^4$, $q_n=0$ for all $n$ and $\sigma(J)=[-2,2]$. If \textup{(r2)} holds and $dj\in\ell^6$, then
$\Lambda_A(J)<\infty$.}

\emph{Idea.} For an $N$-periodic matrix the density of $H_A$ per period is
$N\bigl(\int F_A\,d\omega+\frac1\pi\int_{-2}^2\gamma(x)A(x)\sqrt{4-x^2}\,dx\bigr)$, where $\omega$ is the density of states, $\gamma$ the Lyapunov exponent and
$F_A(x)=|\int_{\pm2}^xA(t)\sqrt{t^2-4}\,dt|$ outside $[-2,2]$. Only the part of $[-2,2]$ in the gaps and the part of the spectrum outside $[-2,2]$ contribute. For
slowly varying coefficients $H_A$ is the sum of the local densities up to $O(\sum|p_{n+1}-p_n|^2+|q_{n+1}-q_n|^2)$; the terms of first order cancel because
$H_A$ is invariant under reflection. Theorem~8 follows from \cite[Theorem~9.1]{BSZ}.
```

*What remains* (new version): (i) the condition for interior zeros of multiplicity at least 4 for general J (for coefficients of bounded variation modulo a period: Theorem 6); (ii) zeros of multiplicity at least 4 at ±2 without the assumption on the differences; (iii) the case when A vanishes at all 2cos(πl/N) with the same multiplicity ≥ 4: is "(r2) and dj ∈ ℓ^{μ+2}" then the right condition for all J?

---

## Errata after the audit (22 December 2026, 00:29 PT)

The text above is the audited version (md5 2669600b730d0cdb0784d2b82c5e7e5b); only this section was added. No statement and no proof of Theorems 1–5 changes. The fixes are those of `audit_hostile_A.md`, Section 5. F1–F5 concern the proposed sheet text of Section 13 and remarks; they are applied on the sheet N149.

- **F1** (Section 13, "Idea"). The sentence "For slowly varying coefficients H_A is the sum of the local densities up to O(Σ|Dp|²+|Dq|²)" is wrong if the local densities are F_1(p_n,q_n) (see the remark after Lemma 4). Correct: the densities have to be taken at ((p_n+p_{n+1})/2, q_n), or symmetrized as in Lemma 4, ½[F_1(p_n,q_n)+F_1(p_{n+1},q_n)].
- **F2** (Section 13, Theorem 6). The description of the spectrum of J_k holds for all large k; the sum is over these k.
- **F3** (Section 13, "What remains", (iii)). The exceptional configuration A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0 of the sheet's Theorem 3 is settled (no exponent) by Theorem 5(a) for x_0 = 0 (N = 2) and for x_0 = ±1 (N = 3), unless the multiplicities at 0, ±2, respectively at ±1, ±2, are all equal. Not settled: equal multiplicities, and the other values of x_0.
- **F4** (credits). Corollary 1 for k = 1, both directions: S. Kupin, Proc. Amer. Math. Soc. 132 (2004), 1377–1383, Theorem 0.1. Corollary 1, sufficiency for all k: Kupin, C. R. Math. Acad. Sci. Paris 336 (2003), 611–614, and J. Funct. Anal. 227 (2005), Theorem 3 with Corollary 4; the additional condition there holds automatically when Dp ∈ ℓ². Theorem 1: counterpart of Lukic, Constr. Approx. 44 (2016), Theorem 1.1. Theorems 2 and 5(a): counterpart of Lukic, Constr. Approx. 38 (2013).
- **F5** (Section 13, Theorem 7, and Section 10). Read "for some N ≥ 1"; an example with N = 1 is A = (2−x)⁴(2+x)². The phrase "the exponent is the expected one" in Section 10 is right only for μ_+ = μ_-; in general there is one exponent for each edge.
- **F6** (Section 11, second item). For q = 0, σ(J) = [−2,2] and A = (4−x²)^{2k} Theorem 1 follows from Lukic (2016) only if (S−1)α ∈ ℓ², and this does not follow from Dp ∈ ℓ² (example: end of Section 4 of the audit).

*Remark.* In Theorem 3 the hypothesis on the spectrum can be deleted and the converse holds as well (`blind_reconstruction_A.md`, Theorem 3′). (Updated 22 December 2026, 02:17 PT: there are now two independent proofs, also without the restriction q = 0; recorded as Theorem 8 of the sheet, see `AUDIT.md`.)
