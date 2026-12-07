# Paper audit 2 — `paper/turan-small-sets/`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 1ca155a086b8b8ccdf7ae7f6fb57aa3c (1028 lines), `main.pdf` md5 82d1ed2414f1cb2ed4d29d997976fd1b (22 pp.).

Scope (as assigned): (1) independent re-derivation of Theorem D with Lemmas 8.4, 8.5, of Lemma 2.5(v) and Corollary 2.6,
and of the induction of Theorem C with the freezing lemma; (2) blind checks of Lemma 6.4, Proposition 6.5 / Remark 6.6,
Proposition 8.1, Corollary 8.2, Example 8.3, Proposition 8.7; (3) openness, novelty, credit, conditional labelling;
(4) references; (5) build, metadata, writing rule, numerics. Scratch work in `/tmp/tss_audit2_6801/` (and the numerics
copy in `/tmp/audit2/code/`); at most 2 cores. No git write command was run.

## Summary
The paper is in good shape. Every result in my scope is correct, and every constant I checked holds. I re-derived all the
statements beyond the verified list *blind*, before reading the paper's proofs (Section 2), and all of them hold. Several
hold with room to spare: Proposition 6.5 even holds with 7.2 in place of 14.4, Proposition 8.7 with sqrt(1.28 n C_2) in
place of sqrt(2.5 n C_2), and Lemma 6.4's thresholds close at 0.87 sqrt x <= sqrt x. The paper's proofs agree with mine or
take equally valid routes. Lemma 2.5(v), Corollary 2.6, Lemmas 8.4, 8.5, Theorem D, Lemma 7.1, Lemma 7.2 and the induction
of Theorem C all check out line by line. Rerunning `code/constants.py` gives output byte-identical to `constants.txt`
(33/33 certified), and each certified constant agrees with my own hand computation. The rerun of `code/worst_case.py`
reproduces `worst_case.txt` (see Section 5 for the extent), and Table 1 and every number in Section 10 match it.
The build is clean: three passes with no warnings. With the build date pinned (`SOURCE_DATE_EPOCH`), the rebuild is
**bit-identical** to the committed PDF (md5 82d1ed24…). The metadata and the closing line are as required, and no other
company, lab or agent is mentioned. Q6 is stated as open throughout, the conditional results are clearly labelled, and
the credit given is adequate. I checked the cited statements of Montgomery–Vaughan (Theorem 2, Corollary 2),
Erdélyi (Theorem 2.1.3 / arXiv Theorem 2.3), Denisov (π/2), Zhang (Theorem 1.1) and Friedland ("no sharpness is claimed")
against the sources. They are cited correctly.

I found two small defects, both in Section 7, and neither affects any result:
- Two auxiliary sentences in the proof of Theorem C (lines 640–641) are false as worded when an earlier cluster overlaps
  a later one. The proof only uses them where they are true.
- Remark 7.3(a) misstates the product formula for C_m.

## FINAL VERDICT
**PASS WITH MINOR REVISIONS.** The two required changes, R1 and R2 below, are wording corrections, fully specified.

## 1. Mathematics: Lemma 2.5(v), Corollary 2.6, Theorem D, Theorem C induction

### 1.1 Lemma 2.5(v) (lines 258–261, proof 286–297): VALID
* Along S = {x + i y_0 : |x| <= eta} (zero-free, all but countably many y_0), I checked each argument change:
  - The factor e^{beta z} contributes Im(2 eta beta) = 2 eta Im beta.
  - Each factor z - z_j of Q contributes less than pi in absolute value, because the segment does not pass through z_j.
  - R contributes at most the integral of |R'/R|, which by (iii) with W' = eta is at most
    Sigma_W (eta^2 + 2 eta |y_0|)/(1 - eta/W), since the integral of |x + i y_0| over |x| <= eta is at most eta^2 + 2 eta |y_0|.
* The claim |Delta arg p| <= 2 pi m + 2 Lambda eta. I re-derived U(x) = Im(conj(xi) p(x + i y_0)) term by term. Because
  lambda_1 = 0, the frequencies are among the 2n'-1 numbers ±lambda_k and the spread is at most 2Lambda. This is where the
  hypothesis "smallest frequency 0" is genuinely used. Also U(-eta) = 0.
  - If U is identically 0, the argument is constant.
  - Otherwise U has at least two active frequencies, since a one-term sum has no zeros. Lemma 2.4(a) on |Re z| <= eta then
    gives at most 2(n'-1) + 2Lambda eta/pi zeros in [-eta, eta], one of which is -eta. So there are at most that many
    closed subintervals. On each, p stays in a closed half-plane minus 0, so its argument changes by at most pi.
* Adding the contributions and letting y_0 -> 0 (beta does not depend on y_0, and admissible y_0 are dense) gives (v)
  exactly.
* Parts (i)–(iv), which (v) and Corollary 2.6 use, were also re-checked: the Stieltjes integration by parts in (ii), the
  identity R'/R = sum z/(z_j(z - z_j)) and |z - z_j| >= (1 - W'/W)|Re z_j| in (iii), and the vertical-segment argument
  with eta -> 0 and the choice y^2 = pi(m+N)/Sigma_W in (iv).

### 1.2 Corollary 2.6 (lines 300–315): VALID
* With W = 1:
  - N <= m + Lambda/pi and Sigma_1 <= m + 2Lambda/pi.
  - (iii) with W' = 1/2 gives |R'/R| <= 2|z| Sigma_1 <= Sigma_1.
  - (iv) together with sqrt(ab) <= (ta + b/t)/2 at t = pi^{-1/2} gives |Re beta| <= (3 sqrt(pi)/2) m + (3/(2 sqrt(pi))) Lambda.
  - (v) with eta = 1/2 gives |Im beta| <= Lambda + pi(2m + N) + Sigma_1/2 <= (3pi + 1/2) m + (2 + 1/pi) Lambda.
* Coefficients, by hand:
  - 3 sqrt(pi)/2 + 3pi + 3/2 = 13.58346 < 13.584 and 3/(2 sqrt(pi)) + 2 + 3/pi = 3.80121 < 3.802.
  - For the real part: 3.65868 < 3.659 and 1.48290 < 1.483.
  - These agree with the interval enclosures in `constants.txt`. Hence K(m, Lambda) = 13.6m + 3.81Lambda and
    |Re G'/G| <= 3.66m + 1.49Lambda.

### 1.3 Lemma 8.4 (lines 730–738): VALID, including the term Lambda_0 in M_0
* First part (Nikolskii constant C_2): if F = {|f| <= lambda sup|f|} with lambda = (2A_N)^{-(s_0-1)} had |F| > 1/2,
  Lemma 2.2 would give sup|f| < sup|f|. Hence ∫|f|^2 >= lambda^2 sup^2/2 = sup^2/C_2.
* Second part (Markov-type constant M_0): Corollary 2.6 is applied to e^{-i lambda_1 t} f with m = s_0 - 1 at centre 1/2.
  Then g = e^{i lambda_1 t} G(t - 1/2):
  - |g'/g| <= lambda_1 + K <= Lambda_0 + K_0. This is the source of the term +Lambda_0, which is needed because
    lambda_1 can be as large as Lambda_0.
  - |Re g'/g| <= K_0, so |g(t)| <= e^{K_0}|g(t_1)| on I, which has length 1.
  - Markov on I gives |Q'| <= 2(deg Q)^2 sup|Q| <= 2N_0^2 sup|Q|. Since N_0 need not be an integer, (deg Q)^2 <= N_0^2
    is the right reading.
  - Hence |f'| <= (K_0 + Lambda_0)|f| + 2N_0^2 e^{K_0}|f(t_1)| <= M_0 sup|f|.

### 1.4 Lemma 8.5 (lines 740–753): VALID with c_4 = 2 C_2 M_0
* psi(t) = (e^{i(j-l)Dt} - e^{i(j-l)Da})/(i(j-l)D) is an antiderivative vanishing at both ends of the period, so a
  single integration by parts has no boundary term.
* The four bilinear forms are each bounded by pi ||h'|| ||h||, using Lemma 2.9(a) with integer indices. I checked
  Lemma 2.9(a) itself: phi(theta) = i(pi - theta) has hat-phi(l) = 1/l.
* The total, 4pi/D = 2T, is correct. In the proof of Theorem D, ||h'|| ||h|| <= M_0 sum_j sup|h_j|^2 <= M_0 C_2 H,
  so the error is at most 2 T M_0 C_2 H = c_4 T H.

### 1.5 Theorem D (statement lines 157–163, proof 755–777): VALID
* Case D < D_*:
  - Lambda(P) <= (m-1)D_* + Lambda_0 <= K_A (n-1).
  - u <= max{sqrt x, (K_A x)^{1/3}} <= 1/2, because x <= 1/(8K_A) and sqrt x <= 1/(4C_2) <= 1/8.
  - sqrt x <= x^{1/6} <= (2pi(kappa+1) sqrt x)^{1/3}, so 7.2u <= b_9(x).
* Case D >= D_*:
  - T <= T_* <= 1/4, and there are fewer than sqrt x / T bad periods, so |I \ G| <= sqrt x + T.
  - Lemma 8.5 on each good period gives ∫_G |P|^2 >= H(1 - C_2(sqrt x + T) - c_4 T) >= H/2, since C_2 sqrt x <= 1/4 and
    (C_2 + c_4) T_* <= 1/4.
  - On a good period, the rescaled spread is at most 2pi(m-1) + Lambda_0 T <= 2pi(kappa+1)(n-1), using Lambda_0 T_* <= 2pi.
  - With relative exceptional measure <= sqrt x, Theorem A applies with u = (2pi(kappa+1) sqrt x)^{1/3}. This dominates
    x^{1/4}, and u <= 1/2 is exactly x <= 1/(256 pi^2 (kappa+1)^2).
  - Then H <= 2 e^{14.4u(n-1)} m_S^2, and Cauchy–Schwarz gives sup|P| <= sqrt(m C_2 H).
* Constants: b_9 <= c x^{1/6} with c = 7.2 max{(2pi(kappa+1))^{1/3}, K_A^{1/3}}, and C = C_2 >= 1.
* Remark 8.6(a) is correct: C_2, M_0, D_* and 1/x_9 are e^{O(s_0 + Lambda_0)} for fixed kappa, and
  eps_n = (1/2) log n + O(1).
* Remark 8.6(b) is true (a larger c_4 only shrinks T_*), but it is a leftover; see O5.

### 1.6 Lemma 7.1 (lines 593–603) and Lemma 7.2, relative freezing (lines 605–630): VALID
* Lemma 7.1:
  - Im(Q'/Q) has L^1 norm <= pi N.
  - Re(Q'/Q) = pi H mu, where mu is the sum of the Poisson measures and point masses, with total mass N. The sign
    convention is correct: (s-a)/((s-a)^2 + b^2) = pi H[P_{|b|}(· - a)], and H delta_a = 1/(pi(s-a)).
  - Kolmogorov–Loomis then gives |Z| <= 2pi(1 + C_H) N / K.
  - The component count holds: Phi = |Q'|^2 - K^2|Q|^2 has degree 2N and a negative leading coefficient, and each
    component of {Phi >= 0} carries at least two zeros counted with multiplicity.
* Lemma 7.2:
  - K' >= eps_0/(2T_w) follows from gamma >= 8 pi K_0/eps_0.
  - ∫_0^{1-T_w} e_t dt <= |E| (Fubini), so {e_t > 1/2} has measure <= 2x.
  - {t : C_t meets Z_g} = Z_g - [0, T_w] has measure <= |Z_g| + N_g T_w.
  - Adding the end piece and using sum N_g <= n + (1/pi) sum sigma_g gives the stated bound.
  - On G, |(log h_g)'| <= K_0 + K' = eps_0/T_w on C_t, because G_g is zero-free on |Re z| <= 1 and Q_g has no zeros
    on C_t - 1/2.
  - |e^w - 1| <= e^{eps_0} - 1 <= (4/3) eps_0, since eps_0 <= 1/4 and e^{1/4} < 4/3.
  - Ingham on [0, T_w] (length 4pi/gamma) and Turán–Nazarov with |F_t| >= T_w/2 give
    S_t <= (Gamma_k/2) m_S + S_t/3, hence S_t <= (3/4) Gamma_k m_S.

### 1.7 Theorem C, induction and use of the freezing lemma (lines 634–675): VALID; wording issues R1, R2
* Base case m = 1: Theorem A with x <= 1/8 and kappa <= 1.
* Pigeonhole: there are at most m-1 numbers d_c and m scale intervals [n s_i, n s_{i+1}).
* Grouping and spreads:
  - Groups start at c_1 = 1 or after a gap d_{c_1 - 1} >= n s_{i_*+1} > 0. For such blocks, the running maximum M_c
    used in d_c only involves clusters of the block.
  - Induction on c within the block (omega_{c+1} <= M_c + d_c) then gives the spread bound
    sigma_g <= kappa(n_g - 1) + (m-1) n s_{i_*} and sum sigma_g <= n(1 + (m-1) s_{i_*}).
  - The general sentences at lines 640–641 are false as worded without these provisos; counterexamples are under R1.
* Case k = 1: x s_{m-1} = x^{(m+1)/(2m)} <= sqrt x and n/(n-1) <= 2 give u <= u_a(x).
* Case k >= 2, checked against the hypotheses of Lemma 7.2:
  - Each h_g = e^{-i omega'_g t} q_g has smallest frequency 0, and omega'_{g+1} - omega'_g >= gamma.
  - K_0 <= n(17.41 + 3.81(m-1) s_{i_*}).
  - Gamma_k <= Gamma_m, so eps_0(k) >= eps_0(m).
  - gamma = n s_{i_*} x^{-1/(2m)}. The requirement gamma >= 8 pi K_0/eps_0 reduces, after dividing by n s_{i_*} and
    using s_{i_*} >= 1, to (7.1) with 13.6 + 3.81m = 17.41 - 3.81 + 3.81m. Also gamma >= 2 x^{-1/(2m)} >= 4pi.
* The measure bound: n + (1/pi) sum sigma_g <= n s_{i_*}(1 + m/pi) and 4pi/gamma <= 2pi x^{1/(2m)} give
  |I \ G| <= x-tilde(x) exactly as displayed.
* Each group is a sum of at most m-1 kappa-clusters with n(q_g) = n_g. The induction hypothesis applies with exceptional
  set I \ G, of measure <= x-tilde(x) <= x_{m-1}, and sup_G |q_g| <= Gamma_m m_S. Summing over k <= m groups gives
  C_m = m Gamma_m C_{m-1}.
* B_m(0+) = 0 holds because u_a -> 0 and x-tilde -> 0. The exponents a_m = a_{m-1}/(2m) with a_1 = 1/3 give
  1/(3 · 2^{m-1} m!) (Remark 7.3(a)). The formula C_m = prod_{j<=m} j Gamma_j there is off by the factor Gamma_1 (R2);
  e^{O(m^2)} is correct.

### 1.8 Supporting results re-checked: VALID
* Theorem 3.1 and Theorem A:
  - The split (3.1), the Remez factor with N <= m + Lambda h/(2 pi theta), and the bound
    osc log|R| <= theta m + Lambda h/pi (for theta <= 1/2) all hold.
  - h|Re beta| <= 3 sqrt(pi) theta m + (3/(2 sqrt(pi))) Lambda h. The constants are 3 sqrt(pi) + 1 = 6.3174 < 6.32 and
    0.84628 + 0.31831 = 1.16459 < 1.17.
  - Theorem A: h = x/u^2 lies in [4x, 1], theta = 0.26u <= 0.13, Lambda h <= m u, and the exponent constant is
    (8/3)(1 + 1/(0.52 pi)) + 1.6432 + 1.17 = 7.1122 < 7.12.
* Lemma 2.9(b), (c): checked against the source.
  - MV Theorem 2 gives both π/δ (unweighted) and (3π/2) Σ|u_r|^2/δ_r (weighted).
  - The bilinear extension through the Hermitian matrix i(1/(ω_g - ω_l)) is correct.
  - (c) agrees with MV Corollary 2: ∫_0^T |Σ a_r e^{iλ_r t}|^2 dt = Σ |a_r|^2 (T + 3π θ_r/δ_r), |θ_r| <= 1.
* Lemma 2.11: checked against the source.
  - Erdélyi's class T_n = {Σ a_j e^{iλ_j t}, a_j ∈ C, λ_1 < … < λ_n} is the paper's class E_n.
  - His Theorem 2.1.3 (published numbering; Theorem 2.3 in arXiv:1602.02315) states ||f||_{[0,1]} <= (πn/2)||f||_{L^2[0,1]}.
  - The proof adds y|f(y)|^2 and (1-y)|f(y)|^2, using Denisov's constant π/2, which Erdélyi credits to the same
    Proc. AMS 144 (2016) paper as the bibliography entry [De].
* Propositions 9.1–9.3 (conditional): the proofs are correct given (1.2) and (9.1).
  - Prop. 9.1: J_0 tau >= 1/2, |E'| <= x/J_0, mu(F) >= 1/3.
  - Prop. 9.3: d_i <= x(3/eta)^{i-1} and the covering argument closes at 1/2 <= 1/4 + x < 1/2.
  - (9.1) matches Zhang's Theorem 1.1 verbatim (|g(x)| ≲ k e^{4k arcosh x} ||g||_{L^2[-1,1]}).

### 1.9 `code/constants.py`
Rerun in `/tmp` (2.2 s). Its output is byte-identical to the committed `code/constants.txt`: 33/33 PASS, no FAIL.
The floating-point value ≈ 5.35139 is also reproduced.

## 2. Blind derivations (written before reading the paper's proofs)

Procedure: I read Sections 1–5, Lemmas 6.1–6.2 and Proposition 6.3 with proofs (tools), and only the *statements* of
Lemma 6.4, Proposition 6.5, Remark 6.6 (which contains its own short argument), Proposition 8.1, Corollary 8.2,
Example 8.3 (which contains its own verification), Lemma 8.4/8.5 (statements) and Proposition 8.7. The derivations
below were written down before I opened lines 565–571, 581–583, 691–697, 710–712, 734–738, 747–777, 797–811.
Notation: S = I \ E; "Theorem A" is used as stated in the paper (I re-checked its proof, Section 1 below).

### B1. Lemma 6.4 (splitting) — blind derivation
Put eta := sqrt(x)/(2 pi (n^2+4)), so 1/eta is exactly the factor in the claim; eta' = arcsin eta. Since
x + sqrt x <= 1/4 we have sqrt x <= (sqrt2-1)/2 < 0.2072, n >= 2, so eta <= 0.0042 < 1/16 and eta' <= 1.00001 eta.
The hypothesis on Omega implies Omega > sigma_A, so Lemma 6.2 applies (the phrase "without the assumption
Omega > sigma_A" is harmless: the assumption follows from the hypothesis). Let
Y = {t in S : |A+B| <= eta |B|} (measurable). Lemma 6.2 gives
|Y| <= 4eta'/pi + [V(n_A,sA) + V(n_B,sB) + 2eta'(4 n_A n_B - 1) + (4eta'/pi) sB] / Omega.
Bounds, using Omega > (16.3n + 4.4 sA + 4.6 sB)/sqrt x and 4 n_A n_B <= n^2:
* 4eta'/pi <= 2.0001 sqrt x/(pi^2 (n^2+4)) <= 0.0254 sqrt x;
* (V_A+V_B)/Omega <= sqrt x [ (4pi+1)(n-2) + (3+2/pi)(sA+sB) ] / (16.3n + 4.4sA + 4.6sB) <= max(13.567/16.3, 3.637/4.4) sqrt x < 0.833 sqrt x;
* 2eta'(n^2-1)/Omega <= (1.0001 sqrt x/pi) * sqrt x/(16.3 n) <= 0.0021 sqrt x;  (4eta'/pi) sB/Omega <= 0.0254 sqrt x * sqrt x/4.6 <= 0.0012 sqrt x.
Hence |Y| < 0.87 sqrt x <= sqrt x. On S \ Y we have |B| < |A+B|/eta <= M/eta, M := sup_S |A+B|, and
|E u Y| <= x + sqrt x < 1, so sup_I |B| <= r_B(x+sqrt x) M/eta. Then sup_S|A| <= M + sup_S|B| <= M(1 + r_B/eta),
sup_I|A| <= r_A(x) M (1 + r_B/eta), and sup_I|A+B| <= sup_I|A| + sup_I|B| <= (1 + r_A)(1 + r_B/eta) M, which is the
claim. (If M = 0 then A+B = 0 on a set of positive measure, hence identically.) **Blind verdict: VALID**; the
constants 16.3/4.4/4.6 have slack (the argument closes with 0.87 sqrt x <= sqrt x).

### B2. Proposition 6.5 and Remark 6.6 — blind derivation
Let F_1, F_2 be the clusters, n_i = #F_i, s_i = diam F_i <= kappa(n_i - 1).
(a) If conv F_1 and conv F_2 intersect, diam(F_1 u F_2) <= kappa(n-2); Theorem A gives ratio <= e^{7.2 u(x)(n-1)}, u(x) <= v.
(b) Otherwise call the left cluster A-cluster, translate so min F_A = 0 (|P| unchanged): A has frequencies in [0,s_A],
B = e^{i Omega t} B_0, Omega = min F_B > s_A, Lambda(P) = Omega + s_B.
 (b1) Omega <= (16.3n + 4.4 s_A + 4.6 s_B)/sqrt x: with s_A + s_B <= kappa(n-2), s_B <= kappa(n-2), n/(n-1) <= 2,
 Lambda x/(n-1) <= 32.6 sqrt x + 4.6 kappa sqrt x + kappa x <= 2(16.3+9kappa) sqrt x + 2 kappa x, so Theorem A gives ratio <= e^{7.2 v (n-1)}.
 (b2) Otherwise Lemma 6.4 applies; by Theorem A (spread s_A <= kappa(n_A-1), resp. measure x + sqrt x),
 r_A(x) <= e^{7.2 u(x)(n_A-1)} and r_B(x+sqrt x) <= e^{7.2 u(x+sqrt x)(n_B-1)} (u <= v <= 1/2; trivial if n_A or n_B = 1).
 With a := 2pi(n^2+4)/sqrt x >= 1: (1 + r_A)(1 + a r_B) <= 2 r_A * 2 a r_B = (8 pi (n^2+4)/sqrt x) e^{7.2 v (n-2)}.
So the ratio is at most (8pi(n^2+4)/sqrt x) e^{7.2 v n} in all cases — the stated bound with 14.4 is true (it is weaker
than what this argument gives). Remark 6.6: v is increasing; v(max{x, e^{-sqrt n}}) <= v(x) + v(e^{-sqrt n});
1/sqrt(x') <= e^{sqrt n/2}; v(y) = O(y^{1/6}) so n v(e^{-sqrt n}) -> 0; the finitely many n with e^{-sqrt n} >= x_0
are covered by Lemma 2.2; taking the running maximum of eps'_n handles P in E_n with n(P) < n. **Blind verdict: VALID.**

### B3. Proposition 8.1 — blind derivation
T := 2pi/D. Pick (theta_0, s_0) with |Phi(theta_0,s_0)| = M' (continuous, 2pi-periodic in theta). Let
delta = 1/(2L) <= 1/2 and let R be whichever of [s_0, s_0+delta], [s_0-delta, s_0] lies in I. R contains
k = floor(delta/T) disjoint windows of length T, and k > delta/T - 1 > 1 + x/(eta T) because delta > 2T + x/eta
(this is the hypothesis 4pi/D + x/eta < 1/(2L)). By pigeonhole some window W = [a, a+T] has |E n W| <= x/k < eta T.
W contains t_1 with D t_1 = theta_0 mod 2pi, and |t_1 - s_0| <= delta, so
|P(t_1)| = |Phi(theta_0, t_1)| >= M'(1 - L delta) = M'/2. The rescaled sum f(tau) = P(a + T tau) has frequencies
2pi j + 2pi lambda/D with 0 <= j <= m-1, 0 <= lambda <= sigma <= D, so Lambda(f) <= 2pi m <= 2pi(kappa(n-1)+1) <= K(n-1),
n(f) = n(P) <= n, and its exceptional set has measure < eta. Theorem A (with eta in place of x) gives
sup_W|P| <= e^{7.2u(n-1)} sup_{W\E}|P|. Since |P(t)| = |Phi(Dt,t)| <= M' on I:
sup_I|P| <= M' <= 2|P(t_1)| <= 2 e^{7.2u(n-1)} sup_{I\E}|P|. (D > 8pi is implied, so W fits in R.)
This even works under the weaker condition 2pi/D + x/eta <= 1/(2L). **Blind verdict: VALID.**

### B4. Corollary 8.2 — blind derivation
If D < 16 pi L_0: Lambda(P) <= (m-1)D + sigma < 16 pi L_0 m <= 16 pi L_0 (kappa+1)(n-1) (uses sigma <= 16 pi L_0), so
Theorem A gives exponent 7.2 max{sqrt x, (16pi L_0(kappa+1)x)^{1/3}}(n-1) <= B(x)(n-1), because
sqrt x <= (K sqrt x)^{1/3} (equivalent to x <= K); u <= B/7.2 <= 1/2.
If D >= 16 pi L_0: then sigma <= 16 pi L_0 <= D, and Proposition 8.1 with eta = sqrt x applies:
4pi/D + x/eta <= 1/(4L_0) + sqrt x < 1/(2L_0), and u = max{x^{1/4}, (K sqrt x)^{1/3}} = (K sqrt x)^{1/3} <= B/7.2 <= 1/2
(x^{1/4} <= (K sqrt x)^{1/3} iff x^{1/4} <= K). Both cases give <= 2 e^{B(x)(n-1)}. The hypothesis sigma <= 16 pi L_0
is genuinely needed in both cases. **Blind verdict: VALID.** (Sentence after it, "Problem Q holds with
B = O(x^{1/6}) and eps_n = log 2 on every class of such sums with bounded slow Lipschitz ratio": correct provided
"such sums" includes sigma <= 16 pi L_0 and m-1 <= kappa(n-1); see optional suggestion O3.)

### B5. Example 8.3 — independent verification
(a) h_j(s) = a_j + b_j e^{i eta_0 s}, sigma = eta_0 <= 1. |e^{i eta_0}-1| = 2 sin(eta_0/2), so
|d_s Phi| <= eta_0 * 2M'/(2 sin(eta_0/2)); v/sin(v/2) is increasing on (0,1], value 1/sin(1/2) = 2.0858 < 2.09 at 1. sigma <= 16pi*2.09.
u_{eta_0}-version: A + u_{eta_0} B = (A - B/(i eta_0)) + e^{i eta_0 t} B/(i eta_0) is of the same form, L-bound unchanged;
uniform convergence on I passes the inequality (with n = 2m, kappa = 1: m-1 <= 2m-1) to the limit. Correct.
(b) h_j(s) = a_j + b_j e^{i j tau s}, frequencies in [0,(m-1)tau] in [0,1]; Phi(theta,s) = A(e^{i theta}) + B(e^{i(theta+tau s)});
d_s Phi = i tau (zB')(e^{i(theta+tau s)}); Phi(.,1)-Phi(.,0) = Delta_tau B; i j tau = mu(j tau)(e^{i j tau}-1) with
j tau in [0,1]; mu is real-analytic on (-2pi, 2pi) so psi exists; Poisson: sum_j psi(j tau) e^{i j theta}
= (1/tau) sum_k psihat((2pi k - theta)/tau) with psihat(xi) = int psi(v) e^{-i v xi} dv (checked); hence
||K_tau||_{L^1(dtheta/2pi)} <= ||psihat||_1/(2pi) and ||tau zB'||_inf <= (||psihat||_1/pi) M'. Correct.
**Verdict: VALID.**

### B6. Proposition 8.7 — blind derivation
Case gamma < gamma_0: Lambda(P) <= kappa'(n-1)gamma_0 + Lambda_0 <= K'(n-1); x <= 1/(8K') and x <= 1/(64 C_2^2) <= 1/256
give u <= 1/2, and 7.2u <= B_10(x) (sqrt x <= (15pi(kappa'+1)sqrt x)^{1/3}). Ratio <= e^{B_10(x)(n-1)}.
Case gamma >= gamma_0. Blocks omega_g + [0, Lambda_0] are disjoint (gamma >= 2 Lambda_0), so k <= n. Put
H(t) = sum_g |h_g(t)|^2, calH = int_I H. Lemma 8.4: H <= C_2 calH, ||h'||^2 <= M_0^2 C_2 calH pointwise,
sup_I|P| <= sum_g sup|h_g| <= sqrt(k C_2 calH).
*Variable-coefficient Hilbert inequality* (integrate by parts in each off-diagonal term, then Lemma 2.9(b) at the two
endpoints and, in bilinear form, for the integrand): for [a,b] in I,
| int_a^b |P|^2 - int_a^b H | <= (3pi/(2gamma))(H(a)+H(b)) + (3pi/gamma) int_a^b ||h'|| ||h||.
Global: int_I |P|^2 >= calH (1 - 3pi C_2/gamma - 3pi C_2 M_0/gamma) >= (1 - 1/40 - 1/60) calH = (23/24) calH.
Windows: r = floor(gamma/(7.5 pi)) >= 32, ell = 1/r in [7.5pi/gamma, 15pi/gamma]; J_i = [(i-1)ell, i ell]; J_i is
bad if |E n J_i| > sqrt x * ell. Then (#bad) ell < sqrt x and, using 3pi/(gamma ell) <= 0.4 and ell M_0 <= 1/(12 C_2),
sum_bad int_{J_i}|P|^2 <= (#bad) ell C_2 calH [1 + 0.4(1 + ell M_0)] < sqrt x C_2 calH * 1.42 <= 0.18 calH.
So some good window J has (1/ell) int_J |P|^2 >= 0.78 calH, hence sup_J |P|^2 >= 0.78 calH. On J, the rescaled sum has
spread <= ell(kappa'(n-1)gamma + Lambda_0) <= 15pi kappa'(n-1) + 7.5pi <= 15pi(kappa'+1)(n-1) and exceptional density
<= sqrt x, so Theorem A gives u_J <= (15pi(kappa'+1)sqrt x)^{1/3} <= 1/2 (this is exactly x <= 1/(14400 pi^2 (kappa'+1)^2)) and
sup_J|P| <= e^{B_10(x)(n-1)} sup_{J\E}|P|. Altogether sup_I|P| <= sqrt(n C_2/0.78) e^{B_10(x)(n-1)} sup_{I\E}|P|,
better than the stated sqrt(2.5 n C_2). The three terms of x_10 and the constants 120pi C_2, 180 pi C_2 M_0,
15pi(kappa'+1) all arise naturally in this argument. **Blind verdict: VALID** (my derivation relies on Lemma 2.9(b),
i.e. on the Montgomery–Vaughan weighted Hilbert inequality, and on Lemma 8.4).

## 3. Openness, novelty, credit, conditional labelling
(pending)

## 4. References
(pending)

## 5. Build and rules
(pending)

## Required changes
(pending)

## Optional suggestions
(pending)
