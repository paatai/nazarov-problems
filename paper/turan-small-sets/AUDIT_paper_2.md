# Paper audit 2 — `paper/turan-small-sets/`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 1ca155a086b8b8ccdf7ae7f6fb57aa3c (1028 lines), `main.pdf` md5 82d1ed2414f1cb2ed4d29d997976fd1b (22 pp.).

**Status: IN PROGRESS** (skeleton created at start of audit; sections below are filled in as the audit proceeds).

## Summary
(pending)

## FINAL VERDICT
(pending)

## 1. Mathematics: Theorem D, Lemma 2.5(v), Corollary 2.6, Theorem C induction
(pending)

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
