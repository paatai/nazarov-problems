Curated by Paata Ivanisvili

# N130: hostile audit of constructor_8, constructor_9 with addendum_9, constructor_10, constructor_11

**Strongest for question (c):** `constructor_9.md` (Theorem Z, Corollaries Z1, Z2 of the addendum): near a lattice (c) holds in the full range 1/p+1/q < 1, with arbitrary clusters inside of the hulls and arbitrary distribution of the mass. `constructor_11.md` (cut-and-project sets, r >= 1) looks more general, but with fixed compact windows and M -> infinity the far parts vanish there for a simple reason (Section 3.3), so it is not a stronger step towards (c).
**What remains open of (c) after Theorem Z:** everything for exceptional sets that are not within M^{1+theta}/|x| of a lattice; for general sets no case of (c) is known.

Audited files (folder `n130_811_audit_version/`, checksums verified): constructor_8 0d981eac..., constructor_9 1dde7934..., addendum_9 7cf86023..., constructor_10 703e280f..., constructor_11 3562d0d0... . [C3], [C6], [C7] are the earlier texts of the same series; [A67] = my report `n130_67_audit_hostile.md`. No blind report was opened.
Hostile auditor, 30 December 2026, started 15:14 PT. Finished 15:39 PT. Status: FINAL.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| [C9] Propositions 1, 2 | **VALID** |
| [C9] Theorem Z | **VALID WITH FIXES** (F1, one line) |
| [C9] Corollary Z1; addendum: Corollary Z2, Section 1, remark on X | **VALID** (given Theorem 1 of `one-sided-distribution-3`, hence N134; the remark on X given A1) |
| [C11] Lemmas 1, 2, Proposition 3 | **VALID** |
| [C11] Theorem Y1 | **VALID WITH FIXES** (F4, one line; meaning: F5); condition 2. is superfluous (T1) |
| [C11] Corollary Y2 | **VALID** (N134) |
| [C10] Lemmas 1, 2, Proposition 3 | **VALID** |
| [C10] Theorem Q | **VALID WITH FIXES** (F4, one line; meaning: F5); condition 2. is superfluous (T1) |
| [C10] Corollary Q1 | **VALID** (N134) |
| [C8] Lemmas 1-3, Propositions 4-10, Theorem X | **VALID** |
| [C8] Theorem Y | **VALID WITH FIXES** (F2, F3; N134) |

No gap, no circular argument, no constant that depends on the number of scales. Main findings: (1) for r >= 1 the far parts vanish for a simple reason (3.3), so texts 10 and 11 reduce to one page and Theorem Z is the substantial result; (2) Theorem Z contains Theorems S, T, U of text 6 (8.4); (3) the logarithms can be improved from log^6 M to log^3 M (8.1); (4) no text needs the condition on X (8.2, 8.3).

## 1. Order of the constants, number of scales, circularity

**Order of the constants (all correct, no loop).**
[C9]: eps_1 = 10^{-4} (absolute), T_0 = 4+1/eps_1, then eta_1(sigma), c(sigma) = c_*(2 sigma) eta_1(2 sigma)/100, then M_0(sigma). p = ceil(eps_1 M) depends on M only.
[C8]: A'' -> C_9 = 2^{a+1} -> eta_1 -> C_10 -> c_2 -> A' -> delta' -> R_1, C_3 -> c_1 -> c(sigma) -> M_0. The new delta' is smaller than in [C7]; Lemmas 2-6 and Prop. 7 of [C7] hold for every delta' in (0,1) with C_3 = 14 Lambda sigma/delta', so this is allowed.
[C10]: delta' (of [C6]) -> Lambda' -> R_1, C_3 = 26 Lambda' sigma/delta' -> c_* -> c(sigma); then Gamma, W_1, W_2, lambda_0; then M; then q_*(k), r_*(M).
[C11]: A_r -> eps_1 -> T_0 -> eta_1(2 sigma) -> c_1 (Lemma 2; depends on Gamma, W_i) -> gamma_1 -> c; then M; then D_*(p), r_*(M).
I checked all numerical inequalities with 50 digits (M = 10^6 to 10^8, several sigma and r); all hold.

**Number of scales.** Nothing is multiplied from scale to scale. It enters only additively:
[C9], [C11]: number of D with full cells, e^{M/90} against e^{-2M}. Even this is not needed: the theta-term carries D ||h_y||_{L^1}^2 <= 4 sigma M (D/y) ||h_y||^2, and the sum of D/y over the D = 2^i with D <= 1300 sigma y is at most 2600 sigma. (The text replaces 1/y by 1/Y_4 and loses this.) So here X plays no role; the only other place is condition 4. of NL in Prop. 8 of [C3], which can be dropped by A1 of `n130_C3_audit_hostile.md` (its Prop. 8').
[C10]: only in Theorem J (NL 4.); the sums over D converge.
[C8]: steps of the telescoping e^{M/300} against e^{-0.24M}; number of l in Prop. 8(i) e^{M/390} against e^{-0.14M}; number of blocks in Prop. 10 e^{M/390} against e^{-0.0135M} (the tightest place: 1/390-0.0135 = -0.0109). Correct; removable, see Section 8.

**Circularity.** None. The order is [C3] -> [C6] -> [C7] -> [C8]; [C3], [C6] -> [C9]; [C3], [C6] -> [C10]; [C6], [C9], [C10] -> [C11]. [C8] and [C9] do not use each other. What is quoted "with the same proof" was repeated by me with the new constants (tables below). My own strengthenings are not used in the texts, except in the remark of the addendum on X (A1, marked there as unchecked by the author).

## 2. [C9] (Theorem Z) and the addendum, step by step

| Step | What I checked | Result |
|---|---|---|
| (2.1) | Prop. 5 of [C6] uses only 1. (for both sets) and abs(E cap C_nu) <= c_*M/D for the cells of Q_D | correct |
| Prop. 1, nodes | I_nu has at least eta_1D integers, at most eta_1D/8 full ones; g >= (3/4)eta_1D; q >= 2 eta_1D/(3p); abs(x_i-x_j) >= abs(i-j)q because the z_i are integers; (3p)^{p-1}/(p-1)! <= (3e)^p < 8.2^p | correct |
| (2.2) | Cauchy-Schwarz with weight 8.2^{2p}/q; x lies in at most eta_1D+1 of the I_nu; (eta_1D+1)/q <= 2p | correct; no factor D |
| (a) | 8p * 8.2^{2p} <= e^{5p} | correct |
| (b), far rows | 2 pi eta_1 D V_y <= eps_1 e^{-T_0} M for y >= Y_4; remainder 2e^{-(T_0-1)p}; (T_0-1)p >= M+3p beats 8.2^{2p} | correct |
| (b), identity | a_E(nu)-L_nu = [a(nu)-comb. of a(x)] - a_n(nu) + comb. of (a_n + X_D a_E)(x), x in Q_D | correct |
| (b), Lemma 1 of [C6] | hull 2.2 sigma M/D, Y_4 = D/(1300 sigma); 0.1M+0.6p+0.9(-1.5M+5p) = -1.2495M | correct |
| Prop. 2 | g_nu lives on abs(x+nu) <= 1/4; theta = 1 on (-inf,1/2], 0 on [1,inf), so only y >= -1 is needed; almost orthogonality as in [C6], sum of ||g_nu||^2 <= e^{7p} | correct |
| Z, Step 1 | 5 blocks from -D/4 to -8D, D/4 >= r_0; 5c/c_*(sigma) <= eta_1(sigma)/8 (factor 40 to spare) | correct |
| Z, Step 2 | 5c/(0.58c_*(2sigma)) = 0.0862 eta_1(2sigma) <= 0.125 eta_1(2sigma); 1. for E' with (2sigma, M_1); (h+g_1)^# = h^#+g_1^#; ||G 1_{(-inf,1/2)}|| <= e^{3p-0.342M} | correct |
| Z, Step 3 | NL(M/3,4D_0) for f_2 | correct with F1 |
| Z, Step 4 | a_{p'} moves frequencies by m^3/(8R) < 1/4 up to e^{-2m}; e^{-2m}||g|| <= e^{-0.66M}; e^{3p+3p_1-M/15} = e^{-0.0662M} | correct |
| Z, Step 5 | in Steps 1-4 of [C3], Section 7, the bounds of Prop. 8 are used on [-3R,-R/2], (-5R/4,0), (-2R,0) only; f itself is cut, so the original E, Sigma and the level M remain | correct |
| Z1 | product < M/log^6 M gives abs(E), abs(Sigma) <= cM; R <= CM^3; J = O(log M) | correct (Lemma E of [A67]) |
| Z2 | c_* and eta_1 are both of the order sigma^{-2}; all other constants are absolute or powers of sigma M; r_0 = M^3 >= 16 sigma M | correct |
| addendum, X | (i) correct (also by the factor D/y, Section 1); (ii) A1 checked in [A67] | correct |

## 3. [C11] (Theorem Y1, Corollary Y2)

### 3.1 Step by step

| Step | What I checked | Result |
|---|---|---|
| Lemma 1, one variable | at least N_0/2 good points, q >= N_0/(3p) needs N_0 >= 6p (true: N_i >= p^2, p >= 6); abs(m_0-x) <= 2 Theta N_0; every n is used at most once in the average, so abs(tau) <= (C Theta)^p/q | correct |
| Lemma 1, induction | n' outside of G' misses more than N_r/2 points, so their proportion is < 2*2^{-r-1} = 2^{-r}, which is the hypothesis for r variables; P(.,m_r) has degree < p in every variable | correct |
| Lemma 2, John | the bodies K for different g_0 are translates, so one ellipsoid E; 0 in K gives abs(centre) <= r+1 in its norm | correct |
| Lemma 2, basis | E gives a Euclidean norm; for a reduced basis ||e_i|| <= C_r mu_i and, by Cramer's rule, abs(m_i) ||e_i|| <= C_r ||sum m_j e_j||; product of the mu_i <= C/D | correct |
| Lemma 2, position | ||h_0 + (1/2)sum N_i e_i - c - g_0|| <= sum ||e_i||, so the box lies in c+g_0+E; ||g_0-h_0|| <= r+3; prod N_i >= c_1 D | correct |
| Lemma 2, mu_r -> 0 | if all g with abs(z_g) <= eps were in a proper subspace, some g' in Gamma* would be orthogonal to them, abs(x_g) <= eps abs(z_{g'})/abs(x_{g'}); this uses that x is injective on Gamma* | correct; uniform in g_0 |
| (3.1) | Prop. 3 of [C10] for all g in J_D, then Lemma 1 of [C6] for Q_D | correct |
| Prop. 3, box | B(g_0) in J_D since eta_1 D < D; full points in the box <= gamma_1 D <= 2^{-r-1} #B | correct |
| (3.2) | sum over G of tau^2 <= e^{2A_r p}/(c_1D), times #J_D <= CD | correct |
| Prop. 3, phases | omega(g-g_0) = x_h v - z_h.z_{g'}; first part <= 0.163 eps_1 e^{-T_0} M, second part a constant depending on Gamma, W_i, so M has to be large | correct; polynomial in the box coordinates of degree < p in each variable |
| Prop. 3, (b) | D ||H_y||_1^2 <= C_M (D/y) ||H_y||^2; exponent -1.25M + 3.1 A_r p | correct |
| Y1 | constants for 2 sigma in both applications; 5c/c_* = gamma_1/20 and 0.0862 gamma_1; B <= 4A_r p <= 0.0005M; Steps 3-5 of [C9] use only lags <= 2S_1/D inside of a cell and distances >= lambda_0/2 - 2S_1/D > m^3/abs(x) between cells (r_0 >= M^4) | correct |
| Y2 | J = 6+2log_2 r_* is large enough for large M; J log M <= C M^{1/2} log M; J a_1 b_1 log^2 <= CM/log^2 M | correct |

### 3.2 Verdict
Lemmas 1, 2, Proposition 3, Corollary Y2: VALID; Theorem Y1: VALID WITH FIXES (F4, the boundary point taken over from [C10]). But see 3.3: for r >= 1 condition 2. is superfluous, and the meaning given in the text has to be corrected (F5).

### 3.3 For r >= 1 and fixed windows the far parts vanish for a simple reason (mine, not audited)

*Reason.* As a function of the internal variable z_g, the local transform a(g,y) at far rows is a sum of exponentials with frequencies z_{g'} in the compact set W_2. By 1. it is e^{-M}-small at all g with z_g outside of W_1. So it is small inside of W_1, too: a function on R^r and its transform cannot both live on fixed compact sets, and M -> infinity.

**Theorem T1.** *Let r >= 1 and Gamma, W_1, W_2, sigma as in [C11]. For large M there is r_*(M) such that for r_0 >= r_*(M) condition 1. alone (no condition on the mass, none on X) implies the conclusion of Theorem Y1, with the level M/2 and R <= C(sigma) r_0.*

*Proof. Step 0.* Let B_1 be a closed ball of radius 1 in R^r, disjoint from W_1, and W^+ the convex hull of W_1 and B_1. As in [C10] there is lambda_1 in (0,1] with |x_g-x_h| >= lambda_1 for different g, h in Gamma with z_g, z_h in W^+. Use the window w(u/lambda_1) and define a(g,y), a_E, a_n for all g with z_g in W^+, x_g <= -2r_0. Lemma 1 of [C10] holds for all these g, with the same H_y (only the separation is used).
If z_g is in B_1, then dist(x_g, Lambda_1) >= lambda_1, so by 1. E does not meet [x_g-lambda_1/4, x_g+lambda_1/4] (sigma M/r_0 < lambda_1/4). Hence the sum of ||a(g,.)||^2 over the g with z_g in B_1 is <= e^{-2M}.
*Step 1 (boxes outside of the window).* Lemma 2 of [C11] holds with "z_g in B_1" in place of "z_g in W_1" on the right side of (2.1), for all g_0 with z_{g_0} in W_1, and with |m_i| <= Theta N_i, Theta = Theta(r,W_1,B_1). Proof: take K = [-eta_1D,0] x (B_1-z_{g_0}) and the ellipsoid {4x^2/(eta_1D)^2+|z|^2 <= 1}; the only change is that 0 is not in K, so the norm of the centre is <= 1+diam W^+ in place of r+1.
*Step 2.* Let e^{Ap}/#B be the bound of Lemma 1 of [C11] for this Theta and G = B; eps_1 = 10^{-3}/A, p = ceil(eps_1M), T_0 = 4+2A+1/eps_1, eta_1 = eps_1 e^{-T_0}/(10^5 sigma^2). Let D >= D_0 >= 2600 sigma r_0, -2D < x_{g_0} <= -D, z_{g_0} in W_1, y >= Y_4 = D/(1300 sigma). For g in B(g_0) the phases are <= p e^{-T_0} for large M, exactly as in the proof of Prop. 3 of [C11]. So
a(g_0,y) = sum_B tau(g)a(g,y) + rho(g_0,y) - sum_B tau(g)rho(g,y) + O(e^{Ap-(T_0-1)p} ||H_y||_{L^1}).
By (3.2) of [C11] and Step 0 the sum of ||a(g_0,.)||^2 in L^2(Y_4,infinity) over all g_0 and D is at most C_M e^{2Ap-2M} <= e^{-1.9M} (for the last term use D||H_y||_1^2 <= C_M(D/y)||H_y||^2 and sum over D). So the same sum for a_E is <= e^{-1.8M}.
*Step 3.* By 1. a_E(g_0,.) has its spectrum in an interval of the length 2.1 sigma M/D, whether the cell is full or not. So Lemma 1 of [C6] with Y = Y_4, used as in Prop. 1 of [C9], gives sum ||a_E(g_0,.)||^2_{L^2(-1,infinity)} <= 9e^{M/10} e^{-1.62M} <= e^{-1.5M}.
*Step 4.* Let D_0 be the least power of 2 with D_0 >= max(5200 sigma r_0, D_*(p)) and P = max{x_g <= -D_0 : z_g in W_1} + lambda_1/2. Then f 1_{(-inf,P)} is the sum of a function of the norm <= e^{-M} (off E) and of the pieces (1_E f) on the cells of the g_0 with x_{g_0} <= -D_0; the transform of such a piece at -y is e(x_{g_0}y)a_E(g_0,y). The pieces have distances >= lambda_1/2, so the almost orthogonality of [C10], Section 4, gives ||(f 1_{(-inf,P)})^ 1_{(-inf,1/2)}|| <= e^{-0.7M}.
The same for f^# (scheme (Gamma*,W_2;Gamma,W_1)): the function with the transform f^ 1_{(-inf,P')} has the norm <= e^{-0.7M} on (-inf,1/2).
*Step 5.* Let R = 4D_0, R <= p' <= 3R/2, a_{p'} as in [C3] (with M). Since a_{p'} = 0 on (P,infinity), a_{p'}f = a_{p'} f 1_{(-inf,P)}, and the multiplication by a_{p'} moves frequencies by less than 1/4 up to e^{-2M}. So ||(a_{p'}f)^ 1_{R_-}|| <= e^{-0.6M}, and in the same way ||(a_{p'}(D)f) 1_{R_-}|| <= e^{-0.6M}. Steps 1-4 of [C3], Section 7, with eta = e^{-0.6M} give the theorem. []

*Consequences.* (a) Theorems Q and Y1 are true, but 2. is not needed, and neither Prop. 3 of [C10] (long lags) nor the telescoping of [C3] nor full cells are needed. In Corollaries Q1 and Y2 the condition on X can be dropped. (b) The result is weaker as a step towards (c) than it looks: the hypothesis "Lambda_1, Lambda_2 with fixed compact windows while M -> infinity" excludes any far content.
(c) The proof works also for windows that grow with M, as long as rho_1 rho_2 <= c_r M (rho_i the radii; take for B_1 a ball of the size of W_1; r_* then depends on the windows). It cannot work for rho_1 rho_2 >= (1+eps)M/(2 pi) (r = 1): a function of one variable can be concentrated on |z| <= rho_1 with a transform on |zeta| <= rho_2 up to an error e^{-2 pi rho_1 rho_2 (1+o(1))} (prolate functions), and combs over a quasicrystal with a Gaussian window have such windows. *This is the case that matters for a structure theorem of Freiman type, and it is not covered by [C10], [C11].*
(d) For r = 0 there is no internal variable; so nothing of this applies to Theorem Z, which is the substantial result.
*Numerical check of the core step of T1.* Gamma = {(m+n t, m+n t')} (golden ratio), 12 random rows with |z_{g'}| <= 1/2 near y = 10^9, |v| <= 40/y; the value at a point g_0 with z = 0.56 was extrapolated from p x p lattice points with z in [2.4, 3.4] only. Relative errors for p = 12, 24, 32, 40: 10^{-1.1}, 10^{-7.7}, 10^{-13.5}, 10^{-20.4}.

## 4. [C10] (Theorem Q, Corollary Q1), step by step

| Step | What I checked | Result |
|---|---|---|
| (1.1) | e(<g,g'>) = 1; sign conventions with a(g,y) = int f^(xi) w_0^(-y-xi) e(x_g xi) dxi | correct |
| Section 2, cells | separation lambda_0: finitely many lattice points in a bounded set, x injective; E in a cell lies within 1.05 sigma M/abs(x_g) of x_g | correct |
| Lemma 1 | w_2: Plancherel in y, then sum over g of abs(w_2(x-x_g))^2 <= Ce^{-4M} by separation; w_1 part only xi < 0; support of H_y: C_M intervals of length 4 sigma M/y | correct |
| Lemma 2 | c_j: nodes k+1..2k, value at 0; abs(omega) <= 120 sigma/Lambda' + e^{-97} = 2e^{-97}; (4 pi e * 2e^{-97})^k <= e^{-92k} <= e^{-3M}; the bound needs abs(z_beta) rho_2 <= e^{-97}, that is, M large depending on the windows | correct |
| P_g | convexity gives z_g+jz_beta in W_1; volume of (W_1-z_g)/(2k) does not depend on z_g, also at the boundary; X' <= abs(x_{g+j beta}) <= 5X' | correct |
| (3.1) | the flow (1,0) on R^{1+r}/Gamma is uniquely ergodic because x is injective on Gamma*; uniform in translations; k fixed | correct; this defines r_*(M) |
| (3.2) | for given (h,j) the pairs are counted by beta, sum of 1/#P_g <= C | correct |
| Prop. 3 | interpolation for y >= 2 Lambda'X' >= Lambda'kq; sum over D of D/y <= 1; X_D a_E(h) = 0 at the far points; Y_2+2nD/S_1 <= C_3 D | correct |
| Q, first step | 2cM/D <= c_*(sigma)M/D; no full cells, so abs(f') <= abs(f) | correct |
| Q, boundary point | "shift by at most 1 into a gap" is not enough | F4, harmless |
| Q, second step | scheme (Gamma*,W_2;Gamma,W_1), 2 sigma, 0.58M; 2c <= 0.58c_*(2 sigma) | correct |
| Q, NL(M/3,R) | in a cell 2S_1/D = delta M/(10D) < delta m/abs(x); between cells >= lambda_0/2 > m^3/abs(x), since abs(x) >= 16M^4 | correct |
| Q1 | J = 6+2M^{1/2} is large enough for large M | correct |

Verdict: Lemmas 1, 2, Proposition 3, Corollary Q1 VALID; Theorem Q VALID WITH FIXES (F4, one line). By 3.3 condition 2. is superfluous for r >= 1.

## 5. [C8] (Theorems X and Y), step by step

| Step | What I checked | Result |
|---|---|---|
| Section 2 | R_* = 8r_0 >= (M/lambda)^4; for t <= -R_*/4 only clusters with abs(x) >= r_0 occur; the lag set is the union of the Q-Q over the clusters that meet the window, so it does not depend on (Phi,Phi') | correct |
| (2.2) | 2 pi * 1.05 = 6.6; valid for all complex arguments, good and bad windows | correct |
| Lemma 1 | abs(Q-Q) <= 2n abs(Q); Fubini gives the factor 2b; 4 blocks from D_i/2 >= 4r_0; 64*1350 < 10^5; the small intervals have length >= eta_1 D_i/2 | correct |
| Lemma 2 | quantiles of the good set are >= abs(i-j)abs(G)/p apart; 2 rho >= abs(G) | correct |
| Lemma 3 | p minimal, so (4e)^{p-1} <= (W abs(I)/eps)^{0.4504}; 200 = ratio of the radii | correct; no circularity: H is entire |
| Prop. 4 | 40c_1(C_3+C_9) = 1/30; Prop. 7 of [C7] is needed for all t in T_i and does not use the lag measure | correct |
| (3.1) | (C_9/A')^{c_2} <= e^{-1.2}, 2 pi delta' A' = 0.001 | correct |
| Prop. 5 | beta^i lives on good t, tau^i on good s; in a step in s the other variable runs over all s in [-8D_i,0], which Prop. 4 allows (C_9 >= 8) | correct |
| Prop. 6 | tau_s on the good s of X_{n'}, factor C_10^kappa <= C e^{0.01M} | correct |
| Prop. 7 | rows s in X_{m+a}, i.e. abs(s) about C_9D_m/2..C_9D_m: B_s has small type on abs(t) <= A''D_m, so it is reached from the good t of X_m; all s, all abs(t) <= 2D_m | correct: 0.008-0.16 < -0.14 |
| Prop. 8 | (i) l >= m+a by Prop. 7 with l-a in place of m; (ii) middle rows, good s, all t; (iii) bad s by Lemma 3 with 100 eta_1 D_l <= 25 eta_1 C_9 D_m; Hoelder in t and I | correct: 0.53*0.16 = 0.0848 |
| Prop. 9 | bad windows: only the hull 2.1 sigma M/D_m is used, with Y = Z = 2D_m/C_9 | correct: 0.07*0.45-0.001 = 0.0305 |
| Prop. 10 | rows up to d/2 with d = D_{m-a} >= R_*; b <= d/8; lambda d >= M^4 | correct; tightest place, -0.0109 |
| X | in [C3], Section 7, only negative rows and columns are used; level e^{-M/120}; R = 4C_9 r_0 | correct |
| Y | abs(E cap [-2D,-D]) <= 2M^{1/20}/(log_2 D-1); n lambda^{-1} <= M^{1/10} | correct with F2 |

Verdict: Lemmas 1-3, Propositions 4-10, Theorem X VALID; Theorem Y VALID WITH FIXES (F2, F3).
*Remark (a common form of V and X).* Sections 3-5 use conditions 3. and 4. of SB only through Lemma 1. So Theorem X holds with 3., 4. replaced by: |B_E cap I| <= |I|/2 and |B_Sigma cap I| <= |I|/2 for all intervals I of Lemma 1. If there are no bad windows, this is Theorem V (up to constants). So one theorem covers [C7] and [C8].

## 6. Attempts to refute (illustrations, no proofs)

* **Theorem Z, lattice model.** Unknown content p(nu,mu) on [1,60]^2, zero beyond, every row and column with a prescribed lag set, positive rows free, total error e^{-M}. A proportion 1/s of the rows and columns is full (comb hull 1.15M/pi), the others have lag sets of measure 0.02M. log sup of p on [15,60]^2 for M = 5, 8, 11: s = 1 (all full): -0.5, -0.4, -0.4; s = 2: -3.9, -5.3, -6.5; s = 8: -4.1, -5.6, -6.8; no full rows: -4.2, -5.7, -6.9. So full cells do not help, as long as a proportion of the cells is light. This suggests 8.5 below.
* **Theorems V, X on arbitrary bases, phase plane model.** P = 4096 points, E and Sigma contain (-3,0) and clusters near base points in (-22,-3); base = integers, random points (gaps >= 0.7), or a Fibonacci set. N = norm of the part of f with x < -7 and frequencies in (-21,0). For clusters consisting of one or two grid points, also at critical distances (about 0.3M/|x|): log sup N = -M+O(1) for M = 4,...,10 and all bases, that is, no far content at all. With three points on the lattice base: -2.9, -5.9, -8.9 for M = 4, 7, 10. With full clusters (length 1.15M/(pi|x|)) N is O(1), as expected.
  Far columns against far rows only (frequencies in (-21,-8)), M = 4, 7, 10: every 5th cluster full: -3.2, -6.1, -9.1 (lattice), -3.9, -6.8, -9.7 (random); every 2nd cluster full: -2.9, -5.9, -8.8 and -3.7, -6.6, -9.4. So full clusters do no harm as long as a proportion of the clusters is light, also on a random base. (With the rows (-8,0), next to the inner part, the decay is slow: -2.2, -2.8, -3.0; there R is only 2.3 times the inner part, so this is outside of the range of the theorems.) All clusters of half the comb length: -2.6, -3.0, -2.8 on the lattice (content survives), but -3.8, -6.6, -9.3 on the random base.
* **Known functions.** (x^2-(2pi)^{-2}d^2/dx^2)^{-s} sum delta_n: every block has the mass (M/pi)log 2 > c(sigma)M; no conflict with Z. Regularized comb with a Gaussian envelope: 2. of Z fails at the last O(1) scales, and there the far part cannot be deleted. Gaussian: no far part, abs(E)abs(Sigma) about M/pi: Z1 is sharp up to logarithms. Functions with positive far frequencies only (example (3) in Section 5.4 of [A67]) satisfy all hypotheses and are treated correctly.
* **Lemmas.** Lemma 3 of [C8] tested with the Chebyshev polynomials (degree up to 40) of the middle half and of the two outer quarters of I and with e(at)-1: the left side is always smaller than the right side with C = 1. Lemma 1 of [C11] for Theta = 1, G = B, r = 0: reduces to Lagrange interpolation, constant (12e)^p. Lemma 2 of [C11] fails if x is not injective on Gamma* (then mu_r does not tend to 0); this is assumed.

## 7. Issues with the complete text of every fix

**F1 ([C9], proof of Theorem Z, Step 3; to be fixed, no consequence).** "in different cells >= 1/2 > m^3/|x|" is wrong by S_1/D (the same slip as F1 in [A67]). *Replace by:* "if y does not lie in the cell C_nu of x, then |y+nu| >= 1/2 and |x+nu| <= S_1/D <= 1/4, so |x-y| >= 1/4 > m^3/|x|, because |x| >= 2D_0 >= 10^4 M^3".

**F2 ([C8], Theorem Y; to be fixed).** SB requires lambda <= 1. *Add at the beginning of Section 6:* "We may assume lambda <= 1: if lambda > 1, then for |x| >= r_0 and large M no point y of the set satisfies sigma M/|x| < |x-y| < lambda, so the hypotheses and the clusters do not change if lambda is replaced by 1."

**F3 ([C8], Theorem Y, third condition; interpretation).** If the blocks have the mass M^{1/20}/i for all i <= e^{M/400}, then abs(E) is of the order M^{21/20}, and the third condition fails; so long chains are not covered as the theorem stands. *Replace the third condition by* "(1+|E cap (-Cr_0,0)|)(1+|Sigma cap (-Cr_0,0)|) <= M^{1/4}, C = 2C(sigma) with the constant of Theorem X". The proof does not change (E_0, Sigma_0 lie in (-2R,0)).

**F4 ([C10], proof of Theorem Q, and [C11], Section 4: the boundary point; to be fixed, no consequence).** A point x_g in (-D_0,-D_0+1/2] belongs to the scale D_0/2, its cell would be deleted; and a shift by at most 1 need not avoid this. *Replace "(If D_0 lies within 1 ... into a gap.)" by:* "Let x_1 be the largest point of Lambda_1 in (-infinity,-D_0], and P = x_1+lambda_0/2. No cell contains P, and the cells on the left of P are those of the points x_g <= -D_0. In the definition of f' the point -D_0+1/2 is replaced by P. (Lambda_1 is relatively dense, so P lies in [-2D_0,-D_0+1] for large D_0.)"

**F5 ([C10], [C11], "Meaning"; to be fixed, interpretation).** The windows are fixed while M -> infinity. For r >= 1 this excludes every far content (Theorem T1 in 3.3). *Replace the first sentence of "Meaning" in [C11] by:* "For sets near a lattice ([C9]) or near a cut-and-project set with fixed compact windows the bound wanted in N130 holds up to logarithms. For r >= 1 even condition 2. can be dropped. Combs over a quasicrystal with a Gaussian window are near sets of this kind only for windows of the radius about (M/pi)^{1/2}; they are not covered." *In [C10] delete the sentence "so Theorem Q would be the second half of a proof for general sets, if such a structure theorem were available", or add:* "for windows of the size c M^{1/2}, which is not proved here".

**F6 (all texts; interpretation).** The bound for log_2 X excludes heavy tails; mention it in the headings, or drop it by Section 8.

**F7 (cosmetic).** (a) [C8]: the function a is in C^{N-1}, N = ceil(20M), not C^infinity; the letter a is also the integer in C_9 = 2^{a+1} (say: the least such integer); n = M^{1/20} in Section 6 need not be an integer, read "n >= 1 real". (b) [C11], Lemma 1: "N_i >= p^2 large" means N_i >= 6p. (c) [C11], Prop. 3: H_D, Q_D, eta_1, c_* are taken with 2 sigma in both applications; say this at the beginning of Section 3. (d) [C8], [C9], [C11]: F3 of [A67] (Q-Q up to null sets) applies to [C8], too.

## 8. Do 7.1, 7.2, 7.3, E1 of [A67] simplify these texts? Strengthenings (mine, not audited)

*Short answer.* 7.1 (Lemma E): yes, one lemma replaces the last steps of Y, Z1, Q1, Y2; the sharper form 8.1 improves the logarithms. 7.2: its device removes X from [C8] (8.2), but does not shorten the proof. 7.3: not needed in [C9], [C11], because of the factor D/y (Section 1). E1: contained in Theorem X with 8.1. Moreover 3.3 replaces most of [C10], [C11], and Theorem Z contains S, T, U of [C6] (8.4).

**8.1 (Lemma E', replaces Lemma E).** *For 0 < c_2 < 1 there is c_3 > 0 with the following property. Let f in L^2(R), gamma > 0. Suppose that for a sequence M -> infinity there are R_M >= 1, a function F_M with the level c_2M with sets E_M, Sigma_M in (-2R_M,0), and numbers b_M >= |Sigma_M|, such that F_M -> gamma f in L^2, b_M -> infinity and (1+log R_M)(1+|E_M|) b_M log^2 M <= c_3 M. Then f = 0.*
*Proof.* Let M' = c_2M, a = 1+|E_M|, b = b_M, J = 3+2log R_M. As in Lemma E, (T1) of Theorem 1 holds. For large M, J log(2+M') <= 3(1+log R_M) log(2+M') <= c_0M', and J a b log^2(2+M') <= 4c_3M <= c_0M' if c_3 = c_0c_2/4. So there are w_M with 1-e^{-c_1M'} <= w_M <= 1 on |x| <= c_1M'/b_M and int_{-b_M}^{b_M} |(w_MF_M)^|^2 <= e^{-2c_1M'}. As b_M <= c_3M/log^2 M, we have M'/b_M -> infinity and w_MF_M -> gamma f. Since b_M -> infinity, f^ = 0 on every bounded interval. []
*Consequences.* (i) (b_M = |Sigma_M|+omega_M, omega_M -> infinity slowly.) For f not 0 there are c_f > 0, M_f such that for M >= M_f: in Z1 (1+|E|)(1+|Sigma|) >= c_f M/log^3 M; in Z2 the minimum of c'M^{1-4 theta} and c_f M/log^3 M; in Y2 >= c_f M/(log^2 M log r_*(M)). In W, Y, Q1 the condition "<= M^{1/4}" may be replaced by "= o(M^{1/2}/log^2 M)"; if n, 1/lambda and the constant K in the masses K/i are bounded, by "= o(M/log^3 M)", with r_0 = (M/lambda)^4.
(ii) (b_M = b.) If a, b -> infinity, no constant depends on f: for sets near a lattice question (a) holds with e^{C ab log^3(ab)}, C absolute, the same logarithms as in Corollary 3 of `one-sided-distribution-3`.

**8.2 ([C8] without the condition on X).** *Theorem X holds for all E, Sigma in R_-, with the level M/70.* *Proof.* Notation of [C8], a fixed pair (Phi,Phi') in N x N. Let e_i be the integral of |K-A_t|+|X_{D_i}A_t| over good t in T_i, s <= C_9D_i, plus the same for B_s; m_i = int_{T_i} mu_t + int_{T_i} mu'_s; k_i = int_{X_i} int_R |K-A_t| dsdt + int_{X_i} int_R |K-B_s| dtds. Then sum e_i <= e^{-0.29M}, sum m_i <= C_M, sum k_i <= C_M e^{-M}.
*Prop. 5.* |beta^i|, |tau^i| <= Lambda_2 2^{-(i-n)}, and the last term of the telescoping tends to 0. So the form is <= eta_n = 12 Lambda_2^2 sum_{i>=n} 4^{-(i-n)}(e_i+e^{-1.1M}m_i), sum eta_n <= e^{-0.23M} (as in 7.2 of [A67]).
*Prop. 6.* Both integrals for n are <= a_n := C_M e^{0.01M}(eta_n+e_n+k_n+e^{-1.1M}m_n), sum a_n <= e^{-0.2M}.
*Prop. 7.* The displayed bound of its proof gives int_{X_{m+a}} |B_s(t)| ds <= H_m/D_m for all |t| <= 2D_m, with H_m = C_M e^{0.008M}(a_m+k_m+k_{m+a}+e^{-0.22M}m_{m+a}), sum H_m <= e^{-0.19M}.
*Prop. 8.* Let q_m be its left side, m >= a. (i) The part l >= m+a is <= sum_{j>=m} (D_m/D_j)H_j plus differences K-A_t, K-B_s; as D_m/D_j = 2^{-(j-m)}, the sum over m is <= 2 sum H_j + C_M e^{-M}. (ii) The good s with m-a <= l < m+a: the sum over m is <= 2a sum a_l + C_M e^{-M}. (iii) Hoelder's inequality also for the sums over m and l: (C_M e^{0.001M})^{0.47}(e^{-0.18M})^{0.53} <= e^{-0.09M}. So sum_{m>=a} q_m <= e^{-0.08M}.
*Prop. 9.* Hoelder also over m: sum_{m>=a} int_{X_m} int_{-inf}^{D_{m-a}} |A_t| <= C_M e^{0.001M} e^{-0.036M} + e^{-0.08M} <= e^{-0.034M}, uniformly in (Phi,Phi').
*Prop. 10.* Hence sum_{m>=a} int_{X_m} int_{-8D_m}^{5d_m/8} G(t,xi) <= e^{-0.033M}, d_m = D_{m-a} (first the sum over m, then the integral over v; b <= d_m/8). With w_m = chi_m f 1_E and phi_* = 2*1_{[-7.4D_m,3d_m/8]}*k_*, parts (i), (ii) give sum_m int_{-7D_m}^{d_m/4} |w_m^|^2 <= e^{-0.032M}.
The supports of w_m, w_{m'}, m' >= m+2, have a distance >= 2D_m-b >= R. Take k >= 0, int k = 1, k^(x) = 0 for |x| >= R, int_{|xi| >= R_*/8} k <= e^{-2M}, and phi = 2*1_{[-3.5R,R_*/8]}*k: phi >= 1 on [-3R,0], phi <= 2, phi <= 2e^{-2M} outside of [-4R,R_*/4], which lies in [-7D_m,d_m/4]. For even and for odd m the cross terms vanish; so int_{-3R}^0 |sum w_m^|^2 <= 4e^{-0.032M}+4e^{-2M}, and Prop. 10 holds with e^{-0.015M}. The end is as in the text: e^{-M}+5e^{-0.015M} <= e^{-M/70}. []

**8.3 ([C9], [C10], [C11] without the condition on X).** The number of the scales with full cells is not needed (Section 1: sum of D/y). The other use of X is condition 4. of NL in Theorem J and Prop. 8 of [C3]; it can be dropped by A1 in `n130_C3_audit_hostile.md` (Theorem J with the same F, Prop. 8' with e^{-0.3M}), which I checked in [A67]. So Theorems Z, Q, Y1 and Corollaries Z1, Z2, Q1, Y2 hold for all E, Sigma in R_-. For r >= 1 A1 is not needed (T1).

**8.4 (what is contained in what).** (a) LB(M,r_0,sigma,c) of [C6] implies |E cap [-2D,-D]| <= (D+2)cM/D + (cD/M)(2.1 sigma M/D) <= 4cM for D = 2^i >= r_0 and small c <= c(sigma). So Theorem S follows from Theorem Z, applied with 2r_0 (take F/9 in place of F), and T, U follow from Z and 8.1. For a paper Theorem Z alone is enough, with Sections 2-6 of [C6] as its first part. From Sections 7-9 of [C6] only two arguments are used in [C9] and have to be moved there: the almost orthogonality in the proof of Prop. 8, and Step 3 of Theorem S (with F1).
(b) E1 of [A67]: a block contains at most 2D/lambda clusters of a length <= K/(D log D), so its mass is <= 2K/(lambda log D) <= c lambda/n if log D >= 2Kn/(c lambda^2). So E1 follows from Theorem X and 8.1; no regularity of the distribution is needed. (c) Theorem V is the case without bad windows of the common form in Section 5.

**8.5 (Theorem Z with a positive proportion of light cells).** *Let sigma >= 1, 0 < kappa <= 1. There are eta = eta(sigma,kappa) > 0 and M_0 such that Theorem Z holds, if 2. is replaced by: for D = 2^i >= r_0 and every interval I in [D/2,4D] of the length eta D, at least kappa eta D of the integers nu in I satisfy |E cap C_nu| <= c_*(2 sigma)M/(2D), and the same for Sigma.* (Then the blocks may have masses of the order M.)
*Proof.* Let b_0 = 4e/kappa, eps_1 = 10^{-4}/log b_0, p = ceil(eps_1M), T_0 = 4+2log b_0+1/eps_1, eta = eps_1e^{-T_0}/(20800 pi sigma^2). In Prop. 1 of [C9] take I_nu = [nu,nu+eta D]; now g >= kappa eta D, q >= kappa eta D/(2p), so sum |l_j^t(nu)| <= (4p/kappa)^{p-1}/(p-1)! <= b_0^p, and the factor in (2.2) is (3p/kappa)b_0^{2p}. Since b_0^p <= b_0 e^{0.0001M} and (T_0-1)p >= M+(3+2log b_0)p, all estimates in Props. 1, 2 and in Section 4 remain true with b_0^{3p} in place of e^{5p} and b_0^{2p} in place of e^{3p}. In Step 1 no counting is needed; the light cells are light for (sigma,M) and for (2 sigma,0.58M). []
This agrees with the numerical model in Section 6 (half of the rows full). So near a lattice only sets that fill a fixed proportion of the hull in almost all cells of an interval of the length eta D, as combs do, can carry far content.

## 9. The question of the sheet; novelty; what was not checked

**(1) Does this answer question (c)?** Not in general. What is settled by these texts: *let 1/p+1/q < 1, and let f have majorants O(e^{-eps x^p}), O(e^{-eps x^q}) in distribution on R_-. If for a sequence M -> infinity the exceptional sets at the level e^{-M} (measures <= C M^{1/p}, C M^{1/q}) can be chosen such that their parts beyond M^3 lie within M^{1+theta}/|x| of Z, 0 <= theta < (1-1/p-1/q)/4, theta <= theta_0, then f = 0* (Corollary Z2). The same near alpha(Z+beta), alpha^{-1}(Z+gamma), and, trivially (T1), near fixed cut-and-project sets.
*Still open for (c):* (i) exceptional sets that are near no lattice: clusters of all sizes between sigma M/|x| and 1, very many pieces per cluster, heavy blocks on a base that is not a lattice; (ii) finite unions of cosets or of different lattices; (iii) cut-and-project sets with windows of the radius about M^{1/2} (combs over quasicrystals with a Gaussian window). Text 8 gives for arbitrary bases with separated clusters only products <= M^{1/4} (or o(M^{1/2}/log^2 M) by 8.1) and light blocks beyond exp(M^{1/2}); so it gives (c) only for 1/p+1/q < 1/2 and only for sets with this structure. For general sets no case of (c) is known.
For question (a): near a lattice e^{C ab log^3(ab)} (8.1). All final theorems (Y, Z1, Z2, Q1, Y2) depend on N134 through Theorem 1 of `one-sided-distribution-3`; Theorems X, Z, Q, Y1, T1 do not.

**(2) Novelty and credit (short search, 30 December 2026).** No theorem of the type of X, Y, Z was found. To be quoted: Lev and Olevskii, Invent. Math. 200 (2015), 585-606: a measure on R with uniformly discrete support and spectrum lives on finitely many translates of a lattice. So there is no measure with support in Lambda_1 and spectrum in Lambda_2 (r >= 1, fixed windows); T1 is a one-sided, quantitative form of this fact, and it explains why the case r >= 1 is degenerate. Lemma 1 of [C11] is the dual form of known Remez inequalities for discrete sets (Yomdin, Israel J. Math. 186 (2011), 45-60, and earlier work quoted there); quote it, do not claim it as new. Lemma 2 of [C8] is the usual proof of Remez-type bounds by interpolation at quantiles. For thin sets see the remark on Shubin, Vakilian, Wolff in [A67], Section 8.

**(3) Not checked.** The proofs in [C3] except Steps 1-4 of its Section 7 (and A1), Theorem 1 of `one-sided-distribution-3`, N134. The remark in [C10], [C11] that r_*(M) is a power of M for algebraic lattices (plausible, not used in the theorems). The numerical models are illustrations. T1 and Section 8 are mine and need an own check before they are used.
