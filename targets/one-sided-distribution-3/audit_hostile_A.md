Curated by Paata Ivanisvili

# Hostile audit of N130, target one-sided-distribution-3 (constructor_A.md, md5 71fa77f3ce79f9cbbd6a5868704b7949)

Started: see n130_audit_started.txt. Programs: n130_audit_code/. I did not open n130_blind_reconstruction.md or blind_statements_A.md.

## 0. Verdict

| claim | verdict |
|---|---|
| Theorem 1 (both conditions in distribution; J scales of E, or N pieces of Sigma) | **VALID** |
| Theorem 2 (question (c) if one exceptional set has <= M^kappa scales or <= e^{M^kappa} pieces) | **VALID** |
| the example after Theorem 2 (left tail O(exp(-(log R)^A)), A > 1/delta) | **VALID** |
| Corollary 3 (question (a) up to log^3(ab) under a stretched-exponential left tail) | **VALID** |
| Remark 14 (a), (b) | **VALID** |
| Section 9, statement (S) and its proved cases | VALID WITH FIXES (Issues 3, 4; two sentences to add) |
| header and proposed sheet text (Section 13) | VALID WITH FIXES (Issue 1: the words "exceptional set at the level e^{-M}" need the bound on the measure; Issues 2, 5, 6 cosmetic) |

I found no fatal error, no gap in a proof, and no function that contradicts a statement. All results depend on Corollary B of N134 (verified in the project; I read its proof again and found no error). N130 stays *partial*: (a), (b), (c) in general are open, and the target says so.
The three points that decide the validity, with my own derivation, are in Section 6; the five points of my task are answered in Sections 2, 3, 4, 7, 8.

## 1. Log of the steps

* 19:21 PT First complete reading of the target and of its source (targets/semi-one-sided-7/constructor_A.md, md5 9caeda4cb7d8e2bb286d7161f1771861) with recomputation by hand of every displayed inequality. No fatal error so far. Quotation (N) = Corollary B word for word.

* 19:25 PT Programs: constants.py (all numerical constants of Sections 4-7 in ball arithmetic: all hold; C_0 = 68 is enough in Lemma 9); contour.py (the shifted-contour formula of Prop. 5 for an explicit g, M = 1, N_0 = 8, three points, 30 digits: both sides agree to 1e-13 or better; (4.2) at 4000 random points of the upper half-plane: largest quotient 0.54).
* First wording issue (not in the proofs): in the proposed sheet text, "Consequences (1)", and in the header, the words "exceptional set at the level e^{-M}" are used without the bound |E| <= K M^{1/p} (|Sigma| <= K M^{1/q}). Without it the sentence is false as it stands: E = R_- is one interval. To be fixed (text below).

* 19:28 PT head_lemma_test.py: the quoted statement (N) tested on the exact extremal problem (N = 160, arcs and heads at 1-4 scales, 9600 configurations with hill climbing): log(|h^(N)|/rho) <= 0.91 (n+1+beta log(1/rho)) in all of them; no sign of growth with the number of scales. N134 itself has passed its two checks (targets/semi-one-sided-7/AUDIT.md); I also re-read its proof of Theorem A and Corollary B line by line: no error found.
* Literature: first web searches; nothing that contains Theorem 1 or 2 (details in Section 10).

* 19:33 PT bookkeeping.py: 278 steps of the process of Section 6 on a grid with random dust at several scales: no violation (gain of int D at least 2.5 times gamma u_k B/3; sum u_k at most 0.40 of the bound). prop5_mechanism.py: Prop. 5 on outer functions g (the extremal case), M = 24: at the typical points log|P^|+M <= 3.3 (u <= 4), far below 15u, while it reaches 24 at atypical points. families.py: Gaussian, chirp, Hermite functions, shifted Gaussians with gaps, one-sided exponential: ab/M >= 0.24 for all that have mass at the corner; no candidate for a counterexample.
* Second wording issue: "at most 2^J intervals" in the header is correct only for J >= loglog M (exact form with proof below).

## 2. Point 1: the use of Corollary B of N134

**Quotation.** Statement (N) in Section 4 is Corollary B of targets/semi-one-sided-7/constructor_A.md (md5 9caeda4c...), word for word: h in H^2(D), ||h||_2 <= 1, at most n nonzero coefficients among the first N,
|F| >= 1 - beta (normalized), int_F|h|^2 <= rho^2, 0 < rho <= 1. There is no restriction on beta in Corollary B, so the free parameter beta of Lemma 4 is allowed (beta <= 1/(2C_A) is only needed later, to keep a positive exponent).

**Where it is used.** Only in Lemma 4; Lemma 4 is used only in Proposition 6 (once for every occupied column) and in Lemma 9, case (T2). I checked the hypotheses at each place.

* *Modulation.* For xi_0 <= -s the function e^{-2 pi i xi_0 x}P has the transform P^(xi + xi_0). Its values at xi < 0 are values of P^ at points < xi_0 <= -s. So only the half-line on which P^ is known to be small is used, the set
  Xi - xi_0 still has measure <= B, and |P|, E' do not change. Correct.
* *Periodization.* P_1 = P 1_{E'} is in L^1 because |E'| <= a' < infinity. With omega = eps v, eps = beta/(2a'), 1 < v < 2, the substitution xi = q omega gives the weights X sum q^{-2} and eps^{-1} sum q^{-1} over X/2 < q < X, X = xi/eps. I computed again: they are
  <= 3 and <= 2/eps. The three Markov events have total probability <= 3/4. The image of omega E' in R/Z has measure <= omega a' <= beta. The set M of the remaining negative frequencies is finite (at most 16a'B/beta elements), so N is finite and h is in H^2.
* *The number rho.* rho^2 = 3 delta/2 <= 3/4, because delta <= 1/2 is assumed. ||h|| <= ||G||/4 <= 1. The coefficient of index N is G^(0)/4, and among the coefficients of index < N at most #M are not zero. So all hypotheses of (N) hold.
* *Cut-offs.* In Prop. 6 the function is P^H = e^{-4 pi X H}e^{-2 pi H x}theta_X g. It is supported in [-2X,-X/2], |P^H| <= |theta_X g| <= |f|, so its norm is <= 1 and it is small off E' = E cap [-2X,-X/2] **on the whole line** (it vanishes on x >= 0, where f is
  unknown). This is the point where the one-sided hypothesis on f becomes a hypothesis on R, as (N) needs it. The bound delta >= e^{-2M}, needed for delta^{-C_A beta/2} <= e^{C_A beta M}, is the condition tau >= e^{4 pi X H - M}; Lemma 10(b) provides it.
* *Lemma 9.* F = theta_Y f vanishes on x >= -Y/2 and |F| <= |f|; so the same remark applies with E' = E, s = 0, B = 2b. Correct.

**Source.** N134 has passed a hostile audit and a blind reconstruction (AUDIT.md of 29 December, 17:26 PT). Since everything here depends on it, I read Sections 4-9 of its report again: Lemma 1(b) (choice of the cuts), (6.4)-(6.9), Lemmas 3-6, the end of the proof
and Corollary B. I found no error. head_lemma_test.py (exact extremal values, N = 160) gives log(|h^(N)|/rho) <= 0.91(n + 1 + beta log(1/rho)) in 9600 configurations.
**Result for point 1: no objection.** The words "under audit" in the ledger can be replaced by "verified".

## 3. Point 2: counting of scales and pieces

* **(6.a), (T1).** Column i is [-2X_i,-X_i/2], and X_i/2 >= X_*/2 > a, so it lies in the union of the D_j = [-2^{j+1}a,-2^j a), j >= 0. If |E cap column i| > 0, some D_j with |E cap D_j| > 0 meets it, and then 2^{j-1}a < X_i < 2^{j+2}a. An open
  interval of length 3 on the log_2 scale contains at most 3 of the numbers X_i = 2^i X_*. So #I <= 3(J_E(a,infinity) - 1). Correct, also if E moves with M: M is fixed in Theorem 1 and all constants are absolute.
* **(6.a), (T2).** X_I < 2T if I >= 1, a D_j that meets a column i <= I has 2^j a < 4T, and at most two j have T < 2^j a < 4T. So #I <= 3(J - 1 + 2) <= 6J. If T < X_*, then I = 0 and #I <= 1. Correct.
* **Null sets, infinitely many pieces.** Only the measure of E in a column is used, and only through (6.b) (if it is 0, the piece costs nothing) and a_k'. The number of pieces of E never enters in (T1). For A in the complement of I, sum_{i in A}P_i = phi f
  with 0 <= phi <= 1 and phi = 0 almost everywhere on E, so the norm of the *sum* is <= e^{-M}, for any number of empty columns. Correct.
* **-infinity.** In (T1), J finite means that E is bounded up to a null set; then ||F|| <= e^{-M}. If E is unbounded in measure, (T1) cannot hold and nothing is claimed. In (T2) E may be unbounded; F need not be small, and the text does not say so: Lemma 9 bounds
  only its negative frequencies. I derived Lemma 9 again: f^ 1_{R_- \ Sigma~} has norm <= e^{-M}; the rest f_2^ lives on Sigma~ and on [0,infinity); outside the R-neighbourhood of this set the convolution with the transform of theta_Y uses only |t| >= R and is
  <= e^{-N_0}/(pi N_0); the neighbourhood has measure <= b + 2NR + R <= 2b with C_0 = 68. Then Lemma 4 gives the loss C + C sqrt(abM) <= M/400. Correct.
* **The region (-X_*,0).** E is arbitrary there and is not counted; Section 7 uses only that f_in vanishes on (-infinity,-X_*), at the cost e^{C kappa ab}. Correct.
* **"At most 2^J pieces" (header).** (T2) asks J >= J_E(a,T), and for N pieces one only knows J_E(a,T) <= 2 + log_2^+(C_0 N M log(2+M)/(ab)). So N <= 2^J is not literally sufficient. The following exact form is true; I suggest to add it as a remark.

  *Remark (number of pieces). There is an absolute C_3 such that, if Sigma is contained in N intervals of total length at most b, L = log(2+M), J' = C_3(log(2N) + log(3+L)), and J'L <= c_0 M, J'abL^2 <= c_0 M, then (1.1) implies (1.3).*
  Proof. Let a' = max(a, c_0 M/(J'bL^2)). Then |E| <= a', J'a'bL^2 <= c_0 M, and T/a' = C_0 NML/(a'b) <= (C_0/c_0)NJ'L^3. So J_E(a',T) <= 2 + log_2(C_0/c_0) + log_2 N + log_2 J' + 3 log_2^+ L <= J', if C_3 is large, because v = log(2N) + log(3+L) >= 2,
  log_2 N <= 2v, 3 log_2^+ L <= 5v, log_2 J' <= log_2 C_3 + v. Theorem 1 with a' in place of a gives (1.3), which contains only b. []
  So "at most 2^J pieces" is correct (with other absolute constants) if J >= loglog(3+M). In Theorem 2, J is a power of M, and there is no problem.

## 4. Point 3: order of the constants, dependence of M_0 on f

*Order (consistent, no circle):* C_A (N134) -> C in Lemma 4 -> C_2 in Prop. 6 -> eps_1 (Lemma 10: C eps_1 <= 1/1200) -> c_0 (Lemma 10: C(c_0 + (c_0/eps_1)^{1/2}) small, beta_k <= 1/(2C_A); Lemma 9; C kappa ab <= M/250 in Section 7; "M large" in Prop. 12 and Section 7).
C_0 = 68 is chosen separately (only |Xi| <= 2b in Lemma 9), c_1 = 10^{-5} at the end. eps_1 and c_0 do not depend on N, J, a, b, f.

| statement | threshold for M | depends on f? |
|---|---|---|
| Theorem 1 | none in the statement; J >= 1 and (1.2) give log(2+M) <= c_0 M, hence M >= M_0(c_0) | no, absolute |
| Theorem 2 | M_k >= M_0 for which a >= 1, the majorants are <= Ce^{-eps t^p} for t >= a, and (1.2) holds with J = C'M^kappa | yes (norm, constants in O(.), K, kappa, eps); harmless, because only a sequence M_k -> infinity is needed and f is fixed |
| Lemma 13 | limit k -> infinity for fixed f; c_1 absolute | no uniformity is claimed or needed |
| Corollary 3 | a, b large, depending on the tail constant of f and on C; C = 32/(c_0 kappa) itself does not depend on f | order correct: first C, then the sequence (a_k,b_k) |
| Section 9, "all large M" | negation of "for a sequence M_k" | threshold depends on f, K, kappa; correct as stated |

In Theorem 2 the normalization ||f|| = 1 replaces M_k by M_k + log||f||; the text treats this correctly (kappa slightly larger, 2K). In Corollary 3 both variables tend to infinity independently; J <= (4/kappa)log(ab) and log(2+M) <= 2 log(ab) are uniform in this limit. Correct.

## 5. Table: step - what I checked - result

| step | what I checked | result |
|---|---|---|
| Symmetry remark | g = conj(f^) has g^ = conj(f); (1.1), (T1), (T2) go over; the conclusion is then (1.3) for f^ with a in place of b | correct |
| Lemma 1 | sign: \|e^{-2 pi i x zeta}\| = e^{2 pi x Im zeta}, so g^ is analytic in Im zeta < 0; factor e^{2 pi A eta}; Jensen for G in H^2 of {Im < -h}, then concavity of log for log q; D in L^1 + L^infinity makes P_eta D finite | correct |
| Lemma 2 | sum l_k <= 1/2; k <= r factors at most 1/e; r >= N_0; the bound min(X, 1/(pi\|zeta\|)) near 0; \|e^{-2 pi i x zeta}\| <= 1 for x <= 0, Im zeta >= 0 | correct; numerically for M <= 1000 at 15000 complex points |
| Lemma 3 | (a) with 3/gamma; (b) monotone and continuous; (c) | correct |
| Lemma 4 | Section 2 above; (4.3): 4 sqrt2 sqrt(3/2) = 6.93 < 7; last step uses \|Xi\| <= B only | correct |
| Prop. 5 | representation and direction of the contour shift (also numerically, contour.py); decay in the strip; cone estimate; leak of xi >= -S_X/4: 1.1M*24 eta/(pi S_X) = 0.021 X eta/kappa; Minkowski with a contour whose shape does not depend on xi; far part: exponent -2.03M | correct |
| Prop. 6 | delta >= e^{-2M}; delta <= 1/2 from e^Lambda tau <= 1; multiplication by e^{4 pi X H} | correct |
| Prop. 7 | W in H^2(upper half-plane), 4 tau^2 + tau^2 = 5 tau^2; y = X/(240000 pi kappa); both exponents M/100 | correct |
| Prop. 8 | P = e^{4 pi X H} e^{2 pi H x} chi° P^H; e^{2 pi H x}chi° has the transform chi°^(t + iH); 75.3 kappa <= 80 kappa; S_X >= 24 R_X | correct |
| (6.a)-(6.c), Lemma 9 | Section 3 above | correct |
| Lemma 10 | A_u decreasing and right-continuous in u, so the minimum exists; gain; the sum; Cauchy-Schwarz with r <= 6J, sum a_k' <= 2a; 2 pi < 7 | correct; also simulated |
| Prop. 11 | half-lines -S_X/4 -> -S_X/3 -> -S_X/2 >= -S_{X+}/4; leak 0.55 u_k; growth e^{8 pi X^+ y_k} <= e^{4 pi u_k/gamma}; 10 <= 16 | correct |
| Prop. 12 | Prop. 7 is applied to Q^H on the line H, then Prop. 8; exponents -0.975 and 0.0025; #I + 1 <= 7J | correct |
| Section 7 | sigma, eta, X', l; harmonic measure of R_- from xi - i eta for all xi <= 6 eta; the case "no i*"; S_X >= 1.5*10^5 kappa eta for X < 4X' | correct |
| Lemma 13, Theorem 2, example, Cor. 3 | Sections 4 and 8 | correct |
| Remark 14 (a), (b) | (a_k')^{1/2} <= sum of \|E cap D_j\|^{1/2} over the D_j that meet the column, every j occurs at most 3 times; J <= m + 1 in (b) | correct |
| Section 9, statement (S) | correct after two additions (issues 3 and 4 below) | to be made precise |
| Section 11 | the programs code_A/ are not in the shared folder | not checked; replaced by my own programs |

## 6. The points that decide the validity (own derivation)

**D1. One column: why one height controls the whole contour.** Let g = 0 on x < -2X, |g^(xi - iH)|^2 <= q e^{2D} for xi < -s, int q <= tau^2, and P = theta_X g = chi_X g. For every xi and every profile eta(t) >= eta_0 > 0,
P^(xi - iH) = int g^(xi + t - i(H + eta(t))) chi_X^(-t + i eta(t)) (1 - i eta'(t)) dt, and |chi_X^(-t + i eta)| <= 4X e^{1 - lambda X|t|} in the main part, because chi_X lives on x < 0. Take eta(t) = u/X + gamma|t| and y_0 = u/(gamma X). Then eta/gamma = y_0 + |t| >= max(y_0,|t|), so by Lemma 3
  P_eta D(xi + t) <= (3/gamma) P_{eta/gamma} D(xi) <= (3/gamma) (eta/(gamma y_0)) P_{y_0} D(xi) = (3/(gamma u)) P_{y_0}D(xi) * X eta.
So the single condition 3P_{y_0}D(xi) <= gamma u gives P_eta D <= X eta at **all** points of the contour. With the growth 4 pi X eta and the leak <= X eta/2 the total exponent is <= 15 X eta = 15u + 15 gamma X|t|, and 15 gamma = lambda/2 is beaten by the decay of chi_X^. For fixed t the
function xi -> P_{eta(t)} q_1(xi + t) has integral int q_1, because eta(t) does not depend on xi. Minkowski gives the norm <= C kappa e^{15u} tau on the good set. This is Prop. 5. The cone needs gamma of the order lambda, that is 1/log M; this is one source of the logarithms.
*What could fail and does not:* the sign of the shift (downwards, where g^ is analytic, and then the argument of chi_X^ has imaginary part +eta >= 0, where (4.2) holds); the convergence at |t| = infinity ((4.2) for |zeta| > N_0/(lambda X)); points where D = infinity (null set, D in L^1).

**D2. From one column to the next.** Let y = u/(gamma X). After P has been subtracted, g^+ lives on x >= -2X^+ with X^+ <= X/2. Going down by y costs in the logarithm of the modulus: growth 2 pi (2X^+) y <= 2 pi u/gamma; exponent: P_y D <= u + (P_y D - u)_+; unknown half-line [-S_X/3, infinity) seen from
xi < -S_X/2: 1.1M * 6y/(pi S_X) <= 0.28 u. All of this is O(u/gamma). The next column needs its estimate only for xi < -S_{X^+}/4 <= -S_X/2, because S_X is proportional to 1/X; so the loss of half-line is harmless. The integral of D decreases by int min(P_y D, u) >= gamma u B/3 if u > 1, because
u is minimal with |{3P_y D > gamma u}| <= B. Therefore sum u_k <= r + 3Mb/(gamma B) and the total loss is
  C( J kappa + kappa^2 Mb/B + sum_k (a_k' B M)^{1/2} ) <= C( J kappa/M + eps_1 + (J ab kappa^2/(eps_1 M))^{1/2} ) M,   B = kappa^2 b/eps_1,
where the last term is the N134 step with the best beta_k. This is a small multiple of M exactly under the two conditions (1.2). I see no hidden dependence on the number of empty columns, on the ratio of consecutive X_(k), or on the shape of Sigma.
The unknown part of f on x > 0 and the inner columns enter only through ||f|| <= 1.

*Consistency check of the scaling.* If E' and Xi are intervals of lengths a', B, then P^ is entire of exponential type, and the two-constants theorem in the slit plane gives exactly the loss C(a'BM)^{1/2} at the distance B from a half-line on which |P^| <= e^{-M} (level -M + C(a'M|zeta|)^{1/2}). So the loss used for one column has the right order, and
a function that uses n columns one after the other would need n(a'BM)^{1/2} of the order M, that is ab of the order M/n. This is what Theorem 1 excludes below cM/(J log^2 M); I see no heuristic construction that would beat this bound, so the statement is not "too good to be true".

**D3. Why the outer pieces can be removed on the whole of R_- (Prop. 7).** After Prop. 6 one knows P^ only for xi < -S_X/3, S_X = 400 kappa M/X. P is small outside E with |E| <= a. Let W = e^{2 pi i S_X x}P_+ in H^2 of the upper half-plane. At the height y the harmonic measure of E is <= a/(pi y), so
||W(. + iy)|| <= C e^{-M + Ma/(pi y)}, and the frequencies of P up to 2S_X are <= C exp(-M + Ma/(pi y) + 6 pi S_X y). With 6 pi S_X y = M/100, that is y = cX/kappa, the second loss is Ma/(pi y) = C kappa a M/X <= M/100 as soon as X >= C kappa a. This is the only place that forces the inner zone
|x| <= X_* = C a log M, and Section 7 pays for it with C ab log M <= M/250, which (1.2) allows. Without this step the pieces P_i would spoil f_in^ on (-S_X, 0); with it they do not.

## 7. Point 4: sharp test functions (families.py)

Theorem 1 does not say f = 0. It says that f has no mass in the box |x| <= c_1 M/b, |xi| <= b. Nonzero functions that satisfy all hypotheses exist, for example a Gaussian centred at (x_0,xi_0) with x_0, xi_0 >= C sqrt(M) (E = Sigma = empty set); its centre has x_0 xi_0 >= about M/pi and is outside of
all boxes of the theorem (c_1 < 1/pi). A contradiction needs a family with mass at the corner and J ab log^2 M/M -> 0. Values of ab/M for the best sets E, Sigma, M = 5, 20, 80:

| function | ab/M | J | remark |
|---|---|---|---|
| Gaussian e^{-pi x^2} | 0.24, 0.29, 0.31 (limit 1/pi) | 1 | no contradiction |
| chirp e^{-pi x^2(1+5i)} | 1.24, 1.50, 1.59 | 1 | f^ is wider; worse |
| Hermite functions, n = 10 | 1.03, 0.56, 0.40 | 1 | for n >> M: ab >= n/pi |
| Hermite functions, n = 60 | 4.42, 1.55, 0.71 | 1 | same |
| sum of 2^{-j} g(x + 10*4^j) (gaps, M scales) | 3.0, 12.4, 49.5 | 8, 28, 65 | many scales cost measure; ab ~ M^2 |
| e^{-x} on x > 0 | a = 0, b ~ e^{2M}/(2 pi^2) | 1 | allowed by the hypotheses (E empty), and the conclusion is true: the box has \|x\| <= c M e^{-2M}, mass ~ M e^{-2M} |
| f^ = xi^{n-1}e^{-xi} on xi > 0 (Sigma empty) | b = 0, a ~ e^{M/n} | 1 | conclusion: no mass of f^ at xi <= b if ab <= c M/log^2 M; true, since (eb/n)^{2n} <= e^{-cM} for these b |
| functions of item (i) of the sheet (Mellin cut-off) | 1/(2 pi^2) = 0.0507 | <= 2 | smallest value known to me; so for J = 1 the theorem is sharp up to log^2 M |

Consistency with item (iv) of the sheet (f = 0 on R_-, f^ <= e^{-psi} in distribution with int psi/(1+t^2) < infinity, f not 0): here E is empty and M/b = psi(b)/b -> 0 along a sequence, so the boxes shrink to the line x = 0, and Lemma 13 does not apply. For p, q > 1 one has M/b -> infinity, and both results
say f = 0. No contradiction.
**Result:** I found no function that contradicts Theorem 1, and no nonzero function that satisfies the hypotheses of Theorem 2.

*Is the most surprising step true? (far_piece.py)* Propositions 6, 7, 12 say that the far pieces of a hidden function have practically no negative frequencies. I tested this on a discrete model (Z_1024, x and xi in [-16,16)): for given E = [-a_1,0] + far pieces and Sigma = [-a_1,0] + far pieces I computed the function
with the smallest leak int_{R_- \ E}|f|^2 + int_{R_- \ Sigma}|f^|^2 + e^{-2M}||f||^2 for prescribed product with the corner state, M = 4.6 to 13.8. The piece P of f at x = -8 (width of E there 0.3) has norm up to 1.8*10^{-2}, but ||P^|| on xi < 0 is at most 0.6 e^{-M} in all 25 cases. For the width 0.6 it is up to
20 e^{-M} (M = 13.8), in accordance with a loss that depends on |E cap column|. The additional pieces of E and Sigma increase the overlap of f with the corner state by at most 0.08 (for example from 0.38 to 0.43 for M = 13.8). So the mechanism of the proof is visible already for these small numbers.

## 8. Point 5: Theorem 2 and question (c) of the sheet

* Same transform (e^{-2 pi i x xi}; irrelevant for (c), since eps > 0 is arbitrary), same definition of a majorant in distribution (sheet, "Precise restatement"), same hypotheses Phi = O(e^{-eps t^p}), Psi = O(e^{-eps t^q}), 1/p + 1/q < 1. The sheet does not write p, q > 1, but this follows from 1/p + 1/q < 1.
* The additional hypothesis is stated in the L^2 form int_{R_- \ E_k}|f|^2 <= e^{-2M_k}, |E_k| <= K M_k^{1/p}. This is the natural normalization: for E = {x < 0: |f| > e^{-M}} the majorant gives |E| <= C M^{1/p} and int_{R_- \ E}|f|^2 <= C M^{1/p} e^{-2M}, which is <= e^{-2M'} with M' = M - C log M.
  So Theorem 2 can also be applied to the level sets of |f| and |f^| themselves.
* With a = K'M^{1/p}, b = K'M^{1/q}: J ab log^2(2+M)/M <= C M^{kappa - delta} log^2(2+M) -> 0; M/b = M^{1-1/q}/K' -> infinity needs q > 1, b -> infinity needs q < infinity. Correct, and by symmetry for (ii), (iv).
* Theorem 2 is a conditional answer to (c). The condition on one exceptional set does not follow from the hypothesis on |f| alone: put the mass 4^{-j} on 3^j small intervals of total length j^{1/p - 1}, all these intervals (for all j) in different dyadic scales. Then |f| is majorized on R_- by
  O(e^{-eps t^p}), but every set E with int_{R_- \ E}|f|^2 <= e^{-2M} has at least e^{cM} pieces and occupies at least e^{cM} scales. (Whether such an f can have a small f^ on R_- as well is the open question.)

## 9. Issues (none is fatal; none concerns the proofs of Theorem 1, Theorem 2, Corollary 3)

**Issue 1 (to be fixed: header and proposed sheet text, "Consequences (1)").** "The exceptional set at the level e^{-M}" is not defined there, and the bound on its measure is missing. If one reads it as "a set outside of which f is small", the sentence is false: E = R_- is one interval. Theorem 2 itself is stated correctly.
*Text for the sheet:* "(1) Question (c) has the answer yes if there are kappa < 1 - 1/p - 1/q, K >= 1 and a sequence M -> infinity such that for each of these M there is a set E in R_- with |E| <= K M^{1/p}, int_{R_- \ E}|f|^2 <= e^{-2M}, or a set Sigma in R_- with |Sigma| <= K M^{1/q},
int_{R_- \ Sigma}|f^|^2 <= e^{-2M}, that has positive measure in at most M^kappa of the intervals [-2^{i+1},-2^i), i >= 0, or is a union of at most e^{M^kappa} intervals." In the header add after "the exceptional set of f at the level e^{-M}": "(a set E in R_- with |E| <= K M^{1/p} and int_{R_- \ E}|f|^2 <= e^{-2M})".

**Issue 2 (cosmetic: header, "at most 2^J intervals").** Correct only for J >= loglog(3+M), with other constants; exact statement and proof: Remark in Section 3 above. No influence on Theorem 2.

**Issue 3 (cosmetic: Section 9, statement (S), case of at most exp(M^delta/log^3 M) intervals).** If |E||Sigma| is extremely small, J_E(a,T) with a = |E| can be large. *Add:* "here we first replace a by max(a, M^{1-delta}/b); then ab = M^{1-delta}, and J <= C(M^delta/log^3 M + log M), so J ab log^2(2+M) = o(M)."

**Issue 4 (cosmetic: same place).** If the hypothesis concerns Sigma (few scales) or E (few intervals), Theorem 1 is used with f and f^ exchanged, and the conclusion is (1.3) for f^: int_{-a}^{a}|(w f^)^|^2 <= e^{-2c_1M}, w = 1 on |xi| <= c_1M/a. *Add:* "(in two of the four cases (1.3) is obtained for f^ with a in place of b;
this is also enough for (c), because M/a -> infinity)."

**Issue 5 (cosmetic).** Claim ledger and header: "N134, under audit" -> "N134, verified (targets/semi-one-sided-7/AUDIT.md)".

**Issue 6 (cosmetic: sheet text, "Proof in brief").** "A function that is small outside of a set of density << 1/log M and has no frequencies below -S": *better* "a piece P_i that is small outside of a set of measure << X_i/log M and has no frequencies below -S, S = C M log M/X_i, has practically no frequencies in [-S,2S] either".

**Issue 7 (cosmetic).** The folder contains no code_A/, so the numerical statements of Section 11 cannot be reproduced from it. They are not used in the proofs. My programs in n130_audit_code/ check the same constants (constants.py), Lemma 2, the contour formula and the bookkeeping.

## 10. The question of the sheet; novelty and credit

**(1) Does the theorem answer the question?** Not in general. The source (Nazarov 1992, p. 121; 1993, end of Section 2.3) says that for conditions on both half-lines a good analogue for decay in distribution was not obtained; the sheet asks for "a genuinely quantitative uniqueness theorem in this doubly one-sided setting", with (a), (b), (c) as examples.
Theorem 1 is such a theorem with both conditions in distribution, but it has an additional hypothesis on the shape of *one* exceptional set. Consequences: (c) is proved if for a sequence of levels M one of the two exceptional sets has at most M^kappa dyadic scales or at most e^{M^kappa} pieces, kappa < 1 - 1/p - 1/q; (a) is proved up to
log^3(ab) if one of the two left tails is O(exp(-R^kappa)); (b) is not touched. Open: (a), (b), (c) without this hypothesis, that is, the case in which for all large M both exceptional sets have more than M^kappa scales and more than e^{M^kappa} pieces. The status of N130 must stay "partial"; the target claims no more than this.

**(2) Novelty and credit.** I made five web searches (29 December 2026: one-sided uncertainty principle with sets of finite measure; one-sided Morgan theorem in distribution; Toeplitz kernels and sets of finite measure; one-sided problems in Fourier analysis; quantitative form of Nazarov's one-sided theorem). For two half-lines only the qualitative theorem on
sets of finite measure (Nazarov 1993, Section 2.5; quoted in Kulikov-Nazarov-Sodin, J. Math. Phys. Anal. Geom. 21 (2025)) was found; the lecture notes arXiv:2604.24900, Section 4.5, quote only two-sided results. The nearest recent work is B. Malman, arXiv:2310.20188 (and his talk "One-sided problems in Fourier analysis", Oxford, 2 June 2026): decay of f on a half-line forces local
integrability of log|f^|; no sets of finite measure and no second condition on a half-line. So Theorem 1, Theorem 2 and Corollary 3 are new as far as I can tell. Credit: the random periodization is Nazarov's, used through Corollary B of N134; Jensen's inequality and harmonic measure are classical; replacing D by (P_y D - u)_+ comes from
N134; new are the removal of whole columns from the far end, the cone contour with one height, and Prop. 7. The text says this correctly.

## 11. What I did not check

The constructor's programs (not in the folder); the heuristic remarks (H1), (H2) and the appendix with the history (not used in the proofs); the original paper of Nazarov (I used the quotations on the sheets). I did not try to improve constants, and I did not search systematically for functions that violate statement (S).
