Curated by Paata Ivanisvili

# N203, worst-case trace reconstruction: at most exp(C (log n)^{2.55}) traces for fixed deletion probability

Problem: N203 (`problems/N203-sample-complexity-of-worst-case-trace-reconstruc/problem.tex`). Constructor A, window 2.
Work: Tuesday 29 December 2026, 16:48 PT, to Wednesday 30 December 2026 (final time in MAIN_READY.txt).

**Status: PROVED (Theorem M, in check).** For the deletion channel with deletion probability q and X = 1 + log n/(1 + log(1/q)),
log T(n,q,1/3) <= C (1-q)^{-1} (log n) X^{1.55} with an absolute constant C, for all n >= 2 and 0 <= q < 1. For fixed q and delta this
is log T(n) <= C_{q,delta} (log n)^{2.55}; before this the best bound was C_q (log n)^3 (sheet, from the manuscript UB2). The proof
modifies two places of UB2: the cost of one multiscale step (Section 5) and the final transfer to traces (Section 6). Everything of
UB2 that is used unchanged is listed in Section 4 with its location. **Not claimed:** a lower bound; the order of log T(n); anything
for UB2's polynomial-time decoder (our step uses that the second word is a genuine word); an exponent below 2 (Section 8 explains why
the four-factor method cannot give one).

## 0. What the source asks, and where the truth probably lies [heuristic]

*The sentence.* Nazarov–Peres (STOC 2017, Section 1, p. 1): "Given delta > 0, how many samples are needed so that there is a choice of
X^ that satisfies P_x[X^ = x] >= 1 - delta for every x in {0,1}^n?" That is, the order of growth of T(n,q,delta) for fixed q and delta.
The polynomial part is settled (no; manuscript QLB, recorded on the sheet). What is open is the order of log T(n), now between
c (log n) log log n and C_q (log n)^{2.55} (Theorem M below).
*Which side is probably right.* Both known methods run over about log2 log n scales, each squaring the length scale.
- Lower side: in QLB a step uses 2^b old likelihood factors per factor 2^b of log N (a binary tree is forced). The gain is
  additive, which gives (log n) log log n. Earlier work of this project (targets/trace-reconstruction-order, part 2) proved in two
  models of such compositions that a step cannot force three factors per level, so these models are capped at this order.
- Upper side: a step multiplies log(1/signal) by the number of factors needed to fix the relative phase of the two words' Fourier
  data, plus overhead. If two factors (power spectra) always sufficed with polynomial losses, then log(1/signal) would obey
  E_{j+1} <= 2E_j + O(log N_j), which gives (log n) log log n: exactly the lower bound.
- Our analysis (Section 8) shows the worst case of the present method: |F| = |G| at all frequencies, the phase differing by O(1),
  and all values as small as their differences. There only chains of four factors work, which gives exponent 2. Three-factor chains
  fail when the set of good frequencies is sum-free.
My guess is that log T(n) = (log n)^{1+o(1)}, probably of the order (log n) log log n. A proof of this guess would need (a) an upper bound
mechanism with two factors per scale, i.e. a worst-case phase retrieval from power spectra, which must use the latest anchor and the
non-negativity of the arrays; a power larger than 1 would need (b) a lower-bound construction whose power spectra agree to second order at every scale while the
bispectra differ. No such construction is known, and in the models above compositions cannot give one. This run proves the improvement 3 -> 2.55 inside
the present method and identifies 2 as the floor of that method.

## 1. Claims

Deletion channel: every letter of x in {0,1}^n is deleted independently with probability q in [0,1), p = 1-q; the trace is the word of
the retained letters in order. T(n,q,delta) = least number N of independent traces for which some (possibly randomized) function of
the traces equals x with probability >= 1-delta for every x in {0,1}^n. X(n,q) = 1 + log n/(1 + log(1/q)) for q > 0, X(n,0) = 1.
T_I = product of the letters of the trace at the ranks in I (0 if the trace is shorter than max I); E_x = expectation when x is sent.

> **Theorem M.** There is an absolute constant C such that for all n >= 2 and 0 <= q < 1
>   log T(n,q,1/3) <= C (1-q)^{-1} (log n) X(n,q)^{1.55}.
> Hence log T(n,q,delta) <= C_{q,delta} (log n)^{2.55} for fixed q, delta in (0,1) and n >= 3.
>
> **Proposition S.** There are absolute constants C, H such that for n >= 2, 0 < q < 1 and x != y in {0,1}^n some set I of at most
> 4^{ceil(log2 Y)+H} ranks has |E_x T_I - E_y T_I| > exp(-C p^{-1} (log n) X^{1.55}), where Y = 1 + (log n)/(1 + log(1/max(q,1/n))).
>
> **Proposition 5.1.** For two words (Delta[P] = P(y) - P(x)) the multiscale step of UB2 (Prop. 3.1 there) holds with e^{-5.84E} in
> place of e^{-7.98E}.
>
> **Lemma 6.1 (transfer).** The factor n^k in UB2's estimate of the generating polynomial on the trace disc can be replaced by the
> product of the numbers 1/(1-|Z_r|); so the number k of letters no longer costs k log n.

## 2. Claim ledger

| claim | tag |
|---|---|
| Lemma 5.2 (pairs at every difference), Lemma 5.3 (witness), Lemma 5.4 (phase chain), Prop. 5.1 | [proved], Section 5 |
| Lemma 6.1 (transfer without n per letter) | [proved], Section 6 |
| Proposition S, Theorem M | [proved], Section 7 (uses UB2 as listed in Section 4) |
| numerical facts of Lemma 5.3 | [proved], interval arithmetic, code_A/constants.py |
| threshold 5.49 with a witness-dependent R (exponent about 2.47) | [numerical], not used |
| exponent below 2 with four-factor chains | [failed]: uniform deficits, Section 8 |
| lower bound better than c log n log log n | not attempted beyond the obstruction of earlier targets |

## 3. The idea

UB2 compares two words x, y through features: sums of products of k bits, weighted by exponentials of the gaps. The signal of a
feature is its difference generating function at a point e^{-s+iw}. One multiscale step passes from the scale s to s' of order s^2 (up
to factors) and multiplies k by at most 4. It costs e^{-E} -> e^{-lambda E}, and about log2 log n steps are needed. So the final cost
is about lambda^{log2 log n} = (log n)^{log2 lambda}. In UB2 lambda = 7.98 < 8, and the last step (passage to traces) pays
k log n ~ (log n)^2 log n for the k ~ 4^{log2 log n} letters. Both give (log n)^3.

1. *The step.* Let F(t), G(t) be the windowed Fourier sums of the feature for x and y. A balanced product is a product of at most
four values F(t_i) or conj F(t_i) with total signed frequency ~ 0. If all balanced products agreed up to e^{-TE}, then the phase
differences of F and G across pairs (t, t-y) could be followed from y = 0 to a witness frequency lambda along a chain of links with
four factors, and F(lambda) would be too close to G(lambda). A link can only be normalised by the values it contains. UB2 (which
must allow positive functionals instead of a word y) normalises by the differences |F-G|. For two words the values themselves can be
used, as in UB1. Write |F|,|G| ~ e^{-g(t)E} and |F-G| ~ e^{-(g(t)+q(t))E}. A Poisson (Cauchy) average of g+q is at most 1. An adversary
must pay for g and for q separately, and a quadratic minimisation gives T = 5.8 instead of 7.94.
2. *The transfer.* The generating polynomial at trace points is a sum over ranks with weights u_r^{gap}. UB2 stops at the boundary of
the trace disc, |u_r| <= 1, and counts n^k rank tuples. If one stops a little inside, |u_r| < 1 strictly, the sums over ranks are
geometric, and their product is controlled by the "height" sum log 1/(1-|Z_r|) that UB2 already bounds by (log n)^{2+o(1)}.
3. *The exponent* is then log2(5.84) + 0.001 < 2.55.

## 4. Setting: what is used from UB2

[UB2] = "Uniform quasipolynomial-time trace reconstruction", manuscript without named human authors, 5 Oct 2026, DOI
10.83295/wutv-gb4e (TeX read: files setup, multiscale, contour, separation). Fix x != y in {0,1}^n, d = first place where they
differ, and Delta[P] = P(y) - P(x) for polynomials P in the bits (X_i^2 = X_i). This is UB2's Delta for the functional "evaluation at
y", which is a positive moment functional of every order (its moment matrix is v v^T, v_J = prod_{i in J}(2y_i - 1)) and fixes the
prefix x_1,...,x_{d-1}, 1 - x_d. So every statement of UB2 about such functionals holds here. We use:
* q_* = max(q,1/n), Q = 1 + log(1/q_*), Y = 1 + (log n)/Q; X <= Y <= 2X and QY <= C log n.
* Order-k features f = (f_j)_j, f_j = sum_{i_1<..<i_k=j} X_{i_1}...X_{i_k} prod_{h<k} z_h^{i_{h+1}-i_h}, z_h = e^{-a_h + i theta_h}, a_h > 0;
  height H_f = prod_h (1 + 1/a_h) (it bounds the sum of |coefficients| of f_j); signal S_f(s,w) = sum_j Delta[f_j] e^{(-s+iw)(j-d)}, and
  Delta[f_j] = 0 for j < d.
* The multiscale step (UB2, Prop. 3.1). Hypotheses (H): 0 < S <= 4, 0 < S' <= min(1, eta_0 S), beta S <= s <= S, |w| <= 2.002 s,
  |S_f(s,w)| >= e^{-E}, E >= C_0 (1 + k log(2k) + log H_f + log(1/S')). (UB2's condition 4k <= D is empty here: D may be large.)
  Notation: sigma = K sqrt(E)/S', W(l) = exp(-l^2/(2 sigma^2)), b = beta S', A(t) = sum_j f_j W(j-d) e^{it(j-d)}, B_x(t) = A(t)(x),
  B_y(t) = A(t)(y); |B_x|, |B_y|, |Delta[A(t)]| <= U, 1 <= U, log U <= 0.001 E (C_0 large).
(W1) [UB2, multiscale, interior signal] With P(z) = sum_{j>=d} Delta[f_j] W(j-d) z^{j-d} one has P(e^{it}) = Delta[A(t)] = B_y(t) - B_x(t),
     and |P(e^{-s_1+iw})| >= e^{-E}/2 for some s_1 with |s_1/s - 1| <= 10^{-4}. Hence |w| <= 2.002 s <= 2.0023 s_1 and s_1 <= 1.0001 S.
(W2) [UB2, Poisson bound] With Lambda(t) = log(U/|P(e^{it})|) >= 0:  int_R Lambda dmu <= 1.001 E, where
     dmu(t) = s_1 dt/(pi(s_1^2 + (t-w)^2)) is the Cauchy probability measure with centre w and scale s_1.
(W3) [UB2, Lemma 3.2 (Cauchy matching)] For r > 0 there is a positive measure on pairs (v,v') with v - v' = r whose two marginals
     have sum <= dv/(pi(1+v^2)) and whose total mass is c(r)/2, c(r) = 1 - (4/pi) arctan(e^{-pi/r}). The function c is decreasing.
(W4) [UB2, contour section] Call a product of m <= 4 factors A(t_i) or conj A(t_i) *balanced* if |t_i| <= C_3 S and the signed sum of
     the t_i (sign - for conjugates) has modulus <= b. If a balanced product Pi has |Delta[Pi]| >= e^{-TE} with 4 <= T <= 19, then
     there is a feature f' of order <= 4k with |S_{f'}(s',w')| >= e^{-(T+0.04)E}, beta S' <= s' <= S', |w'| <= 2.002 s',
     H_{f'} <= H_f^4 (1 + 1/(beta S'))^3, and with the statement of UB2 on the added parameters (a >= beta S', |theta| <= C_1 S).
     Proof: UB2's text word for word, with 7.94 replaced by T. Its last display becomes |Delta[Pi]| <= N_int(e^{(0.005-mu)E} + V e^{-20E})
     <= e^{-(mu-0.015)E} + e^{-19.98E} with log N_int, log V <= 0.01E. For mu = T + 0.04 this is < e^{-TE} (T <= 19, E >= 100). The
     constants K, beta (and so eta_0, C_1, C_3) do not depend on T.
C_3 is chosen >= 1.0001*2600 (see Lemma 5.2); all frequencies used below are <= C_3 S.

*Where to find it in UB2* (number in the compiled text; TeX label):
| used here | UB2 |
|---|---|
| features, signal, Delta | Section 2, (2.4)-(2.5); eq:feature, eq:signal |
| multiscale step, hypothesis (H), output | Prop. 3.1, (3.1)-(3.4); prop:multiscale, eq:multiscale-cost, eq:multiscale-output |
| window, U, (W1), (W2) | (3.5)-(3.10); eq:window-uniform-bound, eq:window-interior-signal, eq:poisson-log-bound |
| (W3) | Lemma 3.2; lem:cauchy-matching |
| replaced here | Lemmas 3.3-3.5; lem:good-frequencies, lem:gram-chain, lem:balanced-product |
| (W4) | Section 3.4 (contour), (3.19)-(3.30); eq:contour-mass, eq:product-feature-integral, last display of the section |
| scale schedule, induction, mu | Section 4.1, (4.2)-(4.8); eq:separation-cutoff, eq:scale-schedule, eq:scale-induction |
| damping of the gap parameters | Lemma 4.1, (4.9), (4.12); lem:product-cayley, eq:elementary-damping, eq:input-cayley-margin |
| W_*, trace identity, left line | (4.13), (4.14), (4.20)-(4.21); eq:input-boundary-cost, eq:trace-generating-identity, eq:strip-side-bounds |
| replaced here | (4.16) and (4.22); eq:trace-polydisk-bound, eq:separation-exponent |

## 5. One multiscale step for two words: cost 5.84 instead of 7.98

**Proposition 5.1.** Under (H), with Delta[P] = P(y) - P(x), the conclusions of UB2's Prop. 3.1 hold with e^{-5.84E} in place of
e^{-7.98E}.
Proof. By Lemma 5.4 some balanced product has |Delta[Pi]| >= e^{-5.8E}. Apply (W4) with T = 5.8. []

### 5.1 Deficits
For real t let m(t) = max(|B_x(t)|,|B_y(t)|), D(t) = B_y(t) - B_x(t) = P(e^{it}), and
    g(t) = min(50, log(U/m(t))/E),   q(t) = min(50, log(2m(t)/|D(t)|)/E)     (g = 50 if m(t) = 0, q = 50 if D(t) = 0).
Since m <= U and |D| <= 2m, g, q >= 0. Always g + q <= (Lambda + log 2)/E (capping only decreases). By (W2) and E >= 700,
    (5.1)   int (g+q) dmu <= 1.002,     G := int g dmu <= 1.002.
If g(t) < 50, then m(t) = U e^{-g(t)E} >= e^{-g(t)E}. If q(t) < 50, then |D(t)| = 2m(t) e^{-q(t)E}.

### 5.2 Pairs at every difference
Let rho = 2.12 and c' = 0.7150. Then c' <= c(rho) - 0.0005, since c(2.12) = 0.71553... (code_A/constants.py).
**Lemma 5.2.** For every real y with |y| <= rho s_1 there are t, t' with t - t' = y, |t|, |t'| <= 2600 s_1 and g(t) + g(t') <= R := 2G/c'.
Proof. Let y != 0 (the case y = 0 is not needed below), r = |y|/s_1. Substitute t = w + s_1 v in the measure of (W3) and reverse the pairs if y < 0. The marginals then have sum <= mu, and the total
mass is c(r)/2 >= c(rho)/2. Remove the pairs with an endpoint outside [-2600 s_1, 2600 s_1]. The removed mass is at most
mu(R \ [-2600 s_1, 2600 s_1]) <= (1/pi)(arctan(1/(2600-2.0023)) + arctan(1/(2600+2.0023))) <= 0.00025, because |w| <= 2.0023 s_1. So the
remaining measure nu has mass >= c'/2, and int (g(t)+g(t')) dnu <= int g dmu = G. If every pair had g(t) + g(t') > R, the integral
would be > R c'/2 = G. []

### 5.3 The witness
Put T = 5.8, T' = 5.79 = T - 0.01, W = [-rho s_1, rho s_1].
**Lemma 5.3.** There is lambda in W with
    (5.2)   2g(lambda) <= T'   and   q(lambda) <= T' - R - max(g(lambda), R).
In particular 2R <= T' and g(lambda), q(lambda) < 50.
Proof. Suppose there is none.
*Case R > T'/2.* Then int (g+q) dmu >= G = c'R/2 > c'T'/4 = 1.03496..., contradicting (5.1).
*Case R <= T'/2.* We claim that for every lambda in W
    (5.3)   q(lambda) >= (T' - 2R)(1 - 2g(lambda)/T').
If 2g(lambda) > T', the right side is <= 0 <= q. Otherwise (5.2) fails in its second part, so q > h(g) := T' - R - max(g,R) with g =
g(lambda) in [0, T'/2]. On [0,R], h = T' - 2R >= (T'-2R)(1-2g/T'). On [R,T'/2] both h(g) = T' - R - g and the right side of (5.3) are
affine in g. At g = R they are T' - 2R and (T'-2R)(1-2R/T') <= T' - 2R; at g = T'/2 they are T'/2 - R >= 0 and 0. So h is the larger
one on [R,T'/2], and (5.3) holds. Integrate (5.3) over W and use int_W g dmu <= G and T' - 2R >= 0:
    int (g+q) dmu >= G + int_W q dmu >= G + (T'-2R)(mu(W) - 2G/T') =: phi(R),   G = c'R/2,
    phi(R) = mu(W) T' - (2mu(W) + c'/2) R + (2c'/T') R^2.
On [0,T'/2] the convex function phi has its minimum at R* = (2mu(W)+c'/2)T'/(4c') if R* <= T'/2, i.e. if mu(W) <= 3c'/4, with value
T' beta(mu(W)), beta(u) = u - (2u+c'/2)^2/(8c'); otherwise at T'/2 with value c'T'/4. The function beta is increasing on u <= 3c'/4
(beta'(u) = 1 - (2u+c'/2)/(2c')). For |w| <= 2.0023 s_1, mu(W) = (1/pi)(arctan(rho - w/s_1) + arctan(rho + w/s_1)) >= 0.4615 (it is
even and decreasing in |w|). So phi(R) >= T' min(c'/4, beta(0.4615)) >= 5.79 * 0.1748 > 1.012 > 1.002, contradicting (5.1). []

### 5.4 The phase chain
**Lemma 5.4.** Under (H) some balanced product Pi has |Delta[Pi]| >= e^{-5.8E}.
Proof. Put eps = e^{-TE} and suppose |Delta[Pi]| < eps for every balanced product. Take lambda from Lemma 5.3. We assume
lambda >= 0; for lambda < 0 the same argument works with decreasing chains.
*If lambda <= b*, the single factor A(lambda) is balanced and |Delta[A(lambda)]| = |D(lambda)| = 2m(lambda)e^{-q(lambda)E} >=
2e^{-(g(lambda)+q(lambda))E} >= 2e^{-T'E} > eps, because (5.2) gives g(lambda) + q(lambda) <= T' - R <= T'. Contradiction.
*Let lambda > b.* Choose 0 = y_0 < y_1 < ... < y_J = lambda with steps <= b and J <= 1 + lambda/b <= 1 + 2.13 S/(beta S'). By (H),
log(160J+8) <= 0.002E if C_0 is large. For 0 < i < J take t_i, t_i' from Lemma 5.2 with t_i - t_i' = y_i, g(t_i) + g(t_i') <= R.
(a) *Moduli.* Let u be one of lambda, t_i, t_i'. Then 2g(u) <= T' (for t_i, t_i' because 2R <= T'), so m(u)^2 >= e^{-2g(u)E} >=
e^{0.01E} eps. The product A(u) conj A(u) is balanced, so ||B_y(u)|^2 - |B_x(u)|^2| < eps <= m(u)^2/4. Hence |B_x(u)|, |B_y(u)| >= m(u)/2.
Put r(u) = B_y(u)/B_x(u). Then |r(u)| <= 2 and ||r(u)|^2 - 1| < 4 eps/m(u)^2 <= 4 eps e^{2g(u)E}.
(b) *Links.* Put P_0 = 1 and P_i = r(t_i) conj r(t_i') for 0 < i < J. By (a), ||P_i| - 1| <= 8 eps e^{2RE} =: eta, and eta <= 1/2
because 2R <= T' = T - 0.01. For 0 < i < J the product
    Pi_i = A(t_i) conj A(t_i') conj A(t_{i-1}) A(t_{i-1}')    (for i = 1 only the first two factors)
has the signed frequency y_i - y_{i-1} in (0,b], so it is balanced. Dividing Delta[Pi_i] by the product of its B_x-values, whose modulus is
>= 2^{-4} e^{-2RE} (for i = 1: >= 2^{-2} e^{-RE}), gives |P_i conj P_{i-1} - 1| < 16 eps e^{2RE}. Hence, for 1 <= i < J,
    |P_i - P_{i-1}| <= (|P_i conj P_{i-1} - 1| + ||P_{i-1}|^2 - 1|)/|P_{i-1}| <= 2(16 + 24) eps e^{2RE} = 80 eps e^{2RE},
so |P_{J-1} - 1| <= 80 J eps e^{2RE}.
(c) *The witness.* Pi_J = A(lambda) conj A(t_{J-1}) A(t_{J-1}') has the signed frequency lambda - y_{J-1} in (0,b]; its B_x-values
have a product of modulus >= 2^{-3} e^{-(g(lambda)+R)E}. So |r(lambda) conj P_{J-1} - 1| < 8 eps e^{(g(lambda)+R)E}, and with |r(lambda)| <= 2
    |r(lambda) - 1| <= |r(lambda)||1 - conj P_{J-1}| + |r(lambda) conj P_{J-1} - 1| <= (160J + 8) eps e^{max(2R, g(lambda)+R)E}.
(d) *Contradiction.* |r(lambda) - 1| = |D(lambda)|/|B_x(lambda)| >= |D(lambda)|/m(lambda) = 2 e^{-q(lambda)E}. By (5.2),
T - max(2R, g(lambda)+R) >= q(lambda) + 0.01. So 2 <= (160J+8) e^{-0.01E} <= e^{0.002E - 0.01E}, which is false. []

## 6. Transfer to traces without a factor n per letter

Let f be the last feature of the induction (order k <= D_* = 4^h), with outer parameter z_0 = e^{-s+iw} and inner parameters z_r. UB2
(separation section) puts Z_0* = z_0, Z_r* = z_r z_0 (1 <= r < k),
    F(Z) = sum_{1<=i_1<..<i_k<=n} Delta[prod_r X_{i_r}] Z_0^{i_1} prod_{r>=1} Z_r^{i_{r+1}-i_r},
and proves |F(Z*)| >= e^{-E_h-1}, xi_r := Re((1+Z_r*)/(1-Z_r*)) >= c_3 gamma with gamma = c_2 q_* Y^{-alpha}, and
W_* := sum_r log(1/(1-|Z_r*|)) <= C 4^h A_0. For v in C put w_r(v) = (1+v) xi_r + i Im((1+Z_r*)/(1-Z_r*)), Z_r(v) = (w_r(v)-1)/(w_r(v)+1).
With Z_r = q + p u_r the trace identity of UB2 is (prod_r Z_r) G(u) = p^k F(Z), where
    G(u) = sum_{1<=l_1<..<l_k<=n} Delta[T_{l_1..l_k}] u_0^{l_1-1} prod_{r>=1} u_r^{l_{r+1}-l_r-1}.

**Lemma 6.1.** If |Delta[T_I]| <= eps for all I with 1 <= |I| <= D_*, then with R' = 2q/(p c_3 gamma)
    log(1/eps) <= C (1+R') (E_h + W_* + k + 1),     1 + R' <= C Y^alpha/p.
Proof. (i) *Inside the trace disc.* Let |Z| < 1, w = (1+Z)/(1-Z) and Re w >= 2q/p; put u = (Z-q)/p. As p^2 - q^2 = p - q,
p^2 - |Z-q|^2 = p(1-|Z|^2) - q|1-Z|^2 = |1-Z|^2 (p Re w - q) >= (p/2)|1-Z|^2 Re w = (p/2)(1-|Z|^2).
So 1 - |u|^2 >= (1-|Z|^2)/(2p) and 1 - |u| >= (1-|u|^2)/2 >= (1-|Z|)/(4p).
(ii) *Geometric sums.* If |u_r| < 1 for all r, then |G(u)| <= eps prod_r sum_{m>=0} |u_r|^m = eps prod_r 1/(1-|u_r|), because the rank
tuples are mapped injectively to the exponents (l_1-1, l_2-l_1-1, ...). So, if Re w_r >= 2q/p and |Z_r| < 1 for all r,
    |F(Z)| = p^{-k} prod_r |Z_r| |G(u)| <= eps 4^k prod_r 1/(1-|Z_r|).
(iii) *The right line Re v = R'.* Re w_r(v) = (1+R') xi_r >= R' c_3 gamma = 2q/p. Since |w_r(v)+1| <= |w_r(0)+1| + xi_r|v| <= (1+|v|)|w_r(0)+1|,
    1 - |Z_r(v)|^2 = 4 Re w_r(v)/|w_r(v)+1|^2 >= 4 xi_r/((1+|v|)^2 |w_r(0)+1|^2) = (1-|Z_r*|^2)/(1+|v|)^2,
so 1 - |Z_r(v)| >= (1-|Z_r*|)/(2(1+|v|)^2). With (ii): log|F(Z(v))| <= log eps + W_* + k log 8 + 2k log(1+|v|). For Re v >= 0,
1 + |v| <= 2 max(2 + Re v, |Im v|) <= 2|2+v|. So g(v) := F(Z(v))/(2+v)^{2k} satisfies log|g(v)| <= log eps + W_* + k log 32 for Re v = R'.
(iv) *The left line Re v = -1/2.* UB2: log|g(v)| <= W_* + Ck + C. On the closed strip |Z_r(v)| < 1 and |2+v| >= 3/2, so g is bounded and
analytic. The three-lines estimate at v = 0, where the right line has the weight 1/(2R'+1), and log|g(0)| = log|F(Z*)| - 2k log 2
>= -E_h - 1 - 2k log 2 give
    log(1/eps) <= (2R'+1)(E_h + 1 + 2k log 2) + 2R'(W_* + Ck + C) + W_* + k log 32 <= C(1+R')(E_h + W_* + k + 1).
Finally R' <= C Y^alpha/p since q <= q_*. []
Compared with UB2, (4.22), the term k log(n/p) is gone. With k ~ 4^h ~ Y^2 it alone was of the order (log n)^3 for fixed q.

## 7. Proof of Proposition S and of Theorem M

**Proposition S.** Let 0 < q < 1. Run UB2's induction ("A scale schedule and the surviving signal") with mu = 5.84 in place of 7.98,
alpha = 0.001, and Proposition 5.1 in place of its Prop. 3.1: scales S_j as in UB2, h = ceil(log2 Y) + H, D_* = 4^h, A_0 = Q + log Y,
E_j = C_5 A_0 mu^j. The hypothesis on E in the j-th transition needs C_0(1 + k_{j-1} log(2k_{j-1}) + log H + log(1/S_j)) <= E_{j-1}. By
UB2 the bracket is <= C(1 + j 4^{j-1} + 4^{j-1} A_0 + 2^j A_0), and since mu > 4 the numbers j (4/mu)^{j-1} and 2^j/mu^{j-1} are bounded; so one
choice of C_5 works for all j. The rest of UB2's bookkeeping (k_j <= 4^j, log H <= C 4^j A_0, S_h <= 1/n, the damping of the gap parameters,
xi_r >= c_3 gamma, W_* <= C 4^h A_0) does not involve mu and is unchanged. So Lemma 6.1 applies with the last feature. If |Delta[T_I]| <= eps
for all |I| <= D_*, then
    log(1/eps) <= (C/p) Y^alpha (A_0 mu^h + 4^h A_0 + 4^h + 1) <= (C/p) A_0 Y^{log2 5.84 + 0.001},
since mu^h <= mu^{H+1} Y^{log2 mu}, 4^h <= 4^{H+1} Y^2 and log2 5.84 = 2.54597 > 2. Moreover A_0 Y^{2.547} = (QY) Y^{1.547} + Y^{2.547} log Y <=
C (log n) Y^{1.547}(1 + log Y), because Y <= QY <= C log n. As Y <= 2X, log(1/eps) <= C_7 p^{-1} (log n) X^{1.5472}. So for eps =
exp(-(C_7+1) p^{-1} (log n) X^{1.5472}) some I with |I| <= D_* has |E_y T_I - E_x T_I| = |Delta[T_I]| > eps. []

**Theorem M.** For q = 0 one trace suffices. Let 0 < q < 1 and eps as above. For x' != y' in {0,1}^n let I(x',y') be a set from
Proposition S. From N traces compute the empirical means M_I of the observables T_I in [0,1]. Compare x' and y' by the one of
E_{x'}T_I, E_{y'}T_I (I = I(x',y')) that is closer to M_I (ties arbitrarily). Output the word that wins all its comparisons, or any word
if there is none. If x is sent, a comparison (x,y') is lost only if |M_I - E_x T_I| >= eps/2. By Hoeffding's inequality this has
probability <= 2exp(-N eps^2/2). With N = ceil(2 eps^{-2}(n log 2 + log 6)) all 2^n - 1 comparisons of x are won with probability >= 2/3;
then the output is x. So
    log T(n,q,1/3) <= 2 log(1/eps) + log n + C <= C (1-q)^{-1} (log n) X^{1.5472} <= C (1-q)^{-1} (log n) X^{1.55}.
For delta < 1/3 use O(log(1/delta)) independent repetitions and the plurality vote. For fixed q, X <= 1 + log n. []

*Remarks.* (1) For 0 < q <= n^{-kappa} (kappa > 0 fixed), X <= 1 + 1/kappa, so polynomially many traces suffice, as in UB1.
(2) The statistics have at most 4^{ceil(log2 Y)+H} = O(Y^2) letters at fixed ranks, i.e. O((log n)^2) for fixed q.

## 8. What the result means, and the limits of the method

* *Bearing on the question.* For fixed q, delta: c (log n) log log n <= log T(n) <= C (log n)^{2.55} (lower bound from the
manuscript QLB). The upper exponent drops from 3 to 2.55. The order is still open, and so is the question whether
log T(n) = (log n)^{1+o(1)}.
* *Both modifications are needed.* With UB2's step (7.98) and Lemma 6.1 alone the exponent is log2(7.98) + 0.001 = 2.9974. With
Proposition 5.1 alone the term k log(n/p) still gives 3.
* *Floor of the method: 2.* (i) A step multiplies the number of letters by up to 4, and UB2's height term W_* ~ 4^h A_0 has exponent 2.
(ii) The cost of the chain is at least 4: if g = T/4 at all frequencies and q = 0, then every link of four factors costs 4g = T, and
the budget (5.1) allows this for T <= 4. So no choice of windows or pairs in this scheme gives an exponent below 2.
* *The constant 5.8 is not optimal.* [numerical, not claimed] With a witness-dependent R(lambda) = 2G/c'(|lambda|/s_1) in place of
the constant R, the exact minimisation gives the threshold T' = 5.49 (centre 2.0023), i.e. an exponent about 2.47. Making this
rigorous is a one-dimensional interval computation; it changes only the constant.
* *Where the loss sits.* The centre |w| <= 2.002 s of the Cauchy measure comes from the Gaussian window with four factors (UB2's
condition 4 rho^2 < 1); with a centred pivot the threshold would be 4.40. Chains with three factors (floor log2 3) cannot work in this
form: they need sums t_1 + t_2 of good frequencies to be good, and the Cauchy bulk near w ~ 2s contains no such sums in the worst case.

## 9. Literature and credit

*Read:* the sheet N203 and its records catalog/recheck/deep_check_N203_A/B/C.md; the earlier targets trace-reconstruction-order and
trace-reconstruction-worst-case; Burudgunte–Valiant–Wang, arXiv:2607.04073v1 (TeX source); the manuscripts [UB1] "A latest-anchor
induction with spectrally compact masks for worst-case trace reconstruction" (DOI 10.83295/argy-99np) and [UB2] "Uniform
quasipolynomial-time trace reconstruction" (DOI 10.83295/wutv-gb4e), both without named human authors, 5 October 2026, not
refereed (full texts read: UB2 in TeX, UB1 as PDF text); tool T1 (semi-one-sided-7, not needed).
*Searched (29–30 December 2026):* web search for improved upper bounds on worst-case trace reconstruction; arXiv listing of the
titles with "trace reconstruction", newest first. No later paper on the worst-case sample complexity was found; the newest relevant
entry is Burudgunte–Valiant–Wang (July 2026).
*Verdict:* Theorem M and Proposition S are NEW AS FAR AS WE CAN TELL.
*Credit.* The induction over scales with features, the Gaussian window, the Poisson bound, the contour conversion with loss 0.04E, the
scale schedule, the damping of gap parameters and the three-lines transfer are from UB2. Deficits of the values, a chain of pairs with
prescribed differences, and the quadratic minimisation over a Cauchy measure are from UB1 (its phase test). New here: the use of
UB1's chain, normalised by the values, inside UB2's step for two words, which gives the cost 5.84 (UB1 pays 8 because of its Gaussian
masks and larger pivot angles; UB2 pays 7.98 because its functional may be a positive functional without a word y); Lemma 6.1, which
removes the cost log n per letter; and the resulting exponent.

## 10. Numerical facts and checks

`code_A/constants.py` (interval arithmetic, output constants.txt): c(2.12) - 0.0005 >= 0.7150; mu(W) >= 0.46154 at |w| = 2.0023 s_1;
beta(0.4615) >= 0.17484; c'T'/4 >= 1.03496; T' min(c'/4, beta(0.4615)) >= 1.0123; the Cauchy tail outside [-2600 s_1, 2600 s_1] is
<= 0.000245; log2 5.84 < 2.5461. These are the only numerical facts used.
`code_A/check_witness.py` (evidence only): the cheapest functions (g,q) without a witness reach the budget 1.002 at T' = 5.73 for
|w| = 2.0023 s_1 (and at 5.61 for w = 0 and w = s_1); in 200000 random piecewise configurations at T' = 5.79 the smallest cost was 1.0127
(the proof gives >= 1.0123).

## 11. Steps an auditor should attack hardest

1. Lemma 5.3: the pointwise inequality (5.3) (two affine pieces; the case R > T'/2), and int_W g dmu <= G.
2. Lemma 5.2: the matching measure after the substitution, the removal of the tails, and that one c' serves all |y| <= rho s_1.
3. Lemma 5.4: every product is balanced (at most four factors, frequencies <= C_3 S, signed sum in [-b,b]); the case lambda <= b;
   the normalisations need 2g <= T' at every endpoint; the o(1) terms are absorbed by the margin 0.01E.
4. (W4): UB2's contour section with T = 5.8 (its tail e^{-20E} and total mass e^{0.005E} do not depend on T; T <= 19 is needed).
5. Lemma 6.1: the identity p^2 - |Z-q|^2 = p(1-|Z|^2) - q|1-Z|^2; the geometric sums; the right line now ends inside the trace disc.
6. Section 7: that UB2 uses 7.98 and n^k nowhere else (checked by a search in its TeX files: 7.98 in Prop. 3.1, the last display
   of the contour section and mu in the separation section; n^k only in the bound on the trace polydisc and (4.22)).
7. That "evaluation at y" is a positive moment functional of every order and fixes the wrong prefix, so UB2's lemmas apply.

## 12. Proposed sheet text (LaTeX; to be used only after an audit and a blind reconstruction)

New subsection of "Our progress":
```latex
\subsection*{A better upper bound: the power 2.55}
\begin{theorem*}
There is an absolute constant $C$ such that for all $n\ge2$ and $0\le q<1$
\[
\log T(n,q,\tfrac13)\le C(1-q)^{-1}(\log n)\,\mathcal X^{1.55},\qquad \mathcal X=1+\frac{\log n}{1+\log(1/q)} .
\]
So $\log T(n)\le C_{q,\delta}(\log n)^{2.55}$ for fixed $q,\delta\in(0,1)$ and all $n\ge3$.
\end{theorem*}
\noindent\emph{Idea of the proof.} The proof modifies two places of \cite{UB2}. There, one step of the induction multiplies
$\log\frac1{\text{signal}}$ by $7.98$ and the number of letters by at most $4$, and after about $\log_2\log n$ steps the passage to
traces costs $\log n$ for each of the about $(\log n)^2$ letters; both give the power $3$. (1) For two words $x,y$ the phases of the
windowed Fourier sums $F,G$ of a statistic can be compared along a chain of pairs of frequencies with prescribed differences, as in the
phase test of \cite{UB1}. Each link has four factors and is normalized by the sizes of the values, $|F|\approx e^{-gE}$, and not by the
differences $|F-G|\approx e^{-(g+q)E}$. A Poisson average bounds the mean of $g+q$ by $1$, and a quadratic minimization over a Cauchy measure
shows that one step costs only the factor $5.84$. (In \cite{UB2} the comparison word is replaced by a positive functional, which
allows only the normalization by differences; so this step does not improve the decoding algorithm there.) (2) In the last step the
generating functions are evaluated slightly inside the disc $\{q+(1-q)w:|w|\le1\}$. Then the sums over the ranks of the letters are
geometric, and the number of letters no longer costs a factor $\log n$ each. The exponent is $\log_2(5.84)+0.001<2.55$.

\noindent\emph{Limits.} The number of copies and the cost of a chain of links with four factors are at least $4$ per step, so this
method cannot give a power below $2$.

\noindent\emph{Credit.} The induction, the contour conversion and the transfer to traces are from \cite{UB2}, the normalization by
values and the quadratic minimization from \cite{UB1}; the combination and the transfer without a factor $n$ per letter are new as far
as we can tell.
```
"Literature status", last sentence: replace "$\log T(n)\le C_q(\log n)^3$" by "$\log T(n)\le C_q(\log n)^{2.55}$ (Section~\ref{sec:ours})".
"What remains open", first item: replace the display by
```latex
\[
c\,(\log n)\log\log n\;\le\;\log T(n)\;\le\;C_q\,(\log n)^{2.55}
\qquad\text{(fixed $q,\delta\in(0,1)$, every $c<\tfrac1{4\log2}$, large $n$)} .
\]
```
No new bibliography entries are needed.

## Appendix. Work log (history; the text above is authoritative)

### A.1 (17:25 PT) Reading done
Read: sheet N203; targets/trace-reconstruction-order (SKETCH, NOTE_A3, constructor_A2 header); deep_check_N203_A/B/C (line-by-line
records of the three manuscripts: lower bound QLB, upper bounds BVW, UB1, UB2); tool T1 (semi-one-sided-7). The manuscripts QLB,
UB1, UB2 themselves could not be downloaded (their site blocks automated access); BVW is on arXiv and was fetched. The records contain
all lemmas and constants, which is enough.
Structure of the gap (from the records):
- UB2: h ~ log2 log n stages, the damping scale squares (S_j ~ S_{j-1}^2); cost E_j = 7.98 E_{j-1}, number of letters k_j = 4 k_{j-1}.
  Final cost: E_h ~ (log n)^{2.997}, and the conversion into a bounded statistic costs k_h log n ~ (log n)^2 log n = (log n)^3.
  So BOTH factors (cost 8 and copies 4 per squaring) must be lowered for an exponent below 3.
- QLB: a step from N^{2^{-b}} to N uses 2^b old scores (cost factor 2 per squaring), the gain is only additive.

### A.2 (17:53 PT) Full texts of UB1 and UB2 read (public repository; working copies in /tmp only)
The complete text of UB2 (sections setup, separation, multiscale, contour) is available, so its Proposition 3.1 (one multiscale step)
can be modified with complete proofs. The final bound of UB2 is governed by three numbers of that step:
  m = number of copies (order k -> m k), here m = 4;  lambda = cost factor (signal e^{-E} -> e^{-lambda E}), here 7.98;
  angle budget: added parameters e^{-a+i theta}, a >= beta S', |theta| <= C S, i.e. the number of factors per gap N_j ~ 4^j.
Final cost: (1+R) E_h with E_h ~ lambda^{log2 log n}, plus k log(n/p) with k ~ m^{log2 log n}: both are (log n)^3 now.
Heuristic: with |F| = e^{-gE} (g = deficit) the new signal is e^{-(1 + sum of the other deficits)E}; cost is multiplicative only
where the deficits are about 1.

### A.3 (17:56 PT) Two observations on UB2 that seem to break the exponent 3 [heuristic, to be proved]
(O1) The term k log(n/p) with k <= 4^h ~ (log n)^2 letters (the second source of (log n)^3) comes from the crude bound
|G(u)| <= n^k eps on the closed polydisc |u_r| <= 1. If one interpolates to the line Re w = 2q/p instead of q/p, then the trace
variables u_r = (Z_r - q)/p lie strictly inside the disc and the rank sums converge geometrically: |G(u)| <= eps prod 1/(1-|u_r|).
The product is controlled by the "height" W_* <= C 4^h A_0 (sum of log 1/(1-|Z_r|)), which UB2 already bounds. So this source should
drop to (log n)^{2+o(1)}, and the exponent becomes max(log2 lambda, 2) + o(1), lambda = cost factor of one multiscale step.
(O2) lambda = 2 C_pair + C_single comes from two averages against a Cauchy density centred at omega/s. If the output pivot of the
previous step can be kept near angle 0, and if the deficits of the values themselves (not only of the differences) are used, the
optimum of the four-factor scheme is about 4.1 (computed: 4/c vs 1/m), against 7.98. So a target exponent about log2(4.5) ~ 2.2.
Plan: (a) prove O1; (b) improve lambda with complete proofs; (c) reassemble the final bound.

### A.4 (17:58 PT) O1 checked by hand; plan for lambda
O1 [checked, to be written]: on Re w_r >= 2q/p one has 1-|u_r| >= (1-|Z_r|)/4; on the line Re v = R', 1-|Z_r(v)| >= (1-|Z_r*|)/(2(1+|v|)^2).
So log|F| <= log eps + k log(1/p) + W_* + 2k log(4(1+|v|)) there, and dividing by (2+v)^{2k} the k log n term disappears:
log(1/eps) <= (C/p) Y^alpha (E_h + Y^2 A_0). With E_h ~ lambda^h this gives exponent log2(lambda) + o(1) as soon as lambda > 4.
Already with UB2's own lambda = 7.98: exponent 2.9974 < 3.
Lambda: replace the Gram chain by the phase chain (two words; quadruples between reference pairs, one triple at the witness).
Adversary problem: T* = max(2/m, 4/c), m = Cauchy mass of the window [-rho s, rho s] (centre omega/s <= 2.002), c = pair coverage at
difference rho s (UB2 Lemma 3.2). Near rho = 1.92: T* ~ 5.3 -> exponent ~ 2.41 (to be proved, mixtures of g, q to be excluded).

### A.5 (18:00 PT) WHERE I STAND (after a restart)
1. Source question: growth of T(n,q,delta); open part: order of log T(n) between c log n loglog n and C_q (log n)^3.
2. Target fixed: an upper bound log T(n) <= C_q (log n)^{gamma+o(1)} with gamma < 3, by modifying the manuscript UB2 (full text read).
3. Checked by hand, not yet written out: the term k log(n/p) (first source of the exponent 3) can be removed (O1, Section 3.4).
   With UB2's own step (cost factor 7.98) this alone gives gamma = log2 7.98 + 0.001 = 2.9974.
4. Next step: a better multiscale step for two words: phase chain with quadruples instead of the Gram chain; cost factor
   lambda = 1/(...) from an "adversary problem" for deficits g, q against a Cauchy measure; numerical LP first, then proof.
5. Expected lambda between 5 and 6, i.e. gamma = log2 lambda about 2.35-2.6.
6. Decisive open point: the exact value of the adversary problem (mixed strategies), and that the rest of UB2 (contour conversion,
   scale schedule, height bound) really goes through with the smaller lambda.
7. Not proved: anything about a lower bound; whether gamma can go below 2 (four copies per step force about (log n)^2).

### A.6 (18:24 PT) FIRST DECISION: line fixed, main mechanism found
Target: Theorem M: for fixed q, log T(n) <= C_q (log n)^{2.55}. Three ingredients, all with complete proofs (writing now):
(i) [proved, Sec. 6] transfer without the term k log(n/p): interpolate to the line Re w = 2q/p (O1).
(ii) [proved, Sec. 5] two-word phase chain with deficits g of the VALUES (not of the differences), as in UB1's phase test, but
    inside UB2's multiscale step (whose conversion loses only 0.04E and keeps the pivot in |omega| <= 2.002 s).
    Witness condition: 2g(l) < T, q(l) < T - R - max(g(l),R), R = 2G/c'. No witness => int(g+q) >= G + (T-2R)(mu(W) - 2G/T)
    (pointwise q >= (T-2R)(1-2g/T)); quadratic minimisation. Window [-2.12 s1, 2.12 s1]: c' = 0.715, mu(W) = 0.461 at
    centre 2.003 => min = 0.1748 T > 1.002 for T >= 5.74. So cost factor mu = 5.8 + 0.05 = 5.85 instead of 7.98.
(iii) assembly: (1+R)E_h with E_h ~ 5.85^{log2 Y}: exponent log2(5.85) + 0.001 = 2.549.
Floor of this method: uniform deficits give T >= 4, i.e. exponent >= 2 (four copies per squaring).
Positive functionals (UB2's algorithm) are NOT covered: the improvement uses two genuine words (sample complexity only).

### A.7 (18:40 PT) Self-audit and a numerical remark
Self-audit of Lemmas 5.2-5.4, 6.1 and Section 7 done (each inequality re-derived; grep of UB2's TeX: 7.98/7.94 occur only in
Prop. 3.1, Lemma 3.5, the last display of the contour section and mu in the separation section; n^k only in (4.13)/(4.20)-(4.23)).
Remark [numerical, not claimed]: with a witness-dependent R(lambda) = 2G/c'(|lambda|/s_1) the exact minimisation (adversary puts
g = T'/2 on the most central points first) gives the threshold T' = 5.49 at centre 2.0023 (4.40 at centre 0), i.e. exponent about
log2(5.55) = 2.47. Not used: it needs a rigorous one-dimensional computation and only changes a constant (no constant chasing).
Floor of the method: uniform deficits g = T/4 defeat every 4-factor chain below T = 4 (exponent 2); 3-factor chains fail for
sum-free sets of good frequencies (the Cauchy bulk near omega ~ 2 s_1 is sum-free), so the four-factor links are essential here.
Next: final clean version of this file (claims, ledger, proofs, sheet text), work log moved to an appendix.
