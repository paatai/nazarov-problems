Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N129: exact L² form of Turán's lemma for two intervals)

Object: `targets/turan-exact-l2/constructor_A.md`, md5 b6cad8c8328bf46e2d131c0fa269ee8d (as in `MAIN_READY.txt`).
Started 2:35 PM PT, Tuesday 29 December 2026.

**Status: FINAL.** First findings 3:35 PM PT, final version 4:42 PM PT, Tuesday 29 December 2026. (No `blind_reconstruction*` file was read.)

## 0. Verdict

**VALID WITH FIXES.** I tried to break every step and found no mathematical gap: Theorems 1, 2, 3, Corollary 4, Theorems 5, 6 and Corollary 7 are proved as stated. The fixes (Section 9) concern credit, wording and one sentence of the proposed sheet text; all are completely specified. The two substantial ones:

* Theorem 5 is **not new for N = n**: it is Theorem 1 of I. Dancs (1958), also E. Makai (1958), N. G. de Bruijn (1960). For N > n nothing was found.
* The inequality |f(0)| ≤ n‖f‖_{L²[0,1]} was also expected by S. Denisov (Proc. Amer. Math. Soc. 144 (2016), after Lemma 3.2); this source must be quoted beside Erdélyi and Zhang.

Theorems 1 and 3 answer the questions of Erdélyi, Denisov and Zhang exactly as they are stated, and the question "for two intervals" of N129. No earlier proof was found. N129 as a whole stays open for measurable sets.

## 1. Section 3 line by line

Every line was recomputed by hand. "OK" means: verified, with the reason.

**Section 0.** ∫_a^b P_k((2t−a−b)/(b−a))²dt = (b−a)/(2k+1), and the argument at t = 0 is −(b+a)/(b−a), P_k(−x)² = P_k(x)². So the formula for κ_n is right.

**3.1.** ∫h t^k = δ_{k0} (0 ≤ k < n) gives (3.1); ‖h‖² = h(0) = κ_n; (3.2): for t ∈ [a, b] ⊂ [0, ∞), e^{−t Im z} ≤ e^{−a Im z} if Im z ≥ 0 and ≤ e^{b|Im z|} always. OK.

**Half-plane condition.** On ℂ_+: Im v_j = −Im(s−λ_j)/|s−λ_j|² ≤ −Im s/|s−λ_j|² < 0 because Im λ_j ≤ 0 (this is where the sign hypothesis enters). On |s| > 3L: |sv_j − 1| ≤ L/(|s|−L) < ½, so Re(sv_j) > ½; for L = 0 the set is ℂ∖{0} and sv_j = 1. An open half-plane through 0 is convex, so it contains the simplex image, W_θ(s) ≠ 0, and m_θ(s) is jointly continuous on Δ × 𝒟. OK.

**Lemma 1.** (i) −Im W_θ = Σθ_jIm(s−λ_j)|v_j|² ≥ Im s Σθ_j|v_j|² ≥ Im s|W_θ|² (Cauchy–Schwarz with Σθ_j = 1). (ii) |sW_θ| > ½, |m_θ − s| = |s||1−sW_θ|/|sW_θ| < 2L|s|/(|s|−L) < 3L since x/(x−L) < 3/2 for x > 3L. OK.

**Lemma 2.** All points of the task were checked. (a) The simplex Σx_j = ϱ has dx-density ϱ^{n−1}/(n−1)!, so with the *probability* measure on Δ the case k = n reads Π v_j^{−1} = 𝔼[W^{−n}] with constant exactly 1 (test v_j = 1: 1 = 1). Fubini is allowed: Re W_θ ≥ min Re v_j > 0. (b) Σθ_jv_j − x = Σθ_j(v_j − x) is legitimate because Σθ_j = 1; the numbers v_j − x are in the right half-plane for |x| < min Re v_j. (The second condition |x| < min|W_θ| follows from the first.) (c) (W − x)^{−n} = Σ_l C(n−1+l, n−1)x^lW^{−n−l} converges uniformly in θ; the right side has the generating function Π(1−x/v_j)^{−1} = Σh_l(1/v)x^l. With l = k − n the binomial is C(k−1, n−1). (d) Both sides are homogeneous of degree −k for complex factors since k is an integer. Independent check: 𝔼[θ^α] = α!(n−1)!/(|α|+n−1)! gives 𝔼[(Σθ_jx_j)^m] = h_m(x)/C(m+n−1, n−1), so (3.3) is the same as

 (A1) 𝔼[(Σθ_jv_j)^{−k}] = Π_jv_j^{−1} · 𝔼[(Σθ_j/v_j)^{k−n}],

the classical transformation formula of Dirichlet averages (Carlson's R-function), here with all parameters equal to 1. OK.

**3.3.** h_{k−n} in n variables has C(k−1, n−1) monomials, each at most (|s|+L)^{k−n}; Σ|a_k|r^{k−n} < ∞ for every r because F is entire. So F_Λ is entire and F_Λ − 1 = ω·(entire). For fixed s ∈ 𝒟, {m_θ(s)} is compact, the power series of F converges uniformly on it, and the mean may be taken term by term. (3.4) is proved on all of 𝒟. OK.

**(3.5).** For fixed θ: F is bounded and continuous on the closed upper half-plane, hence the Poisson integral of its boundary values; Jensen for the probability measure P_z(t)dt; Im m_θ(s) ≥ Im s > 0. g = −1/(m_θ − t) is holomorphic on ℂ_+, Im g > 0, g = −1/s + O(|s|^{−2}) for fixed t and θ (no uniformity in t or θ is needed, because the result is the exact number π for every t and θ). Orientation: ∫_{−X}^{X}g(x+iy)dx + ∫_{arc}g ds = 0 and −∫_{arc}g = ∫_{arc}ds/s + O(1/X) → iπ. The half-disc lies in {Im s ≥ y > 0}, where g is holomorphic. Tonelli twice (positive integrands, joint measurability by continuity). So ∫|F(m_θ(x+iy))|²dx ≤ ∫|F|² for each θ, and the mean over θ by Jensen. OK.

**(3.6).** Fatou along y_k → 0+, F_Λ continuous. OK.

**3.5 (support).** Upper half-plane: |F_Λ| ≤ ‖h‖_1𝔼e^{−a Im m_θ} ≤ ‖h‖_1e^{−a Im s}: a ≥ 0 and Lemma 1(i) are used, and nothing else. Lower half-plane, |s| > 3L: |Im m_θ(s)| ≤ |Im s| + 3L, the second bound in (3.2) holds for all z, so it does not matter on which side of ℝ the point m_θ(s) lies. |s| ≤ 3L: compactness. G(s) = e^{−i(a+b)s/2}F_Λ(s) has |G| ≤ Ce^{(b−a)|Im s|/2} in both half-planes and G ∈ L²(ℝ): these are exactly the hypotheses of the Paley–Wiener theorem (entire, exponential type ≤ σ, square integrable on ℝ). OK.

**3.6.** (−i d/ds)^kF_Λ(λ) = ∫h_Λt^ke^{iλt}; F_Λ − 1 has a zero of order ≥ μ at λ; so the value is δ_{k0}, as is t^ke^{iλt} at 0. Multiplicities are treated correctly. *Best constant:* ((e^{iεt}−1)/(iε))^k → t^k. OK.

*Strictness.* W_θ(x) = Σθ_j/(x−λ_j) is not identically 0 on Δ (vertices), so its zero set in Δ is a null set; F is bounded on the closed upper half-plane, so bounded convergence gives F_Λ(x) = 𝔼F(m_θ(x)) for *every* x ∈ ℝ∖Λ; the exceptional set of θ depends on x, which is harmless. Boole's theorem needs distinct poles and positive weights: for almost every θ all θ_j > 0 and after combining equal λ_j the combined weights are positive. Hence ∫(𝔼|F∘m_θ|² − |F_Λ|²)dx = 2πκ − ∫|F_Λ|², and the integrand is the variance in θ. If it vanishes for almost every x, take one such x ∉ Λ: W_θ(x) runs through the nondegenerate interval [min, max] of the numbers 1/(x−λ_j) (they are not all equal), so F is constant on a set with a limit point, hence constant, contradiction to 0 ≠ F ∈ L²(ℝ). For p(0) = 0, p ≠ 0 the strict inequality is trivial. The argument is complete, also with (partly) equal frequencies. OK.

**A second proof of 3.3–3.5 (found by the auditor; no essential singularities, no Paley–Wiener).** By (A1), with F(z) = 1 + z^nΦ(z), Φ entire,

 (A2) F_Λ(s) = 1 + ω(s)·𝔼[Φ(s − Σθ_jλ_j)] for all s ∈ ℂ.

In the time domain (this is Remark 2 of the constructor): h_Λ = −Π_j(d/dt + iλ_j)[w(t)e(t)] on t > 0, e(t) = 𝔼[e^{−itΣθ_jλ_j}], w^{(n)} = δ_0 − h, w = 0 for t < 0. On (0, a) w = t^{n−1}/(n−1)!, we is the fundamental solution ψ_Λ and h_Λ = 0; for t > b w = 0. So supp h_Λ ⊂ [a, b] is visible directly, and only the norm bound needs (3.4). I checked (A2) and the formula for h_Λ numerically (Section 6), so the support statement and (3.8) have two independent proofs.

## 2. Section 4 line by line

**Definition of 𝒞.** For s ∈ ℂ_+ the set {m_θ(s)} is a compact subset of {Im z ≥ Im s}, ĥ is continuous there, so F_{Λ,h}(s) = 𝔼ĥ(m_θ(s)) is well defined and holomorphic (Morera and Fubini; the text does not say this, it is routine). ĥ ∈ H²(ℂ_+) is the Poisson integral of its L² boundary values, so the proof of (3.5) applies word for word and gives sup_y∫|F_{Λ,h}(x+iy)|²dx ≤ 2π‖h‖². By the Paley–Wiener theorem for H²(ℂ_+), F_{Λ,h} = (𝒞h)^, ‖𝒞h‖ ≤ ‖h‖; linearity is clear. OK.

**(i)** ĥ(z) = e^{iaz}k̂(z), e^{−ias}F_{Λ,h}(s) = 𝔼[e^{ia(m_θ(s)−s)}k̂(m_θ(s))], |e^{ia(m_θ−s)}| = e^{−a(Im m_θ − Im s)} ≤ 1 for a ≥ 0. So the left side is in H²(ℂ_+), that is supp 𝒞h ⊂ [a, ∞). OK.

**(ii)** ĥ = c + Σ_{k≥n}a_kz^k with c = ∫h; 3.3, 3.5 (with a = 0) and 3.6 use only: h ∈ L²(0, b), the vanishing of a_1, …, a_{n−1}, and 𝔼1 = 1. The function obtained from Paley–Wiener on [0, b] and 𝒞h have the same transform on ℂ_+, so they agree. OK.

**Duality.** |∫_0^b(𝒞h)p| ≤ ‖h‖‖p‖_{L²(0,b)}, so q exists in L²(0, b). For h orthogonal (bilinear pairing) to t, …, t^{n−1}: ∫h(q − p(0)) = 0. The annihilator of the annihilator of a finite dimensional space is the space, so q − p(0) ∈ span(t, …, t^{n−1}): q is a polynomial of degree ≤ n−1 with q(0) = p(0). (q is uniquely determined, because the pairing is on all of L²(0, b).) For h ∈ L²(a, b): |∫_a^bhq| = |∫_a^b(𝒞h)p| ≤ ‖h‖‖p‖_{L²(a,b)} by (i). One and the same q serves all a ∈ [0, b); it depends on b. OK.

**Weights.** ϱ(t) = ϱ(0+) + ν((0, t]) almost everywhere, 0 ≤ ϱ(0+) < ∞, ν ≥ 0 (possibly of infinite mass near b, then the right side may be +∞); Tonelli. OK.

**Closed form of 𝒞 and q (auditor, independent of the text).** (A1) holds for all integers k ≥ 1 (for 0 < k < n it is the same transformation formula), so for h ∈ L²(0, ∞)

 (A3) (𝒞h)(t) = Π_{j=1}^n(d/dt + iλ_j)[e(t)·(V^nh)(t)], V = ∫_0^t, e(t) = 𝔼[e^{−itΣθ_jλ_j}].

So 𝒞 is a causal (Volterra type) operator e(t)h(t) + ∫_0^tk(t, u)h(u)du. Causality is (i). If the moments of h ∈ L²(0, b) of order 1, …, n−1 vanish, then V^nh = c·t^{n−1}/(n−1)! for t > b and 𝒞h = 0 there: this is (ii). Integration by parts gives q explicitly:

 (A4) q(u) = Σ_{j=1}^n p_j(b)·Π_{i>j}(d/dt + iλ_i)[e(t)(t−u)^{n−1}/(n−1)!]_{t=b}, p_j = Π_{i<j}(−d/dt + iλ_i)p,

in particular q(b) = e(b)p(b), |e(b)| ≤ 1. I tested (A3) against the mean of ĥ(m_θ) (agreement 1e−30), the largest singular value of 𝒞 on L²(0, T) (always < 1, largest value 0.9999999), and (A4) in Theorem 2 (Section 6). So Theorem 2 has a second, explicit derivation in which only "‖𝒞‖ ≤ 1" is taken from the composition argument.

## 3. Section 5 line by line

**(1.1), Case 1** (t_0 ∈ I not an interior point of J; end points of J belong here, a = 0). Reflection: p(−t) has the frequencies −λ_j, the same B. H_Λ is translation invariant, e^{Bt} = e^{i(−iB)t}, so λ_j′ = λ_j − iB and Im λ_j′ = Im λ_j − B ≤ 0: the sign is right for Theorem 1 (growth to the right, J to the right of t_0). On [a, b] ⊂ [0, |I|] the factor e^{2Bt} ≤ e^{2B|I|}. a + |J| = b ≤ |I| gives (b+a)/(b−a) ≤ 2r − 1; P_k is increasing on [1, ∞), P_k(1) = 1. OK.

**Case 2** (t_0 interior in J = [c, d]). Theorem 1 with a = 0 on [t_0, d] and, reflected, on [c, t_0]; κ_n(0, l) = n²/l because P_k(1) = 1 and Σ_{k<n}(2k+1) = n². Adding the two inequalities multiplied by the lengths gives |J||p(t_0)|² ≤ n²e^{2B|J|}∫_J|p|², and n² ≤ Σ(2k+1)P_k(2r−1)², |J| ≤ |I|. OK. (No statement about the kernel at interior points better than n²/|J| is claimed. This is right: pointwise domination by the polynomial kernel is false inside J; my control run gives a ratio 1.295 for n = 3 and the centre of J.)

**(1.2).** The leading coefficient of P_k(2x−1) is C(2k, k), all zeros are in (0, 1), so 0 < P_k(2r−1) ≤ C(2k, k)r^k for r ≥ 1. c_{k+1}/c_k = (2k+1)(2k+3)/(2k+2)² < 1, c_1 = 12/16 = ¾. For n ≥ 2 and X ≥ 16: Σ_{k<n}c_kX^k ≤ X^{n−1}(c_1 + Σ_{i≥1}16^{−i}) = X^{n−1}(¾ + 1/15) = (49/60)X^{n−1}. Correct for all n ≥ 2 and r ≥ 1. Independent exact check: for n = 2, …, 25 the polynomial (49/60)(4r)^{2(n−1)} − Σ(2k+1)P_k(2r−1)² has only nonnegative coefficients in r − 1.

**A_n.** Upper bound: (1.2) with B = 0 and the definition of A_n in the sheet. Lower bound: T_{n−1}(2r−1)/r^{n−1} increases to 2^{2n−3} = ½4^{n−1}; T_{n−1} is a uniform limit on I of sums with n real distinct frequencies. So 4·2^{−1/(n−1)} ≤ A_n ≤ 4(49/60)^{1/(2(n−1))} < 4, sup A_n = lim A_n = 4. This is consistent with the known values A_2 = 2 and A_3 = 2√2 (both equal to the lower bound). OK.

**Corollary 4.** (a) I = J in (1.1); equality in κ_n(0, b) = n²/b for polynomials and t_0 an end point. OK. (b) Laplace's integral: |cosh η + sinh η cos φ| ≤ e^η; cosh η = 2r − 1 gives e^η = 2r − 1 + √((2r−1)²−1) = ρ(r). OK. (c) e^{μx} = e^{iλx} with λ = −iμ, Im λ = −Re μ ≤ 0; (b+a)/(b−a) = 2a + 1; cosh η = 1 + 2a ⇔ sinh(η/2) = √a, η = 2 arsinh √a ≤ 2√a. No restriction on a is used: (c) holds **for every a > 0**, and also for a = 0. OK.

*Remark (missing in the text).* Halász's paper (p. 259, read in the publisher's preview) asks whether the Chebyshev polynomials "also furnish the best possible constant in place of our 6". Corollary 4(c) answers this: the constant is 2, and the sharper form n e^{2(n−1)arsinh √a} is exact up to the factor 2n for every a > 0.

## 4. Section 6 line by line

* N ≥ n makes Σ_{k=m+1}^{m+N}|q(k)|² a norm on 𝒫_{n−1}; h exists, is real, Σh(k)² = κ. (u d/du)^iF(1) = Σh(k)k^i = δ_{i0}, i < n; the operators (u d/du)^i, i < n, at u = 1 span the same functionals as the derivatives of order < n. So F(u) = 1 + Σ_{k≥n}β_k(1−u)^k. OK.
* |z_j| ≥ 1, |u| < 1: |u/z_j| ≤ |u| < 1, also in the case |z_j| = 1. w ↦ 1/(1−w) maps the disc onto {Re > ½}, which is convex, so Re W_θ > ½, and |1 − 1/W| < 1 ⇔ |W−1| < |W| ⇔ Re W > ½. b_θ(0) = 0, so |b_θ(u)| ≤ |u| by Schwarz' lemma. (Numerically max|b_θ(u)|/|u| → 1 when all z_j coincide and |z_j| = 1.) OK.
* Lemma 2 applies with c = 1; F(b_θ(u)) = 1 + Σβ_kW_θ^{−k} is a finite sum. F_z is a polynomial of degree ≤ n + (m+N−n) = m + N and F_z(u) = 𝔼F(b_θ(u)) in the disc. OK.
* Littlewood: ∫|F(b_θ(ϱe^{iφ}))|²dφ ≤ ∫|F(ϱe^{iφ})|²dφ for ϱ < 1 (F holomorphic, b_θ(0) = 0); mean over θ, ϱ → 1: Σ|coefficients of F_z|² ≤ κ. OK.
* Lower order: |F(w)| ≤ C|w|^{m+1} on the disc gives |F_z(u)| ≤ C|u|^{m+1}, so the coefficients of u^0, …, u^m vanish. OK.
* F_z is a polynomial, hence defined at z_j also for |z_j| > 1, and F_z(z_j) = 1 since Π(1 − u/z_i) vanishes there. So Σh_z(k)S_k = S_0 and |S_0|² ≤ κΣ|S_k|². Equal z_j are allowed (fewer terms). OK.

*Wording.* "the value for z_1 = … = z_n = 1" is not literally true: for S_k = Σb_jz_j^k with all z_j = 1 the sequence is constant and the best constant is 1/N. κ is the value of the *confluent* problem (S_k replaced by q(k), q ∈ 𝒫_{n−1}), i.e. the limit z_j → 1. See fix F2. *Credit:* the case N = n is not new, see Section 7 and fix F1.

## 5. Section 7 line by line

**Lemma 3.** Homogeneity and monotonicity in T are clear from ϕ_n(δ, T) = δ/S_n(2T/δ − 1).
*Derivative.* f(d) = min_q J(q, d), J = ∫_{1−d}^1q², over the affine space q(0) = 1. ∂_dJ(q_d, d) = q_d(1−d)²; the other term is 2∫_{1−d}^1q_d·(dq_d/dd), and dq_d/dd is a polynomial vanishing at 0, to which q_d is orthogonal. So f′(d) = q_d(1−d)². Smoothness of q_d: linear system with invertible Gram matrix. OK. *The value.* q_d = K(·, 0)/K(0, 0); P_k takes the values (−1)^k at 1 − d and (−1)^kP_k(R) at 0, so q_d(1−d) = Σa_kP_k(R)/Σa_kP_k(R)² = c(R). OK.
*Symmetrised sum.* N′D − ND′ = Σ_{j,k}a_ja_kP_jP_k[ℓ_jP_k − 2ℓ_kP_k] (from P_j′P_k² = ℓ_jP_jP_k² and P_jP_kP_k′ = ℓ_kP_jP_k²); exchanging j and k and taking half the sum gives the bracket of the text. Interlacing: the i-th zero from the right of P_{k+1} is larger than that of P_k, and there is one more positive term, so ℓ_k ≤ ℓ_{k+1} on [1, ∞), and P_j ≤ P_k by integration from 1. For j ≤ k: ℓ_jP_k ≤ ℓ_kP_k and −2ℓ_jP_j ≤ 0, so the bracket is ≤ ℓ_k(P_j − P_k) ≤ 0. So c′ ≤ 0; R = 2/d − 1 decreases in d, c > 0, so f′ = c² is nondecreasing: f is convex. OK. *Independent exact check:* for n = 2, …, 25 all coefficients of N′D − ND′ as a polynomial in R − 1 are ≤ 0.
*Subadditivity.* ϕ_n(δ, T) = Tf(δ/T) and convexity with the weights T_i/(T_1+T_2). f(0+) = 0, so δ_i = 0 is allowed. OK.

**(a), x = 0.** The minimizer over 𝒫_{n−1} (complex) is unique because |E| > 0, hence real. ∫_E q r t dt = 0 for r ∈ 𝒫_{n−2}. If q had m ≤ n − 2 sign changes in (0, T), r = Π(t − s_i) has degree ≤ n − 2 and q·r·t has one sign on (0, T) and is ≠ 0 almost everywhere, contradiction. So q has at least n − 1 sign changes in (0, T); as deg q ≤ n − 1 these are all its zeros, **they are simple and lie in the open interval (0, T)**. (In other words: q is the orthogonal polynomial of degree n − 1 for the positive measure t1_E(t)dt, so its zeros are simple and even lie in the interior of the convex hull of E.) φ(t) = T − |E∩[t, T]| ≥ T − (T − t) = t, so **φ(z_i) ≥ z_i > 0**; φ is nondecreasing, 1-Lipschitz, φ′ = 1_E almost everywhere, φ(0) = T − δ, φ(T) = T: ∫_EG(φ(t))dt = ∫_{T−δ}^TG. |1 − φ(t)/φ(z_i)| ≤ |z_i − t|/φ(z_i) ≤ |1 − t/z_i|. OK, for every n ≥ 1.

**(c).** The components of [0, T] ∖ A (relatively open) have left end points in A because 0 ∈ A; |p| = 1 there by continuity. The special case is applied on [0, T′], T′ < T_i, where |p(y_i + t)| < 1 for 0 < t ≤ T′, then T′ ↑ T_i with continuity of ϕ_n. On E∩A: |E∩A| ≥ |E∩A|/n² = ϕ_n(|E∩A|, |E∩A|) ≥ ϕ_n(|E∩A|, |A|). *Infinitely many intervals:* the partial sums are ≥ ϕ_n(Σ_{i≤N}δ_i + |E∩A|, Σ_{i≤N}T_i + |A|), and ϕ_n is continuous on {0 ≤ δ ≤ T, T > 0}; the total lengths are δ and T. OK. *x inside:* p(x + ·) ∈ H_Λ, p(x − ·) ∈ H_{−Λ} (real frequencies: the hypothesis is symmetric), δ = δ′ + δ″, T = (T − x) + x, Lemma 3. x = T by reflection. p(x) = 0 is trivial. OK.

**(b).** p = cos yt + b sin yt after a unimodular factor; β = −cot(yz) has exactly one solution z ∈ (0, π/y); p_1(t) = sin(y(z − t))/sin(yz). p_1(0) = 1 and |p_1| ≤ |p| < 1 on (0, T] give p_1′(0) = −y cot(yz) ≤ 0, so 0 < yz ≤ π/2; |p_1(2z)| = 1 gives T < 2z. So |z − t| ≤ z on [0, T], and sin s/s decreasing on (0, π/2] gives |p_1(t)| ≥ |z − t|/z. Then (a) for the polynomial 1 − t/z. λ_1 = λ_2: |p| = |1 + bt| with complex b, and (a) is proved for complex polynomials. OK.

**(d).** Theorem 2 with b = T; layer cake; {ϱ > s} is an interval with right end T, so ∫_{ϱ>s}|q|² ≥ |q(0)|²ϕ_n(|{ϱ > s}|, T) holds by the definition of ϕ_n ((a) is not even needed); ∫_0^1|{ϱ > s}|ds = ∫ϱ = δ since ϱ ≤ 1; Jensen for the convex function ϕ_n(·, T) on [0, T] with the value 0 at 0. OK.

**Corollary 7.** One side of x has density ≥ |E|/|I| (else the sum would be < |E|). If E meets A on this side, sup_E|p| ≥ max_I|p| and 2|I|/|E| − 1 ≥ 1. Otherwise |E ∩ side| = Σδ_i ≥ (|E|/|I|)ΣT_i with at least one component, so δ_i/T_i ≥ |E|/|I| for some i. (b) gives |p(y_i + t)| ≥ |1 − t/z| on [0, T_i) with z independent of T′. Remez for degree 1. Sharpness: P linear, E the far end. |I|/|E| → ∞ gives A_2^{meas} ≥ 2; ≤ 2 because 2ρ − 1 < 2ρ. OK. *Wording:* for a double frequency one has |p(y_i+t)| = |1 + bt| ≥ |1 + t Re b| with Re b < 0, z = −1/Re b; one line should say so (fix F3).

**The unproved remarks in "What is missing"** are not used. I checked two of them: item 1 (formula on a gap) follows from (A3), because e(t)t^{n−1} is annihilated by Π(d/dt + iλ_j); item 5 (rank inequality) is correct: the block operator has kernel p(x + (a_i+s) − (a_j+t)), rank ≤ n, the off-diagonal part has norm ≤ (r−1)wA, and Weyl's inequality for singular values gives r·#{σ(B) > (r−1)wA} ≤ n.

## 6. Independent numerical tests

Own programs in `audit_code_A/` (outputs `*_output.txt`); closed-form Gram matrices in ball arithmetic with 60–320 digits unless stated otherwise; nothing is taken from `code_A/`. (I also reran `code_A/check_theorem.py`: it reproduces ratios ≤ 1.)

| program | tested | result |
|---|---|---|
| `t1_gram.py` | Theorem 1: K_Λ(0,0)/κ_n(a, b). 4000 random lists (n ≤ 15, multiplicities ≤ 3; real, Im λ ≤ 0, purely imaginary; a = 0 and a > 0) | always ≤ 1 (equality for a single real frequency of any multiplicity) |
| | near-collisions, gaps 1e−3, 1e−6, 1e−12, n ≤ 6 | 1 − ratio > 0 in every case (down to 1e−29) |
| | hill climbing over Λ with spread(Λ)·(b−a) ≥ 1, n = 2, …, 5, a = 0, 0.05, 1 | the largest values found are < 1 and lie on (for some complex runs: near) the boundary spread = 1, with two frequencies ±½ and the others in the middle; no interior maximum |
| | controls: Im λ > 0; point inside J | 1.92 and 1.295: both hypotheses are needed |
| `t2_identity34.py` | (3.4) on both parts of 𝒟 (n = 2, 3, 4; real, complex, double frequencies), (A2), h_Λ from Remark 2 | series = simplex mean up to the quadrature error (≤ 2e−31 for n = 2, 3; ≤ 6e−15 for n = 4 with 14 nodes per direction), (A2) 4e−33, ∫h_Λe^{iλt} = 1 up to 4e−44, transform of h_Λ = F_Λ in both half-planes up to 2e−33, ‖h_Λ‖² ≤ κ in all 40 cases |
| `t6_contraction.py` | (A3) against 𝔼ĥ(m_θ) for general h; largest singular value of 𝒞 on L²(0, T), polynomials of degree ≤ 16, n = 2, 3, 4, 120 lists Λ | 7e−31; always < 1 (up to 0.99999993) |
| `t3_theorem2.py` | Theorem 2 with the explicit q (A4): 800 random p, n = 2, …, 5 (generic, extremal, with a zero of order n − 1 at b), 40 values of a up to b − 10^{−5}b | q(0) = p(0); max_a ∫_a^b|q|²/∫_a^b|p|² < 1 in every case |
| | the same without a formula: conic feasibility over a grid of 28 values of a, n = 2, 3, 150 random p | feasible. One value, 1.00005, was returned by the double precision solver; `t3b_recheck.py` solves this instance in ball arithmetic: 0.9999972 |
| `t4_powersums.py` | Theorem 5: 3000 cases, |z_j| = 1 and |z_j| ≥ 1, N = n and N > n, m ≤ 8; F_z of Section 6 | ratios ≤ 1 (= 1 for a single multiple z on the circle); F_z has only the powers m+1, …, m+N, F_z(z_j) = 1, |b_θ(u)| ≤ |u|, Σ|h_z|² ≤ κ |
| `t8_denisov_m_minus_1.py` | m = −1, Denisov's problem (7) | ratio < 1 for N > n; closed form of the supremum confirmed |
| `t7_theorem3.py` | (1.1) for every t_0 of a grid of I, frequencies on both sides of ℝ (1500 cases, n ≤ 6); (1.2), Corollary 4 | max ratio 0.99996 (real), 0.991 (complex); (1.2) and 4(b), 4(c) hold |
| `t5_measurable.py` | Lemma 3 and (1.2), exact certificates n ≤ 25; (X) for polynomials with E a union of ≤ 5 intervals, x = 0, inside, 1 (3000, exact rationals); (X) for n = 2 with adversarial E; Theorem 6(d), 3000 weights; Corollary 7 | all inequalities hold; largest ratios 1 (E one interval at the far end), 0.99984, 0.995, 0.986 |

*Not a claim of the text, tested in addition:* `t9_open_X.py` tries to refute the open statement (X) for n = 3 and 4 (x = 0, real frequencies, E optimised by the alternating step, Λ by local search, 120 restarts each for spread(Λ)T ≥ 0.3, 3 (n = 3) and ≥ 0.6, 4 (n = 4), densities 0.1–0.95, double precision). No ratio above 1. The largest values (0.9993, 0.939, 0.9984, 0.942) occur at the smallest admitted spread with E = [T − δ, T]. This agrees with Section 7 of the text; it is evidence only.

So the numerics confirm every claim, and the two controls show that the hypotheses "Im λ_j ≤ 0" and "a ≥ 0" cannot be dropped.

## 7. Literature

**7.1 Quotations of Section 9 (checked in the sources), and the questions that Theorem 1 answers.**
* T. Erdélyi, *Inequalities for exponential sums*, arXiv:1602.02315v1, Section 1, and the author's version of 8 November 2016. Text after (1.7) in both: "This inequality is sharp. We suspect that the above inequality holds for all f ∈ 𝒯_n or perhaps for all f ∈ ℰ_n^+ at least with n replaced by (1 + ε_n)n, where ε_n tends to 0 as n tends to ∞." In the published Russian text (Mat. Sb. 208 (2017), no. 3, DOI 10.4213/sm8670) the sentence is called a conjecture: «Наша гипотеза состоит в том, что такое неравенство будет верным для всех функций f ∈ 𝒯_n или, возможно, для всех f ∈ ℰ_n^+, по крайней мере с заменой n на (1 + ε_n)n». The other numbers (Halász n⁵; Kós 2n, (1.2); Denisov πn/2, (1.5); lower bound n) are quoted correctly. **Answered by Theorem 1:** f(t) = Σa_je^{λ_jt}, Re λ_j ≥ 0, is Σa_je^{iμ_jt} with Im μ_j = −Re λ_j ≤ 0, and κ_n(0, 1) = n². So |f(0)| ≤ n‖f‖_{L²[0,1]} on all of ℰ_n^+, without ε_n; n is best possible (Erdélyi's lower bound). (Detail: Kós' abstract gives Halász' n⁵ with the L¹ norm, Erdélyi with the sup norm.)
* R. Zhang, arXiv:2607.10501v2, end of Section 1.2.4: "For the observed norm on [−1, 1], the sharp comparison remains open in general. … A natural question is whether equality holds. This would identify the exact finite-interval extrapolation constant and show that it is approached by coalescing frequencies." Correctly quoted, also (18) and Theorem 1.1 of v2. **Answered by Theorem 1** with [a, b] = [x−1, x+1]: equality for all k and x ≥ 1; by the strictness statement the supremum is not attained for k ≥ 2. No version later than v2 was found.
* **S. Denisov, a third source that the text does not have** (fix F1b). *On the size of the polynomials orthonormal on the unit circle with respect to a measure which is a sum of the Lebesgue measure and p point masses*, Proc. Amer. Math. Soc. 144 (2016), no. 3, 1029–1039, DOI 10.1090/proc/12976 (read in full, author's version). Lemma 3.2: |T(0)| ≤ (πp/2)‖T‖_{L²[0,1]} for T = Σ_{j≤p}x_je^{iλ_jx}, λ_j real. Directly after it: "We believe that the duality argument can be used to replace π/2 by the optimal constant 1 after the analysis of orthogonal polynomials for measures with Fisher-Hartwig singularities." So the inequality |f(0)| ≤ n‖f‖ was already expected by Denisov; **Theorem 1 proves it** (for every p, by another method). His auxiliary problem (7), E_{n,p} = min{‖Q‖_{L²(𝕋)} : Q(z_l) = 1, l ≤ p, deg Q ≤ n}, |z_l| = 1, with the bound (8), "our construction does not guarantee that this estimate is sharp", is the case m = −1, N = n + 1 of the problem of Theorem 5. The proof in Section 6 works verbatim for m = −1 (the condition on the lower order is then empty) and gives the exact supremum over distinct z_l: sup E² = 2πΣ_{k<p}(2k+1)(n!)²/((n−k)!(n+k+1)!) (checked numerically, Section 6).

**7.2 An earlier result that the text misses (needed: fix F1).** For **N = n** Theorem 5 is classical.
* I. Dancs, *On an extremal problem*, Acta Math. Acad. Sci. Hungar. 9 (1958), 309–313, **Theorem 1** (p. 309, read): let |z_j| = 1, f(z) = Π(1 − z_jz), s_m the m-th partial sum of 1/f. Then ∫_{|z|=1}|1 − f s_m|²|dz| is maximal only for z_1 = … = z_n, with the value 2πΣ_{ν=m+1}^{m+n}{Σ_j(−1)^jC(m+n−j−1, n−1)C(n, ν−m+j)}². Since 1 − f s_m = Σ_{ν=m+1}^{m+n}a_νz^ν equals 1 at the zeros of f, (a_ν) is the only representing vector for N = n, and sup|S_0|²/Σ|S_ν|² = Σ|a_ν|². So, by duality, this *is* Theorem 5 for N = n, |z_j| = 1. (Checked exactly: Dancs' value = κ for n ≤ 7, m ≤ 7.) The same extremal problem, for all |z_j| ≥ 1 (there |u_i| ≤ 1, u_i = 1/z_i up to sign), is the subject of E. Makai, *On a maximum problem*, ibid. 9 (1958), 105–110 (pp. 105–106 read; Dancs: "This case was also solved by E. Makai").
* N. G. de Bruijn, *On Turán's first main theorem*, ibid. 11 (1960), 213–216, Section 3 ("Theorem of E. Makai", p. 214, read): each a_ν is, up to sign, a polynomial with nonnegative coefficients in the numbers −1/z_j. So for all |z_j| ≥ 1 each |a_ν| is largest at coinciding points; this gives N = n in full.
* For N > n the coefficientwise argument fails (n = 2, m = 0, N = 3, z = ±1: the minimal vector is (0, 1, 0), at coinciding points (4/3, 1/3, −2/3)), and I found only bounds that are not sharp (Denisov (8) for m = −1, Kós, Halász, Gonek). So for N > n Theorem 5 is new as far as I can tell, and Theorem 1, which is the limit N → ∞ with n fixed, does not follow from the results of 1958–60.

**7.3 Other related results found.** Integral versions of Turán's lemma, L² norm on both sides, with the base 2e: Turán, Tijdeman; quoted in D. S. Mitrinović, J. E. Pečarić, A. M. Fink, *Classical and New Inequalities in Analysis* (1993), Ch. XXIV, (4.2), (4.3), p. 652 (read). Not exact. S. M. Gonek, Michigan Math. J. 28 (1981), 83–87, and Halász: long ranges K ≥ n for the maximum, not exact. H. L. Montgomery's survey of 2000 (p. 282; in *Ten Lectures* it is p. 89, Lemma 1, not accessible to me): (2e/L)^{N−1} on arcs, no remark on the best constant there. W. Lawton, J. Number Theory 16 (1983), 356–362, and E. Dobrowolski, Canad. Math. Bull. 60 (2017), 484–489 (not read again; described in `catalog/recheck/sweep_2026_12_29_older/notes_A.md`): sublevel sets for integer frequencies, measured against the largest coefficient; no sharp constant for intervals. G. Kós 2008: pages 219–220 read; the discrete inequality there cannot be exact, because Riemann sums would then give n instead of his 2n. T. Erdélyi, C. Musco, C. Musco, arXiv:2006.07340 (2020): use πn/2-type bounds, no exact constant. V. Yu. Protasov, arXiv:2209.12250 (2022): for *real* exponents coinciding exponents are extremal (Chebyshev systems); the comparison for *complex* exponents (Markov–Bernstein inequality, sup norm, half-line) is left open as Conjecture 1. This is a neighbouring question, not settled by the L² method, and it shows that no comparison theorem for complex exponents was known to its author in 2022.

**7.4 The tool.** Lemma 2 is the "Euler transformation" of Carlson's R-function with b = (1, …, 1): B. C. Carlson, *Lauricella's hypergeometric function F_D*, J. Math. Anal. Appl. 7 (1963), 452–470, formula (7.3); for 0 < k < n it can be read off DLMF (19.16.9). No use of it for exponential sums was found.

**7.5 Searches without a hit** (29 December 2026). arXiv: exponential sums with Nikolskii / Christoffel / Legendre / sharp / real frequencies; Fourier-sparse signals; exponential polynomials with Remez / sharp constant / reproducing kernel; sums of exponentials with extrapolation; Turán with power sums. All citing works (OpenAlex) of Erdélyi 2017, Kós 2008, Denisov 2016, Erdélyi–Musco–Musco 2020, Dancs 1958, Makai 1958, Halász 1983. Russian: лемма Турана, точная константа, экспоненциальные суммы. Web: Turán's lemma with the constant 4; Christoffel functions of exponential sums; minimum energy control and Gramians (Theorem 1 with a = 0 says that det G_T/T^{n²} is nonincreasing for the Gramian of a single input system with imaginary spectrum); measure contraction of linear-quadratic problems; compositions with Nevanlinna functions and moment problems. Verdict: Theorems 1, 2, 3, Corollary 4, Theorem 5 for N > n: **not found, new as far as I can tell.**

## 8. What the theorem answers

The sheet quotes one parenthesis of Nazarov (1992, p. 119): the exact value of the constant A in (∗) "is unknown even for two intervals". For **two intervals** the question is answered: the least absolute constant A for which sup_I|p| ≤ (A|I|/|J|)^{n−1}e^{|I|max|Im λ_j|}sup_J|p| holds for all n, all complex frequencies and all J ⊂ I is A = 4 (Theorem 3; for each n ≥ 2 the inequality with 4 is even strict, with the factor (49/60)^{1/2}); in the notation of the sheet A_∞ = sup_nA_n = 4. This is the part that the source names as unknown "even" in the simplest case. **Not answered:** the same constant for measurable sets E of positive measure, which is what (∗) is about in the source (known: 4 ≤ liminf A_n^{meas}, A_n^{meas} ≤ 316, and now A_2^{meas} = 2), and, in the precise restatement of the sheet, the exact value of A_n for a fixed n ≥ 4 (A_2 = 2, A_3 = 2√2 are known). So N129 should be recorded as "solved for two intervals, open for measurable sets", not as solved. The text of the constructor says this correctly (Section 8).

## 9. List of fixes

None of the fixes concerns a gap in the proof of a theorem. F1 is necessary (credit and novelty claims); F4 is a real but trivial gap in the *proposed sheet text* only; the others are wording.

**F1 (credit; necessary before the text or the sheet is used).**
(a) Theorem 5 is not new for N = n. After its statement add: "For N = n this is classical: E. Makai [Acta Math. Acad. Sci. Hungar. 9 (1958), 105–110] and I. Dancs [ibid., 309–313, Theorem 1, for |z_j| = 1]; there every coefficient of the representing vector is largest at coinciding points (Makai's theorem, see N. G. de Bruijn, ibid. 11 (1960), 213–216, Section 3)." In the verdicts of Section 9 replace "Theorem 5: NEW AS FAR AS WE CAN TELL" by "Theorem 5: KNOWN for N = n, NEW AS FAR AS WE CAN TELL for N > n".
(b) In Section 9 and in the paragraph *Novelty* of Section 11 add: "S. Denisov [Proc. Amer. Math. Soc. 144 (2016), 1029–1039, after Lemma 3.2] believed that π/2 in |T(0)| ≤ (πp/2)‖T‖_{L²[0,1]} can be replaced by the optimal constant 1; Theorem 1 proves this." In the same paragraph complete the quotation of Erdélyi: "at least with n replaced by (1 + ε_n)n" (in the published Russian version he calls it his conjecture). Bibliography: `\bibitem{Den} S.~A.~Denisov, \emph{On the size of the polynomials orthonormal on the unit circle with respect to a measure which is a sum of the Lebesgue measure and $p$ point masses}, Proc. Amer. Math. Soc. \textbf{144} (2016), no.~3, 1029--1039, DOI 10.1090/proc/12976.` and `\bibitem{Mak58} E.~Makai, \emph{On a maximum problem}, Acta Math. Acad. Sci. Hungar. \textbf{9} (1958), no.~1--2, 105--110, DOI 10.1007/BF02023867.` (Dancs and de Bruijn are already on the sheet.)

**F2 (wording, Theorem 5).** Replace "the value for z_1 = … = z_n = 1" by "the value of the confluent case, in which S_k is replaced by q(k), q ∈ 𝒫_{n−1} (the limit z_1, …, z_n → 1)".

**F3 (wording, proof of Corollary 7).** After "|p(y_i + t)| ≥ |1 − t/z| there" add: "(if λ_1 = λ_2, then |p(y_i + t)| = |1 + bt| ≥ |1 + t Re b| with Re b < 0, and z = −1/Re b)".

**F4 (Section 11, last sentence of "Proof in brief").** "The second inequality follows from (2k+1)C(2k,k)² ≤ 16^k" is not sufficient: it gives only Σ_{k<n}(16r²)^k, which is larger than (4r)^{2(n−1)}. Replace it by: "The second inequality follows from P_k(2r−1) ≤ C(2k,k)r^k, (2k+1)C(2k,k)² ≤ ¾·16^k for k ≥ 1, and 16r² ≥ 16: for n ≥ 2 the sum is at most (¾ + 1/15)(4r)^{2(n−1)}." (Section 5 itself is complete.)

**F5 (wording, Sections 8 and 11, open part).** "for finite n ≥ 3 (A_3 = 2√2 is known)" and "for each finite n" should read "for n ≥ 4 (A_2 = 2 and A_3 = 2√2 are known)".

**F6 (optional).** Section 4: say that F_{Λ,h} is holomorphic in ℂ_+ (Morera and Fubini). Section 6: the proof gives Theorem 5 for all integers m ≥ −1. Section 8: Corollary 4(c) answers Halász's question of 1983 (p. 259) about the constant 6. Section 9: Lemma 2 is the Euler transformation of Carlson's R-function; mention Turán's and Tijdeman's integral versions. Section 3: formula (A2) of this report could be added as a remark, because it makes the entire continuation and the support of h_Λ visible without the Paley–Wiener theorem.
