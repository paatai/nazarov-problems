# Hostile audit R (eighteenth pass): constructor_R.md vs paper v15

Audited file: `constructor_R.md`, md5 49e90af71a1d4fccf756ed8ba5596437 (checked at start). Paper: `paper/reflectionless-products/main.tex`
(version 15). Claims audited: R.0, R.1, R.3, R.4(a),(b). R.2 and R.5 were not in the task; R.2 was spot-checked only (end of file).
I did not open `blind_statements_R.md` or any blind reconstruction of R. Scratch: `code_hostile_R/` (one script, output saved).
Time box: 25 minutes.

## Verdicts

| Claim | Verdict |
|---|---|
| R.0 (vague limits with uniformly small tails are k-reflectionless) | **VALID WITH FIXES** (cosmetic: F1-F3) |
| R.1 (regular variation at infinity: single atom, or index 1+sigma, or index 1+beta) | **VALID WITH FIXES** (cosmetic: F4-F5) |
| R.3 (beta < kappa < 1+sigma, N = O(R^kappa) implies the integral of (N/R^kappa)^2 dR/R is finite) | **VALID WITH FIXES** (cosmetic: F6) |
| R.4(a) (no N comparable to R^kappa, beta < kappa < 1+sigma) | **VALID** |
| R.4(b) (kappa = beta) | **VALID WITH FIXES** (cosmetic: F7-F8). The kappa-uniformity flagged by the constructor was re-derived independently here (second check), see section 5 |

No fatal, serious or moderate issue found. All fixes are wording or missing one-line justifications; none changes a statement.

## 1. Provenance of the v15 results that R uses

| Result used | Where in R | Status in v15 |
|---|---|---|
| thm:I(i),(iii) (t_+^gamma dt, -1<gamma<beta, k-reflectionless iff gamma = beta/2) | R.1 | both checks, 2nd pass; unmarked |
| thm:K (incl. the formula at the end of its proof) | R.1 (index 0) | both checks, 2nd pass; unmarked |
| lem:local(b), lem:pointwise, rem:dilation, lem:field | R.0, R.3 Step 1, scaling | Section tools, unmarked |
| cor:H1all, first sentence ((H1) for every k-reflectionless measure) | R.3 Step 1-2, R.4 | both checks, 16th pass; unmarked. (Only its second sentence, on product measures, carries the dagger; R does not use it.) |
| lem:symbol(a),(b),(d), lem:kernelG, the identity behind eq:Eabs | R.3, R.4(b) | Section selfsim, 3rd pass (thm:S confirmed by both checks); unmarked |
| rem:periodiclimits | only mentioned (R.0 is "not in v15") | dagger (audit only) - **not used** |
| lem:gap | only in the open Missing Lemma (section 5 of R) | not used by any audited claim |

R uses no dagger-marked statement and no numerical statement. The cited hypotheses match: thm:I(iii) is exactly the range
gamma = kappa-1 in (-1, beta) that R.1 needs; lem:symbol(d) gives Re B(kappa+i xi) > 0 for all real xi (xi = 0 included) exactly when
beta < kappa < 1+sigma; lem:kernelG needs beta < kappa < 1+beta; thm:K's last sentence needs N = O(R^a), a < beta.

## 2. Lemma R.0 - VALID WITH FIXES

Checked line by line.
* Restricted growth of the limit: for open U and continuous w >= 0, the integral of w over U against nu is at most the liminf of the
  same integrals against nu_n (approximate w 1_U from below by C_c functions). Correct; it also gives the tail bound tau(A) for nu itself.
* Normalisation g_n = g - a_n e with a_n -> 0: correct (e in C_c, integral of e against nu_n tends to 1).
* Local term: F(t,tau) = k(t-tau) H_{g,psi}(t,tau) is continuous on R^2 (|F| <= C|t-tau|^{1-beta}, F = 0 on the diagonal, which is consistent
  with k(0) = 0 also at atoms, where nu_n x nu_n charges the diagonal), and supported in supp psi x supp psi. nu_n x nu_n -> nu x nu
  vaguely (uniformly bounded masses of compacts plus Stone-Weierstrass). So B_{nu_n}(g_n,psi) -> B_nu(g,psi). Correct.
* Far term: for t at distance >= 2 delta from S_0, tau -> k(t-tau)g(tau) is Lipschitz with a constant independent of t (g vanishes near t),
  supported in supp g and uniformly bounded; vague convergence is uniform on such a compact family, so k(g nu_n) -> k(g nu) uniformly
  on compacts of {dist >= 2 delta}. Phi is continuous on R (it vanishes on {dist < 2 delta}, and k(g nu) is continuous on {dist > delta}).
  The decay |k(g_n nu_n)(t)| <= C|t|^{-1-beta} uniformly in n uses the mean-zero property of g_n and the bounded norms of g_n. Correct.
* Conclusion 0 = l_{nu_n}(g_n) -> l_nu(g): correct.

Fixes (cosmetic):
* **F1.** The tail estimate |integral of Phi_n (1-chi_A) dnu_n| <= C tau(A) uses the decay bound, valid for |t| >= 2A_1+1; say "for A >= 2A_1+1".
* **F2.** State why k(g nu_n) -> k(g nu) uniformly (equi-Lipschitz, uniformly bounded family supported in supp g, plus Arzela-Ascoli,
  or a direct epsilon-net argument) instead of the bare word "equicontinuous".
* **F3.** State sup_n nu_n(L) < infinity for compact L (consequence of vague convergence); it is used three times.

Consistency check (not a proof): R.0 with thm:I(iii) implies that every limit point in (0,1+beta) of the exponent of thm:L(ii) as
lambda -> 1 is 1+sigma, because (log lambda) nu_{lambda,kappa} -> t_+^{kappa-1} dt vaguely with uniform tails when kappa stays below 1+beta.
This agrees with the numerics of rem:L(b). Also, R.0 would make the periodic limits of rem:periodiclimits k-reflectionless (their
tails are uniformly O(D A^{-beta})); R correctly does not claim this, and nothing in v15 contradicts it.

## 3. Theorem R.1 - VALID WITH FIXES

* kappa >= 0 (N nondecreasing) and kappa <= 1+beta (N(R) R^{-1-beta} -> 0 by restricted growth): correct.
* Index 0: Potter gives N(R) <= C R^{beta/2} for R >= 1, and the last sentence of thm:K (a = beta/2 < beta) gives a single atom. Correct.
  (The detour through "the formula at the end of the proof of thm:K" is the same thing.)
* Blow-down nu_R(A) = nu(RA)/N(R): nu_R([0,t]) = N(tR)/N(R) -> t^kappa for every t > 0, nu_R({0}) -> 0, and the limit distribution function
  t^kappa is continuous, so nu_R -> kappa t_+^{kappa-1} dt vaguely. **No subsequence and no classification of general "homogeneous" limits
  is needed:** under regular variation the limit is determined by its distribution function, and it is a positive multiple of nu_gamma,
  gamma = kappa-1 in (-1,beta), which is exactly the range of thm:I(iii); positive multiples do not matter (l is homogeneous of degree 2).
* Tails: by Tonelli, the integral of tau^{-1-beta} dN over (x,infinity) equals (1+beta) times the integral of s^{-2-beta}(N(s)-N(x)) ds over
  (x,infinity), which is at most (1+beta) times the integral of s^{-2-beta}N(s). With Potter N(y)/N(x) <= 2(y/x)^{kappa+eps} for y >= x >= R_0
  and kappa+eps < 1+beta, I recomputed: tail of nu_R beyond A <= [2(1+beta)/(1+beta-kappa-eps)] A^{kappa+eps-1-beta}, uniformly in R >= R_0.
  Matches R.
* Scaling: nu(R .)/m = (D)_# nu / m with D(t) = t/R; rem:dilation gives l_{D_# nu}(g) = R^beta l_nu(g o D), and mean zero is preserved. Correct.
* Exceptional indices. 1+sigma is attained (t_+^sigma dt, thm:I(ii); also the translated measure of thm:J and the measures of thm:X, for
  which N = (b/(1+sigma)) R^{1+sigma} + O(R^sigma)). 1+beta is **not claimed to be attained**, only not excluded: the blow-down limit
  t_+^beta dt fails restricted growth (thm:I(i)) and the Potter tail bound breaks down. Index 1+beta is compatible with restricted growth
  (for example N(R) = R^{1+beta}(log R)^{-2}), so R cannot exclude it by this method. The statement "kappa = 1+sigma or kappa = 1+beta"
  is a necessary condition only. Correct as written.
* Indices in (1+sigma,1+beta) are excluded under regular variation; the thm:L measures there are log-periodic, not regularly varying.
  No conflict.
* "conj:growth holds for regularly varying N whose index is not 1+sigma": correct (index 1+beta is incompatible with o(R^{1+sigma})).

Fixes (cosmetic):
* **F4.** Cite Potter's theorem precisely (Bingham-Goldie-Teugels, Thm 1.5.6), with its hypotheses: N measurable and eventually positive
  (nu != 0).
* **F5.** R.0 is stated for sequences; say "for every sequence R_n -> infinity".

## 4. Theorem R.3 - VALID WITH FIXES

Checked line by line, with the constants.
* Setup: alpha = kappa-beta in (0,1-sigma); M = sup over n of rho([n,n+1]), at most e^{-n kappa} N(e^{n+1}) <= C e^kappa. Bounds on G for
  u >= 1, u <= -1 and |u| <= 1: correct.
* Step 1: for t > 1 the field splits as Phi_0(t) plus the integral over (1,infinity) of [k(t-tau)+tau^{-beta}] dnu(tau), with
  0 <= Phi_0(t) <= N(1)(t-1)^{-beta}. The identity tau^kappa[k(t-tau)+tau^{-beta}] = e^{alpha x} G(x-y) holds (also on the diagonal:
  both sides equal e^{alpha x}, since k(0) = 0 and G(0) = 1). Hence G*rho = r rho-a.e. on [1,infinity), with |r| <= C_1 e^{-alpha x}. Restricting
  to x >= 1 is what makes Phi_0 bounded. Correct.
* Step 2 (absolute convergence on [1,T] x (0,infinity)): (H1) on [0,2e^T] via cor:H1all, and the far bound beta t (tau-t)^{-1-beta}.
  Correct.
* Step 3: Q_T = (integral over [1,T] of r drho) - X_L - X_R by Fubini (justified by Step 2). The bounds on the r-term and on X_L are uniform
  in T. For X_R: unit cells x in [T-i-1,T-i), y in [T+j,T+j+1) give y-x > i+j and a sum bounded by C M^2; the pairs with 0 < y-x < 1 give
  at most e^alpha M^2 + e^{alpha+beta} E_s(T). **Straddle average re-derived:** for fixed x < y with y-x < 1, the set of T in [T_0,T_0+1] with
  x <= T < y has length at most y-x, so the average of E_s over [T_0,T_0+1] is at most rho([T_0-1,T_0+2])^2 <= 9M^2. So good T exist in every
  unit interval and Q_T <= C_2 along them, with C_2 independent of T. Correct. This is the step that replaces periodicity in thm:S,
  and it is sound.
* Step 4: with the convention hat f(xi) = integral of f(u) e^{-iu xi} du (lem:kernelG), F_delta has transform (1-|xi|/delta)_+, and
  H = G_e - (B(kappa)/2) F_delta has H^ >= 0: on |xi| <= delta by the choice of delta; on |xi| > delta because Re B(kappa+i xi) > 0
  (lem:symbol(d)). H is bounded and continuous, so H^ is in L^1 (Gaussian summability plus monotone convergence), and the double
  integral of H against a finite positive measure is >= 0. F_delta(u) >= 2 delta/pi^3 for |u| <= pi/delta (sinc decreasing on [0,pi/2];
  value checked numerically). Q_T >= (B(kappa) delta/pi^3) times the sum over blocks of rho(B_j)^2. Correct.
* Passage to N: m_j <= lambda^kappa rho(...) is square-summable; N(lambda^J) lambda^{-J kappa} <= N(1) lambda^{-J kappa} plus an l^2 * l^1
  convolution (Young's inequality), hence square-summable; monotonicity of N turns this into the integral bound. "Equivalently" also
  holds in the converse direction (m_j <= lambda^kappa N(lambda^{j+1}) lambda^{-(j+1)kappa}). N = o(R^kappa) follows. Correct.
* Sanity: the argument breaks exactly where it must: B(1+sigma) = 0 (t_+^sigma dt) and Re B(kappa) < 0 on (1+sigma,1+beta) (thm:L
  measures).

Fix (cosmetic):
* **F6.** rho lives on (0,infinity), not [0,infinity); the j = 0 term of the block sum contains nu({1}), which rho does not see.
  Irrelevant for summability; reword.

## 5. Corollary R.4 - (a) VALID; (b) VALID WITH FIXES (independent second check of the kappa-uniformity)

(a) If c R^kappa <= N <= C R^kappa for R >= R_0, the integral of (N/R^kappa)^2 dR/R over [R_0,infinity) is at least c^2 times the integral of
dR/R, which diverges, contradicting R.3. Correct.

(b) kappa_0 = beta. Apply Steps 1-4 with kappa in (beta, beta+eps_0], delta := kappa-beta used **also** as the Fejer parameter, and
N <= C R^beta <= C R^kappa. I re-derived every constant:
* Coercivity: B(z) = 1/(z-beta) + H_0(z) with H_0 holomorphic near beta (lem:symbol(a): simple pole, residue 1). For |xi| <= delta,
  Re 1/(delta+i xi) = delta/(delta^2+xi^2) >= 1/(2 delta), so Re B >= 1/(2 delta) - C_H >= 1/(4 delta) once delta <= 1/(4 C_H). With
  A = 1/(4 delta): Q_T >= A (2 delta/pi^3) times the block sum = (1/(2 pi^3)) times the sum over blocks of length pi/delta. Numerically
  (code_hostile_R): delta times the minimum of Re B over |xi| <= delta tends to 1/2 (beta = 0.2, 0.5, 0.8; delta down to 0.001), and
  |B - 1/(z-beta)| <= 5 on these circles. Off [-delta,delta], H^ = Re B >= 0 by lem:symbol(d). Correct.
* Lower bound: integrating by parts on [e^a, e^{a+L}], L = pi/delta, with c tau^beta <= N(tau) <= C tau^beta:
  rho_kappa([a,a+L]) >= e^{-delta a}[kappa c(1-e^{-pi})/delta - C] >= (c'/delta) e^{-delta a} for small delta, if e^a >= R_0. The sum of
  squares over blocks j >= 1 is >= (c'/delta)^2 e^{-2 delta} times the sum over j >= 1 of e^{-2 pi j}, which is of order delta^{-2}. Correct.
* Upper bound: C_1 = |c| + N(1)(e-1)^{-beta} does not depend on kappa (c is the value of the field of nu). The r-term is at most
  C_1 times the integral of tau^{beta-2kappa} dnu over tau > e, which is at most C(2kappa-beta) e^{-2 delta}/(2 delta) <= C/delta. X_L <= C + C/delta (the
  part x in [1,2] is at most the integral of (|k(t-tau)|+1) over [e,e^2] x (1,e), an (H1) quantity independent of kappa). M_kappa <= C e^beta.
  For each fixed kappa > beta, rho_kappa([n,n+1]) <= C e^beta e^{-n delta} -> 0, so along good T (chosen for that kappa) both E_s(T) and the
  cross terms tend to 0, and X_R(T) -> 0. No uniformity in kappa is needed for X_R. Correct.
* Conclusion: c''/delta^2 <= 2 pi^3 (C/delta + C) for all small delta: contradiction. **The constants C_H, C_1, the (H1) quantity, C, c' are
  uniform for kappa in (beta, beta+eps_0].** The constructor's single-check flag can be lifted as far as this audit is concerned.

Fixes (cosmetic):
* **F7.** In the X_L bound, the reason the x in [1,2] part is independent of kappa is t^{-alpha-kappa} <= 1 for t >= 1, not
  "tau^{-kappa} <= tau^{-beta}". Conclusion unchanged.
* **F8.** State that the block lower bound is used only for blocks starting at a >= log R_0 (blocks j >= 1 once pi/delta >= log R_0), and
  rename the Fejer parameter (it clashes with delta = kappa-beta, which is the intended choice).

Consequence claimed after R.4 (with thm:K, conj:growth holds for every nu with N comparable to R^kappa, kappa < 1+sigma; this contains the
case beta <= kappa < 1+sigma of thm:S, (H1) being automatic by cor:H1all): correct. For kappa in (0,beta), thm:K makes N comparable to
R^kappa impossible; for kappa = 0, N is bounded and thm:K gives a single atom.

## 6. Adversarial attempts that failed

* Looked for a hidden subsequence or classification step in the blow-down: none is needed under regular variation (section 3).
* Tried to make the far term of R.0 fail through atoms of nu_n or nu near supp g: excluded, since psi = 1 on the 2 delta-neighbourhood of S_0.
* Tried to make Q_T unbounded through mass straddling T: handled by the straddle average; E_s(T) is moreover finite for every T by (H1).
* Tried to make R.4(b) prove too much: it uses the lower bound c R^beta (without it the block lower bound fails, consistent with the open
  range N = R^beta/log R between thm:K and R.4); at kappa -> 1+sigma the same scheme degenerates because B(1+sigma) = 0. No conflict with
  thm:L(iii), thm:Q or thm:S.
* Checked the transform convention numerically: quadrature of hat G at xi = 0, 0.7, 2 equals B(kappa+i xi) to 10 digits (beta = 0.5,
  kappa = 0.9).

## 7. R.2 (outside the task; spot check only)

The structure (blow-up at 0, Potter at 0, split at r_0) mirrors R.1, and the term r^{1+beta}/N(r) -> 0 holds because the index is
below 1+beta. Not audited line by line; no verdict.

## 8. Numerical evidence (not proof)

`code_hostile_R/symbol_checks.py`, output `code_hostile_R/symbol_checks.out` (mpmath, 30 digits): minimum of Re B(kappa+i xi) on a grid
(beta in {0.2,0.5,0.8}, 19 values of kappa in (beta,1+sigma), |xi| up to 100) is positive (6.5e-5, at |xi| = 100, consistent with the
|xi|^{beta-1} decay); delta times the minimum of Re B over |xi| <= delta is 0.79, 0.63, 0.55, 0.50 (beta = 0.2) as delta decreases from 0.1 to 0.001
(similarly for 0.5, 0.8), above the 1/4 that R.4(b) needs; the regular part satisfies |H_0| <= 5; the transform convention and the Fejer
constant 2 delta/pi^3 are confirmed.

## Final

R.0 VALID WITH FIXES (F1-F3), R.1 VALID WITH FIXES (F4-F5), R.3 VALID WITH FIXES (F6), R.4(a) VALID, R.4(b) VALID WITH FIXES (F7-F8),
kappa-uniform constants independently re-derived. All fixes are cosmetic. No dagger-marked or numerical statement of v15 is used.
Status: FINAL.
