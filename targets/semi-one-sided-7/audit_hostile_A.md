Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N134, target semi-one-sided-7)

Audited file: `targets/semi-one-sided-7/constructor_A.md`, md5 `9caeda4cb7d8e2bb286d7161f1771861`.
Started Tuesday 29 December 2026, 16:06 PT.

Provisional verdicts saved about 16:32 PT; verdict table in its present form 16:52 PT; further tests: see the end time at the bottom of the file.

## 1. Verdicts per claim

| claim | verdict |
|---|---|
| Theorem A (head lemma on the circle, exp(C_A(n + int log^+ of f))) | **VALID** |
| Corollary B | **VALID** |
| Theorem C (positive answer to N134) and its consequence for the majorants in Nazarov's Theorem 2.4 | **VALID** |
| Corollary D | **VALID** (one quoted line replaced by a direct argument, I2) |
| Corollary E | **VALID**; the more general form in the proposed sheet text is also true, but needs the added lines of I1 |
| Proposed sheet text (Section 15) | VALID WITH FIXES (I1, I3; both written out in Section 4) |

I tried to break every step and found no fatal error. The proof is elementary; the only outside result is Nazarov's Theorem 1.4 (Turan's lemma for measurable subsets of the circle), which is quoted correctly and used only through the consequence
"|Q| >= e^{-5N} max|c_j| outside of a set of measure 1/4".

## 2. Order of the constants

1. eps_1 = 1/125, delta = 1/121, q = (1+delta)/(1-delta) = 61/60, rho = 30/29, c_1 = 9; then B = 14000 (it must be larger than 4(2 + 18*182 + (8B)^{eps_1}); this is satisfied, the B on the right side enters with the
   exponent 1/125 only); C_1 = 29B/4 = 101500. Nothing here depends on K, f, m, D, l.
2. eps_2 = eps_1/(1-eps_1) = 1/124, eta_1 = eps_2/64, c_2 = eta_1 eps_2/8; so 1/c_2 = 512*124^2 = 7872512.
3. C_A = 1 + (C_1+4) max(1 + 1/(1-2^{-eps_1}), 1/c_2), about 8*10^11. Absolute.
4. In Theorem C: beta_0 = 1/(2C_A), then C > 128 C_A^2; only after that a, b, E, Sigma, delta, omega.
5. Inside the process the order is: kappa_i (from K only), then for j = 0, 1, ...: Lambda_j (from D_j, kappa_j), l_j, h_j, D_{j+1}, m_{j+1}. l_j is defined before the size of the coefficients of the block j is estimated, and it does not depend on them.
   The heights y_i of Lemma 2 depend on l_j, kappa_j, kappa_{i+1} only. No circle.

## 3. Table: step - what I checked - result

(First reading, 16:06 to about 16:20 PT; every line of Sections 4-10 was recomputed by hand. "ok" = I redid the computation and it is right.)

| step | what I checked | result |
|---|---|---|
| (H1) | f in class A, factor zeta^{k_1} F in H^2 with k_1 = floor(kappa); log of an H^2 function is below the Poisson integral of its boundary values; line 0 needs square summability, lines > 0 do not | ok |
| (H2) | Harnack in the disc of centre s and radius Im s | ok |
| (T), consequence | (N-1) log(64e/pi) < 5N; exceptional set of measure <= 1/4 | ok |
| Lemma 1(a) | kappa_{i+1} <= lambda_i/2, kappa_i <= 8 lambda_{i+1}; also i = 0 | ok |
| Lemma 1(b) | mean over kappa in [lambda_i, 2 lambda_i] of log(k/(k-kappa)) is <= k/lambda_i <= 4; terms k' > 4 lambda_i cost < 1; kappa_i depends on K and i only, not on j | ok |
| (6.0), (6.3) | recomputed | ok |
| Step A, (6.4) | see Section 5.1 | ok |
| Step B, (6.5) | see Section 5.1 | ok |
| Step C, (6.9) | see Section 5.1 | ok |
| Lemma 3 (a)-(d) | Jensen for the concave min(.,a); Chebyshev for (c), D = 0 and a_0 = 0 included; (d) with v = P_y min(P_hD, l), int v = G | ok |
| Lemma 4 | exponents 1/(1+eps_2) = 1-eps_1, eps_2/(1+eps_2) = eps_1; S finite because S <= 8 mean(D) | ok |
| Lemma 5 | hypotheses of Lemma 2 at (H_j, m_j, D_j, l_j); H_j = 0 only for j = 0, because max K lies in K_0; 1+w <= 2l <= e^l; kappa_{j+1}h_j <= 2l_j | ok |
| Lemma 6 | see Section 5.2 | ok |
| end of the proof of Theorem A | sum of the l_j; n = 0; the coefficient of index 0 by Jensen on the line H_{J+1} > 0 | ok |
| Cor. B | log^+ t <= t^2/(2e); K = {k: 1 <= k <= N, h^(N-k) != 0} is finite; N = 0 allowed | ok |
| Cor. D | formula v-bar = delta f; f^(0) = norm(v)^2; continuity of the cost in mu^(1..max K) because the Gram matrix of the C_k (triangular system) is positive definite | ok |
| Cor. E | tau_l > 0 and tau_l <= 1; exponent identity gamma(1-C_A beta) = C_A | ok |
| Prop. 7 | weights in (i), (ii) recomputed (X <= 1, 1 < X < 2, X >= 2); Markov with 3 events of probability <= 1/4; #M finite; constant 8(3/2)^{1/4} < 9 | ok |
| Theorem C | order: C_A, then beta_0 = 1/(2C_A), then C > 128 C_A^2, then a_k, b_k, E_k, Sigma_k, delta_k; lambda fixed while k -> infinity | ok |
| Majorants | f* <= Phi also where Phi(t) = 0 or infinity | ok |
| Quotations | author's English draft (5506 lines; md5 347f6f8b717c4c5e0c658726c2e49bb3): Theorem 1.4, lines 1114-1126, with mu(T) = 1 (lines 517-518); definition of majorants, lines 2100-2113; Theorem 2.4 and the remark on the logarithm, lines 2351-2365 | quoted correctly. The web archive refused my download (error 429), so I read a copy that was already in /tmp on this machine; it has the number of lines and the line numbers given by the constructor |

(Second reading of Sections 4-8 from the file, finished 16:53 PT: all lines confirmed. Extra points looked at: r = 0 in Step C, where Y_j = 0; the statement "for all x" in (6.4) for i > j, true because w_j >= 1 gives Y_{j+1} > 0; w(t) for negative t in Lemma 6(iii), where psi - G may be
negative; G = 0 in (H1); a cut equal to an element of K. Sections 9 and 10: second reading finished 16:53 PT, all lines confirmed; looked at in particular: the infimum in alpha_f, beta_f need not be attained (the term e^{-Ca_kb_k} takes care of it), lambda < 0, #M = 0, N = 0.)

## 4. Issues (fatal / to be fixed / cosmetic), with complete fixes

**Fatal: none.** Nothing in the proofs of Theorem A, Corollaries B, D, E, Proposition 7 and Theorem C has to be changed.

**I1 (to be fixed; only the proposed sheet text, Section 15, consequence (iii)).** The sheet version is more general than Corollary E: there q_1 < q_2 < ... are integers that *contain* all q >= 1 with f^(-q) != 0. Then tau_l = 0 is possible, and f^(-q_1) may be 0, so
the proof in Section 9 does not apply literally. The statement is true. Text to be added at the end of the proof of Corollary E:
> *Remark (used in the sheet).* Let more generally q_1 < q_2 < ... be infinitely many positive integers that contain all q >= 1 with f^(-q) != 0, and let liminf e^{gamma l} tau_l = 0. Then f = 0. Suppose that ||f||_2 = 1. If tau_l = 0 for some l, then z^{q_l} f belongs to H^2 and vanishes on a set of
> positive measure (beta < 1/C_A <= 1), so f = 0, a contradiction. If all tau_l > 0, then f_l = (f - T_l)/tau_l has at most l negative frequencies, and Theorem A gives as before |f^(-q_i)| <= e^{C_A}(e^{gamma l} tau_l)^{1-C_A beta} for all i <= l. For fixed i let l tend to infinity along a sequence
> with e^{gamma l} tau_l -> 0. So f^(-q_i) = 0 for all i, and tau_l = 0, a contradiction.

**I2 (to be fixed; self-containedness of Corollary D).** The continuity of cost_mu(K) in the numbers mu^(1), ..., mu^(max K) is quoted from a paper of the project. One can say it in two lines:
> The coefficients d_q of delta_mu, q <= max K, are polynomials in mu^(1), ..., mu^(max K), and d_0 = 1. So C_k has the leading coefficient 1 at z^k, the functions C_k, k in K u {0}, are linearly independent, their Gram matrix G is positive definite and depends continuously on these numbers, and
> cost_mu(K)^2 = (G^{-1})_{00}.

**I3 (to be fixed; sheet text, part (1) and (2)).** (a) In "choose y with kappa_{i+1} y = B rho^{i-j} l" one must say that this height is allowed: "it lies above all lines used for F_i, because kappa_{i+1} times the height of the last of them is at most W_{i-1} <= 182 * 2^{eps_1(i-j)} l < B rho^{i-j} l". (b) "We
claim V_j - V_{j+1} >= c Lambda" holds for K_j not empty; add: "if K_j is empty, then D_{j+1} = D_j, kappa_{j+1} < kappa_j, and V_{j+1} <= V_j". (c) In (i) write 0 < rho <= 1.

**I4 (cosmetic; notation).** alpha_f in the audited text is the infimum over E in R, that is, A_f in `paper/distributional-uncertainty-tail`, where alpha_f is the infimum over E in R_-. Say this once, because the question with both conditions on half-lines (alpha_f + beta_f there) stays open. The reference for
"C >= pi^2 is necessary" is Corollary 4(iv) of that paper.

**I5 (cosmetic; double use of letters).** l_i = b_i + m in Step C and l_j in Section 8 (write u_i = b_i + m in Step C); q = 61/60 and the integers q in Sections 4, 7, 9, 10; omega = cut-off function in Section 7 and random step in Section 10; delta = 1/121, delta in Prop. 7 and delta_mu; h = height and h = function
in H^2; i = index and i = imaginary unit in theta = i d/ds. None of these leads to an error.

## 5. The two or three points that decide the validity, with my own derivation

### 5.1 Lemma 2 (one step), derived again

Setting after the shift to the line 0: f = sum_{k in K_j u K_{j+1} u ...} a_k e^{-iks} + g, |e^{-iks}| = e^{ky}, log|f| <= -m + D on y = 0. W_i = w_j + ... + w_i, r = i - j.
Write "f lives below kappa" if all frequencies k of f (terms e^{-iks}) are <= kappa.

*Killing.* T_i = prod_{k' in K_i}(1 - theta/k'), F_{i+1} = T_i F_i, F_j = f. F_i lives below kappa_i, because the coefficient of e^{-iks} is multiplied by prod(1 - k/k').
Let F_i be bounded by exp(-m + A_i + q^r P_{Y_i}D) on the line Y_i. A disc of radius delta h about a point s of the line Y_i + h, h = w_i/kappa_i, delta = 1/121, stays above the line Y_i
and below Y_i + (1+delta)h. There (H1) gives log|F_i(t)| <= -m + A_i + kappa_i(1+delta)h + q^r u(t), u(x+iy) = P_yD(x), and kappa_i h = w_i. The disc is inside the disc of radius
delta Im s, so u(t) <= q u(s), q = (1+delta)/(1-delta) = 61/60. This is the only place where the possibly huge numbers u(s) enter: they are multiplied by q, and not by a constant to the power
w_i. For the derivatives, |theta^l F_i(s)| <= l! (delta h)^{-l} max|F_i| and l! <= w_i^l, so T_i costs at most prod_{k' in K_i}(1 + w_i/(delta h k')) = prod(1 + kappa_i/(delta k')) <= 969^{w_i}.
Here one needs k' >= kappa_i/8, which is Lemma 1(a). Total: A_{i+1} = A_i + (2 + log 969) w_i. So A_i <= 9 W_{i-1}. The heights add up to Y_i = sum w_{i'}/kappa_{i'} and
kappa_i Y_i <= W_{i-1}. This is (6.4). *No bound of the a_k is used here.*

*Growth.* Fix i with b_i > -infinity (b_i = log of the largest |a_k|, k in K_i). F_i = Q + R, Q = the part with k in K_i u K_{i+1}, multiplied by numbers in [e^{-4W_i}, 1] (for k in K_i; in (0,1] for
K_{i+1}); R lives below kappa_{i+2}. At a height y > Y_i, at all x outside of an exceptional set of measure <= 1/4 (Turan) + 1/4 (typical value sigma of P_yD):
  log|Q| >= b_i + kappa_{i+1} y - 9W_{i+1},   log|F_i| <= -m + 9W_{i-1} + kappa_i y + q^r sigma,   log|R| <= log 2 + M + 9W_{i+1} + kappa_{i+2} y + q^r sigma,
M = max(-m, b_i, b_{i+1}). The last line comes from the line Y_i, where |R| <= |F_i| + |Q|, by (H1) for R alone; it contains no b_{i'} with i' >= i+2 and no condition on K_{i+2}. One good x is enough.
So (6.5) holds. For different i the good points x are different; that is harmless, because (6.5) is a relation between numbers.

*Chain.* With kappa_{i+1} y_i = B rho^r l (rho = 30/29) all errors are <= (B/4) rho^r l: the W-terms because 182 * 2^{eps_1 r} <= 182 rho^r, the typical value because
q^r sigma_i <= (8B)^{eps_1} [q (8 rho)^{eps_1}]^r l and the bracket is < rho. So l_i := b_i + m satisfies l_i <= max{ (29/4)B rho^r l, max(0, l_i, l_{i+1}) - (B/4) rho^r l }. As l_i is a finite
number (it is the logarithm of a Fourier coefficient of an L^2 function, times e^{kH}), the possibility l_i <= l_i - (positive) is excluded; this is the only use of an a priori bound, and it is legitimate,
because no quantitative bound enters. The chain stops at the last non-empty block. If the maximum is reached after r steps, then
l_j <= (29/4)B rho^r l - (B/4) l (1 + rho + ... + rho^{r-1}) = (29/4)B rho^r l - (B/4) 29 (rho^r - 1) l = (29/4) B l. The two geometric series cancel exactly, for every r. So the number of blocks does not enter.
**Lemma 2 is correct.**

### 5.2 Lemma 6 (the sum of all losses), derived again

Let S_D(y) be the typical value (S-hat in the text). Three facts are used: (F1) S_D and psi_D(y,a) = int min(P_yD, a) increase with y (Jensen); (F2) psi_D(y,a)/a decreases in a; (F3) for D' = (P_hD - l)_+
one has P_yD' = P_{y+h}D - v, v >= 0, int v = G := mean(D) - mean(D') = psi_D(h,l). Hence S_{D'}(y) >= S_D(y+h) - 8G, because w(t) = min(1,(8t-1)_+) is 8-Lipschitz.
Let Lambda = sup_y S_D(y) min(1, S_D(y)/(kappa y))^{eps_2}, l >= Lambda > 0, h = 4l/kappa, kappa' <= kappa/2, Lambda' = the same quantity for D' and kappa'. Let (y*, a) be almost optimal, S = S_D(y*).
 - If y* <= h: G = psi_D(h,l) >= psi_D(y*, min(a,l)) >= min(a,l)/8 >= Lambda/32 (F1, F2). The step pays itself.
 - If y* > h: S <= kappa y*/2, since otherwise S > kappa h/2 = 2l >= 2 Lambda and then Lambda >= S 2^{-eps_2} > Lambda. So the weight at y* is (S/(kappa y*))^{eps_2} with a base <= 1/2, there is room for a factor 2, and at the
   point y* - h for D' and kappa' the weight is at least (2S'/(kappa y*))^{eps_2}, S' >= S - 8G. So Lambda' >= 2^{eps_2}(1 - 8G/S)^{1+eps_2} Lambda, up to the approximation of the supremum.
So always G >= eta_1 Lambda or Lambda' >= (1 + eps_2/4) Lambda (eta_1 = eps_2/64). Independent summation, without the potential V: in a maximal run of consecutive steps of the second kind the Lambda's grow geometrically (empty blocks do
not decrease Lambda), so their sum is at most 4/eps_2 times the Lambda after the run; that one belongs to a step of the first kind (<= G/eta_1), or the process ends (<= 8 mean(D)). Hence
sum Lambda_j <= (4/eps_2 + 2)(mean(D_0)/eta_1 + 8 mean(D_0)), with no dependence on the number of steps. The same order as in the text (the text has 8/(eta_1 eps_2)).
**Lemma 6 is correct.** What makes the sum finite is that l_j is really subtracted from D: G is the mean of min(P_hD, l).

### 5.3 From Theorem A to the line

Periodize f_E = f chi_E with a random step omega in (beta_0/(2a), beta_0/a). Then G vanishes outside of a set of measure omega |E| <= beta_0, whatever the shape of E is; the number of the integers q < 0 with q omega in Sigma has the mean
<= 2|Sigma|/eps = 4ab/beta_0; and the other negative coefficients have an l^2-sum with mean <= 6 delta. So h (= the periodized function without the other negative coefficients, times z^N/4) has n <= 16ab/beta_0 low coefficients, and
|h| is small in L^2 on F = {G = 0}, |F| >= 1 - beta_0. Corollary B with C_A beta_0 = 1/2 gives |int_E f| <= C(a) exp(32 C_A^2 ab) delta^{1/4}. Only absolute constants enter, and beta_0 is fixed before a and b. E and Sigma are
independent of each other, as in the source. The modulation by lambda changes Sigma only by a set of measure |lambda|. **Section 10 is correct.**

### 5.4 The attack list of the task, point by point

1. *Cuts.* kappa_i is chosen by averaging for each i separately; the sum over k in K n (kappa_i, 4 lambda_i] is bounded by 4 #(K n (lambda_i, 4 lambda_i]), and this set is inside K_{i-1} u K_i, whatever the neighbouring cuts are. A cut may coincide with
   an element k of K; then k belongs to K_i (closed at the top) and does not enter the product. The good cut serves all j < i at the same time. No gap.
2. *Heights of the operators.* T_i is applied at the height w_i/kappa_i above the line where F_i is already bounded, the disc of radius w_i/(121 kappa_i) does not reach this line, and kappa_i times the height is w_i. Harnack is used for P_yD in a disc of
   radius Im s about s, and Im s >= w_i/kappa_i. So the stated cost is right. If w_i = 0 nothing is done, and no factor q is lost.
3. *Circularity.* (6.5) contains b_i on both sides, with a coefficient 1 on the right side but with a negative additional term; as b_i is finite this branch is impossible. b_{i+1} is not known, but the chain ends after finitely many steps. The number l is defined by K and D only.
4. *A priori bounds.* Only "b_i < infinity" is used. mean(D_0) = int log^+|f| is finite for f in L^2, and mean(D_j) <= mean(D_0); Lambda_j <= 8 mean(D_j).
5. *Turan on a line inside the disc.* On the line Im s = y the function Q is a trigonometric polynomial in x with the coefficients Pi(k) a_k e^{ky}; Theorem 1.4 applies to it literally. For one i there are two exceptional sets (measure <= 1/4 each) on one line.
   No simultaneous good point for several i is needed.
6. *Weighted supremum.* S_D(y) increases with y because psi_D(y,a) does (Jensen) and w is nondecreasing; that S_D(y) itself is a supremum over a makes no problem.
7. *Dichotomy and summation.* See 5.2; I summed the losses in a second way and got the same order.
8. *Degenerate cases.* K empty: Jensen. n = 1: one step. D_0 = 0 (|f| <= 1): Lambda_j = 0, the losses are O(n). Empty blocks (also infinitely long gaps): the state does not change and Lambda does not decrease; the number of empty blocks does not enter any sum. b_i = -infinity with
   K_i not empty (all a_k = 0): (6.9) is trivial, w_i stays in the sums.
9. *Unbounded log^+|f|.* On the line 0 only D in L^1 is used; on all other lines P_yD is bounded and continuous.
10. *Circle to line.* See 5.3. liminf over a, b -> infinity gives pairs (a_k, b_k) with both coordinates going to infinity; log a_k + a_k|lambda| = o(a_k b_k) needs exactly this.

## 6. Tests on examples

Code in `audit_code_A/`. (Numerics are evidence only; the verdict rests on Sections 3 and 5.)

**6.1 Extremal problem (`extremal.py`, ball arithmetic).** For given D >= 0 with mean M and given K, the supremum of |f^(-k)|, k in K u {0}, over all f with the negative frequencies in K and int |f|^2 e^{-2D} <= 1 is e^M sqrt((G^{-1})_{kk}), G = the Gram matrix of the
functions C_k of Corollary D; for these f, int log^+|f| <= M + 1/(2e). So R = log(supremum)/(n+M) must be bounded by an absolute constant if Theorem A is true.

| family | R |
|---|---|
| point mass, K = {1..n}, (n,M) = (4,4), (8,8), (16,16), (16,32), (32,32) | 1.29, 1.39, 1.45, 1.48, 1.48 (the saddle point asymptotics of the coefficients of exp(2Mz/(1-z)) give a supremum of about 1.54 for large M, near n = 0.7 M; so C_A >= 1.5 is necessary) |
| clusters K = {k+1..k+10}, M = 10, k = 1, 10, 100, 1000; point mass or arc of length 1/(2k) | 1.26, 0.54, 0.50, 0.50 |
| lacunary K = {1,2,4,...,2^{n-1}}, n = 4, 7, 10, M = n/2, n, 2n; point mass and two Cantor type sets with 6 levels (27 cases; the last one is in `missing_case.txt`, because the first run was stopped by its time limit) | between 0.60 and 1.24, decreasing in n |

**6.2 Direct examples (`direct.py`, FFT with 65536 points).** R = max_{k>=0} log|f^(-k)| / (n + int log^+|f|): (1-1/z)^n, n <= 40: at most 0.51; prod_{k<=m}(1-z^{-k}), m <= 20: at most 0.05; prod(1-z^{-2^i}), prod(1-z^{-4^i})^r: at most 0.18;
(1-1/z)^d and sum_{i<=d} z^{-2^i} times an outer function with log-modulus l on a set of measure 0.1 or 0.02 (an arc or a comb), l <= 25: at most 0.69; z^{-n}e^{-tz} (the example behind the factor (1+log 1/G)^n of Lemma 2.5 of the source), t <= 20:
at most 0.92; z^{-m}(outer function minus the Taylor terms that are not allowed), m = 8 and 64 (l = 10, 15) and m = 512 (only l = 10; `direct_512.txt`), with 1 to 4 negative frequencies: at most 0.91. No example comes near a violation.
Remark on z^{-n}e^{-tz}: with G(f) = exp int log|f| in place of the class of Theorem A the factor (log 1/G)^n is really needed; Theorem A does not contradict this, because for f = z^{-n}e^{-tz} one has int log^+|f| = t/pi, comparable to log(t^n/n!).

**6.3 The inequalities (6.4), (6.5) and Lemma 2 on extremal functions (`chain_check.py`).** For the functions f that maximize |f^(-k_0)| (k_0 = 0 or k_0 = max K) for given D and K, I computed the constants that are really needed: in (6.4) at most 0.70 per killed
term (text: 9) for a deficiency up to 6, and at most 1.31 for a deficiency up to 16; in (6.5) no positive error term is needed (text: 2 + 18W); in Lemma 2 log(e^m|a_k|) <= 0.72 l on the top block (text: 101500 l). Cuts: at most 0.56 per element (text: 4).
(97 cases: arcs and random sets with structure in 5 to 9 scales, |E| from 1/4 to 1/64; K = {1..8}, {2^i}, {33..40}, {4^i + 0,1,2}, 5{1..6}, {4^i, 3*4^i}. The forbidden coefficients of the computed f are at most 2e-9. For the deficiency 6 only arcs were computed, 25 cases; for 16 all six sets, 72 cases.)

**6.4 The whole process of Section 8 (`process_check.py`, output `process_check_c0_more.txt`).** I ran the process with the real definitions of kappa_i, Lambda_j, l_j, h_j, D_{j+1}, but with 0 in place of C_1 = 101500, on extremal functions f: 64 cases (D of height 8 or 16 on arcs of measure 1/8, 1/64 and on two
random sets with structure in 5 and 9 scales; four sets K with 2 to 6 blocks; k_0 = 0 and max K). The invariant log|f_j| <= -m_j + D_j of Lemma 5 held in all of them (with equality on the line 0), the dichotomy of Lemma 6 did not fail, sum l_j <= 1.77 (n + int log^+|f|), sum Lambda_j <= 6.5 int log^+|f|.
The sample is small and has at most 6 blocks; it says nothing about very many scales, where only the proof counts. (With eps_1 = 1/125 the weights 2^{-eps_1 r} are practically 1 in all numerical examples.)

**6.5 Constants (`constants_check.py`, ball arithmetic).** All of (6.0), (6.3), the last chain of inequalities in Lemma 6, C_1, 1/c_2, C_A (about 7.99*10^11), the constant 9 of Prop. 7: confirmed. The suprema of the weights in (i), (ii) of Prop. 7 are 2 and 1 (text: 3 and 2).

**6.6 Search for a counterexample (`adversary.py`).** Maximization of log cost_mu(K) over K (exchange of single elements of {1,...,128}) and over mu (mass M, atoms on a grid of 1024 points, ascent along the exact derivative int |v|^2/||v||^2 d nu), from random starts with structure at many scales. Result of 83 runs
for the 8 pairs (n,M) = (2,2), (2,5), (4,2), (4,4), (6,3), (6,6), (8,4), (3,8): for each pair the best value found is that of the point mass with K = {1,...,n} (the difference to log D(M,n) is 0 up to 4e-15); single runs also stop at lower local maxima. No run gave more than log D(M,n), D(M,n)^2 = sum_{q<=n} E_q(M)^2, exp(2Mz/(1-z)) = sum E_q z^q. As E_q(M) <= exp(2 sqrt(2Mq)), one has
log D(M,n) <= sqrt(2)(M+n) + (1/2)log(n+1); so this agrees with Theorem A (with a constant below 3).

**6.7 Blocks in up to 4 scales (`extremal.py blocks`)**: K = U_i {4^i,...,4^i+w-1}, w = 2, 3, 4, M = n <= 16, four Cantor type sets (48 cases): log(supremum)/(n+M) <= 0.78, no growth with the number of scales.

## 7. Does the theorem answer the question as asked in the source; what is still open

*The question.* After Theorem 2.4 the source says: "The constant 97 in the exponent can be replaced by 1+eps, but this is of no value because even the logarithmic factor might have been superfluous." (lines 2362-2365 of the author's draft). The natural reading, and the precise form on the sheet, is: is there an absolute
constant C such that liminf_{a,b -> infinity} e^{Cab}(int_a^infty Phi^2 + int_b^infty Psi^2) = 0 implies f = 0, for Phi majorizing |f| on R and Psi majorizing |f^| on R_-? Theorem C says yes, with the same class of f (all of L^2(R)), the same majorants, the same lower limit, and with E and Sigma independent of each other. So
the question is answered completely in this form, and also the "more modest" one. *Still open:* the size of the constant (the proof gives about 8*10^25; it is not shown that e^{97ab} is enough; necessary is C >= pi^2, Corollary 4(iv) of `paper/distributional-uncertainty-tail`); the version in which both conditions are on
half-lines (N130); the lemma for sets F of measure 1/2; the sharp form cost_mu(K) <= D(mu(T), #K).

## 8. Novelty and credit

Short search (29 December 2026, between 16:32 and 16:43 PT; five web queries, results read as abstracts and excerpts only; queries on: Turan lemma in H^2 and the logarithm in Nazarov's semi-one-sided theorem; one-sided annihilating pairs with a constant exp(C|S||Sigma|); coefficient bounds for functions with n negative
frequencies in terms of the logarithmic integral; pseudocontinuation and gap series). Nothing that contains Theorem A, Theorem C or the corollaries was found. Nearest: Nazarov 1993 (Theorem 2.4, Lemma 2.5; and section 2.5, a qualitative one-sided theorem, which is quoted in
A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, J. Math. Phys. Anal. Geom. 21 (2025), 84-130; a word search in its text shows no mention of Theorem 2.4 or of its logarithm); P. Jaming, J. Approx. Theory 149 (2007) (two-sided, higher dimension); F. Shamoyan, Sib. Mat. Zh. 36 (1995), no. 4
(functions of bounded type with |f^(-n)| <= A exp(-delta sqrt n) have no negative coefficients; a neighbour of Corollary E with another hypothesis); A. B. Aleksandrov, *Lacunary series and pseudocontinuations* (1998) (qualitative); B. Malman, arXiv:2310.20188 (one-sided decay, another conclusion).
The credit paragraph of the audited file is fair: the reduction and the Turan lemma are Nazarov's, the killing operators are from the first pass, and the new points are the growth comparison (6.5)/(6.9) on lines inside the disc and the potential of Lemma 6.

---
Report finished 17:45 PT, 29 December 2026. Not checked: the proof of Nazarov's Theorem 1.4 was read, but its Lemma 1.2 (weak type estimate of the logarithmic derivative) was taken as known; the internal papers cited in the audited text for side remarks (C >= pi^2, items of the sheet) were
only looked up, not audited; the constructor's code was read in part and not run.
