Curated by Paata Ivanisvili

# N129, all lists (constructor C, second report): hostile audit

Text audited: `n129_C2_audit_version.md` (md5 9abe8be75f7151be84743677c29c901d); statements: `blind_inputs/n129_C2_blind_statements.md`; programs:
`targets/turan-measurable-all-ratios-2/code_C2/`. Audit of 30 December 2026, 2:38 AM - 3:10 AM PT. No other report on this target was read. My programs: `n129_C2_audit_code/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Theorem H | **VALID** for all n >= 1, all real lists, all measurable E; r depends only on delta and b |
| Corollary H1 | **VALID**, but **not new**: it is contained in the theorem of the sheet N234 (issue 1) |
| Corollary H2 | **VALID** |
| Theorem L | **VALID** |
| Theorem L2 | **VALID**; the computation is correct, and it can be replaced by a short proof by hand (Section 5) |
| Lemma 6.1 | **VALID** |
| Lemma 7.1 | **VALID** |
| Proposition 8.1 | **VALID** (one cosmetic change, issue 5) |
| Corollary 8.2 | **VALID** (the meaning of o(m') should be written out, issue 4) |

I found no fatal error and no step that fails. Two points must be fixed before the text is used elsewhere: the credit for Corollary H1 (issue 1) and a wrong reference in Remark (3) of Section 1 (issue 2).
The other issues are cosmetic.

**What the reader should know about the strength of the results.** The number r of Theorem H is positive and absolute, but the proof gives an extremely small value: with the constants of the text log_10(1/r) is
about 3*10^3 to 6*10^5 (`size_of_r.py`, orientation only). The hypothesis of Theorem H forces every gap of E to have length at most (1-delta) r |I|. So with this r Theorem H and Corollary H2 say nothing
about a set E with one visible gap, for example a gap of length |I|/100.

**An addition of mine** (Section 8, not part of the audited text, needs its own check): the constant C_0 in Theorem H is not necessary. The same proof with one stopping index for a whole block of scales gives Theorem H for all
b > (log 2)/delta. Then 3.6 in Corollary H1 becomes any number > 2, and 0.55 in Corollary H2 becomes any number > 1/2.

## 2. Theorem H: order of the constants, table of steps

**Order.** (delta, b) -> eta with C_0+eta <= b-eta and ((log 2)+eta)/delta <= b-eta -> rho_0 -> r_0 = 1/K_0 -> eps (Lemma 3.3) -> K with Psi(K) <= log 2+eta -> C_5 = Psi(eps)/delta -> X_0 -> r = r_0X_0/2.
C_1, C_2 and Psi are absolute. The number n, the list, I, E and p enter only after r is fixed. So the uniformity in the list is real: no gap and no spread occurs in a constant.

| step | what I checked | result |
|---|---|---|
| (c') in Lemma 2.1 | gradient of the Poisson kernel is P/Y; (U) on J_k, (T) from J_0 to J_k; the series sum 4^{-k}2^k(k+1) converges, C_1 is about 21 | ok; see issue 6 |
| factorisation | g is bounded in H; no singular mass at finite points, because real zeros have finite order; no factor e^{i kappa z}, because the limit c_0 is not 0 | ok |
| (2.1) and (a) | signs recomputed; second proof in Section 3; numerically min of the ratio (right side)/(left side) in (a) = 1.000000000 | ok |
| (b) | local form at real zeros, lower bound of V by compactness, Phragmen-Lindelof | ok, short but complete; second proof in Section 3 |
| Lemma 2.2 | v >= 0 is harmonic since F has no zeros; Fatou; mass 1-(2/pi)arctan(a^{1/2}); Psi -> log 2 | ok; numerically the mean of v is log 2 + O(1/r) |
| Lemma 3.1 | k -> 0 at infinity, k -> -infinity at 0, continuity on (0,1]; C_0 = 1.278464..., e^{C_0} = 3.591121... (ball arithmetic) | ok |
| Lemma 3.2 | oscillation on the far cells, at most four near cells, density <= 1/delta | ok; numerically C_2 < 0.6 |
| Lemma 3.3 | Poisson integral of log(1+abs(u)) is 0.9297 < 1; strip of width 2 rho in (Z); Harnack 2 times 2; order rho_0, r_0, eps | ok |
| normalisation | one side of x_0 has length >= abs(I)/2; cells of length r_0X >= r_0X_0 are admitted; x_0 may be an end point of I; I may be open | ok |
| (4.1) | mu_X lives on E and is absolutely continuous, so sup_E may even be the essential supremum | ok |
| removal | the order drops by exactly 1; p_{j+1}(0) is not 0; the choice of lambda_(j) does not depend on X | ok |
| (4.2) | density <= 1/(delta X); here v_j >= 0 is needed, and it is true | ok |
| (4.3) | the three ranges of S_jX/m_j; the case j(X) = m; b-eta > 0 | ok |
| average in dX/X | S_j/m_j does not depend on X, so each j is in the middle range on a set of logarithmic length <= log(K/eps) | ok |
| small n | n = 1: abs(p) is constant and E is not empty; n = 2: one removal; no step needs a large n or a large m_j | ok |

**H1.** If abs(I\E) <= eps_1 abs(I) and abs(J) >= 10 eps_1 abs(I), then abs(E n J) >= 0.9 abs(J). Theorem H with delta = 0.9 and b = log 3.6 = 1.28093 > C_0 = 1.27846 > (log 2)/0.9 applies as soon as 10 eps_1 <= r(0.9, log 3.6).
So delta_1 = 1 - r/10, and 3.6 < 4 <= 4abs(I)/abs(E). **H2.** 2^{1/0.55} = 3.5264 < 3.5911 < 3.6. Both corollaries are correct.

**Answers to the questions asked in the task.**
* Uniformity in the list: yes. The spreads S_j enter only through the numbers S_jX/m_j, and these are compared with eps and K for every X; the gaps never enter.
* Order of the constants: consistent, r depends only on delta and b (list above).
* Measurable sets: only |E n J| >= delta|J| for cells J is used, and mu_X has a bounded density. No regularity of E is needed.
* End points of I: x_0 = max point may be an end point; then the whole of I is the side that is used. If x_0 is inside, the longer side has length >= |I|/2, which is the factor 1/2 in r.
* n = 1 and small n: included, there is no n_0.
* The constant 4 in Corollary H1: yes, the inequality with 4|I|/|E| holds, even with 3.6. But this is weaker than what is known for densities near 1 (issue 1).

## 3. The points that decide Theorem H, with my own derivation

**3.1 One removal costs at most log 2 + o(1) in the mean (a second proof of Lemmas 2.1 and 2.2).**

*Lemma A.* Let q have order m' >= 1 and extreme frequencies -S/2, S/2. For real t with q(t) not 0 put f(t) = log max(|q'/q - iS/2|, |q'/q + iS/2|) - log(S/2). Then f >= 0, and
(1/|J|) int_J f dt <= Psi(S|J|/m') for every interval J, with the function Psi of (2.3).

*Proof.* f >= 0, because iS/2 and -iS/2 have the distance S.
(i) Let first all frequencies lie in -S/2 + hZ, h > 0. Then q(z) = e^{-iSz/2}P(e^{ihz}) with a polynomial P of degree N = S/h, P(0) not 0, with zeros alpha_1, ..., alpha_N. Put beta_k = alpha_k if |alpha_k| >= 1,
beta_k = 1/conj(alpha_k) otherwise, and F(z) = -ih sum_k (1 - e^{ihz}/beta_k)^{-1}. If Im z > 0, then |e^{ihz}/beta_k| < 1, and Re (1-u)^{-1} > 1/2 for |u| < 1. So F is holomorphic in H and -Im F > hN/2 = S/2.
For real t let T_k = (1 - e^{iht}/alpha_k)^{-1}, T_k* = (1 - e^{iht}/beta_k)^{-1}. Then q'/q - iS/2 = -ih sum T_k and q'/q + iS/2 = ih sum (1-T_k). If |alpha_k| < 1, then T_k* = 1 - conj(T_k). So always
Im T_k* = Im T_k and Re T_k* = max(Re T_k, 1-Re T_k), which is at least |Re T_k| and at least |1-Re T_k|. Therefore both moduli are <= h|sum T_k*| = |F(t)|.
(ii) F + iS = O'/O with O(z) = prod_k (1 - e^{ihz}/beta_k). O is bounded without zeros in H, O -> 1 for Im z -> infinity, and |O| = const |q| on R. So log|O| is the Poisson integral of its boundary values, and (c') gives
|F| <= S + C_1m'/Y at the height Y. Now v = log|F| - log(S/2) is harmonic and >= 0 in H, f <= v on R, and the proof of Lemma 2.2 gives the claim.
(iii) In general approximate the list by lists as in (i) with the same coefficients and with spreads S_k >= S, S_k -> S. Then f_k -> f where q is not 0, f_k >= 0, and Fatou's lemma gives
int_J f <= liminf int_J f_k <= |J| Psi(S|J|/m'), because Psi decreases. QED

In (4.2) the integrand is <= f_j and f_j >= 0, so the density bound 1/(delta X) gives (4.2). The compactness argument in the proof of (b) is correct, but it is not needed.
Control: for q = (1-e^{iht})^{m'} one gets F = -im'h/(1-e^{ihz}), and the mean of v over whole periods is exactly log 2. So log 2 cannot be improved in this step.

**3.2 One chain for all scales.** The base point 0, the functions p_0, ..., p_m and the numbers S_j/m_j do not depend on X; only the measure mu_X does. For fixed X the inequality (4.3) holds with the bad term
C_5 #{j < m: eps < S_jX/m_j < K}. The same j is bad only for X in an interval of logarithmic length log(K/eps). So the mean of the bad term over X in [X_0,1] with respect to dX/X is at most
C_5 m log(K/eps)/log(1/X_0) <= eta m, for every list. This is the place where many scales are needed, and here nothing depends on the list.

## 4. The other claims: table of steps

| claim, step | what I checked | result |
|---|---|---|
| L, (A2) | Im m_theta(s) >= Im s (Cauchy-Schwarz); Boole's theorem gives the isometry of L^2(R); e^{ixs}H^2 is mapped into itself, that is L^2(x,infinity) into itself; so the part on (0,x) depends only on h 1_{(0,x)}; mean over theta | ok |
| L, (A1) | for k >= m+1 the mean of m_theta^k is prod(s-lambda_j) times the complete homogeneous polynomial of degree k-m-1 of the numbers s-lambda_j, divided by binom(k-1,m); so h_Lambda^ - 1 vanishes at all lambda_j; Paley-Wiener gives the support in [ess inf E, ess sup E] | ok |
| L, sweep | kappa is attained (finite dimension, abs(E) > 0, W bounded by W(0)); W^2 = constant + mixture of the functions 1_{(0,x)}; Cauchy-Schwarz on E^c n [0,1], a set of measure <= 1 | ok |
| L, test | 4715 random cases, n <= 8, up to three intervals, large gaps: K_Lambda(0;E)/kappa <= 1.0000 (2 is allowed) | ok |
| L, remark | the two-sided example: int_E cos^2(pi t) = 1/2-1/pi, so K_Lambda^2 >= 5.504 > 4 = (2 K_0)^2 | ok |
| L2, reduction | at a maximum point x_0 one side of I has relative density >= abs(E)/abs(I); cutting I at max E increases it; if x_0 is in the closure of E, nothing is to prove | ok |
| L2, (5.2), (i) | exact L^2 interval theorem with 2r-1 = 1+2dist/abs(J); sum(2k+1) = n^2; a component shorter than n^{-2} costs only a factor C | ok |
| L2, (ii) | min of the two quotients <= g/delta (mediant); W is nonincreasing and >= 1; Nikolskii; two-constant theorem, with a pole of order <= m at infinity | ok |
| L2, (iii) | g_E(0) <= phi(delta) (Remez); w grows if the gap is filled; the formula for X; 1500 random sets compared with elliptic integrals | ok |
| L2, last step | program reproduced (margin 0.0774); the corner rules are correct in all three variables; own ball arithmetic with 4800 boxes: margin > 0.05; proof by hand in Section 5 | ok |
| 6.1 | G maps H to H, has degree K and G(infinity) = infinity, so K real simple solutions, one between neighbouring poles; det(t-M(x)) = e(G(t)-x)prod(t-w_l); Ky Fan; at x = G(zeta) one more index enters, and theta_i > 0; sum theta_i t_i = ex + const | ok; random test ok |
| 7.1 | multilinearity; each entry of column i is e^{i w_i z} times a polynomial of degree <= k_i-1 | ok |
| 8.1 | as (4.2) with w dt; w is uniformly continuous; S abs(J)/m' is large for each piece J | ok, see issue 5 |
| 8.2 | induction; the removed function does not vanish at 0; at order 0 the left side is 0 | ok, see issue 4 |

## 5. Theorem L2: the last step without a computer

Notation of the text: E = [a,b] u [c,1], A = b-a, B = 1-c, g = c-b, delta = A+B in [3/4,1), x := 1-delta = a+g in (0,1/4], phi(r) = arccosh(2/r-1), gamma = arccosh(1+2g/delta),
sigma(delta) = log(4/delta)-phi(delta) = log 4 - 2log(1+x^{1/2}).

*Claim.* One of the inequalities phi(A/b) <= log(4/delta), phi(B) <= log(4/delta), gamma < sigma(delta) holds. (Since w <= 1, the third one gives w gamma <= sigma(delta); so neither the formula for w nor the program is needed.)

*Proof.* Let 0 < r <= 1 and u = (1-r)^{1/2}. Then e^{phi(r)} = (1+u)^2/(1-u^2) = (1+u)/(1-u). So phi(r) <= log(4/delta) if and only if u <= (4-delta)/(4+delta), that is, if and only if
1-r <= kappa, where kappa := ((4-delta)/(4+delta))^2 = ((3+x)/(5-x))^2.
Suppose that the first two inequalities are false. As 1-A/b = a/b and 1-B = c, this means a > kappa b and c > kappa. So B < 1-kappa and A = delta-B > kappa-x, which is positive, since kappa >= 9/25 > 1/4.
From a > kappa(a+A) we get a > kappa A/(1-kappa) > kappa(kappa-x)/(1-kappa). Hence
  0 <= g = x-a < x - kappa(kappa-x)/(1-kappa) = (x-kappa^2)/(1-kappa).                                        (5a)
kappa increases with x. Also x-kappa^2 increases on [0,1/4], since its derivative is 1 - 4((3+x)/(5-x))^3 * 8/(5-x)^2 >= 1 - 0.4543 > 0. By (5a) x-kappa^2 > 0, so the right side of (5a) is at most its value at x = 1/4.
There kappa = (13/19)^2 = 169/361, and the value is (1/4 - (169/361)^2)/(192/361) = 0.05799 < 0.058. So 1+2g/delta < 1+0.116/0.75 < 1.1547 and e^gamma < 1.1547+(1.1547^2-1)^{1/2} < 1.7321.
On the other side e^{sigma(delta)} >= e^{sigma(3/4)} = 4/(3/2)^2 = 16/9 > 1.7777. QED

The exponent in step (ii) is then m(g_E(0)+w gamma) <= m(phi(delta)+sigma(delta)) = m log(4/delta), as needed.

*Consequence.* For x < kappa^2, that is for |E| >= 0.805|I|, (5a) is impossible. Then it is always enough to discard one of the two intervals, and Theorem L2 follows from the exact interval theorem alone. Theorem L is needed only for
0.75 <= |E|/|I| < 0.805, and there only for gaps g < 0.058. (Check: `l2_hand_proof_check.py`, 2*10^7 random configurations.)

## 6. Issues, with the complete text of each fix

**Issue 1 (to be fixed; credit, not validity).** Corollary H1 is presented as a main result, but it follows from the theorem of the sheet N234 (paper `small-exceptional-sets`, Theorem 1.1). The sheet N129 already says that ratios near 1
are settled. Also the words "exact constant 4" are misleading there: for densities near 1 the constant 4 is not the best one. *New text:* "Corollary H1 is not new. By Theorem 1.1 of `small-exceptional-sets` there is an absolute C with
sup_I|p| <= exp{C n (log log(1/x))^2/log(1/x)} sup_E|p| for all n, all real lists and all measurable E in I with |I\E| <= x|I|, 0 < x <= 1/10. For n >= 2 we have n <= 2(n-1), and for n = 1 the modulus |p| is constant. So for every
A > 1 there is delta_A < 1 such that sup_I|p| <= A^{n-1} sup_E|p| whenever |E| >= delta_A|I|. Corollary H1 is the case A = 3.6. New in Theorem H are the densities that stay away from 1."

**Issue 2 (to be fixed; reference).** Remark (3) of Section 1 cites a formula (3.6), which does not exist. *New text:* "(3) For delta <= 1/4 replace (4.2) by the following form of constructor B's Proposition E1: for every eta > 0 there is
K(eta) such that, if S_jX >= K(eta)m_j and mu is a probability measure on [0,X] with density <= 1/(delta X), then int log|p_j'/p_j - i lambda_(j)| dmu - log(S_j/2) <= c(delta)+eta, where
c(delta) = (1/delta) int_0^delta -log sin(pi v/(4+2v)) dv. (E1 is stated for mu = 1_E dt/|E|. Its proof bounds the decreasing rearrangement of |F| on [0,X], and this covers all these mu.) So Theorem H holds for all
b > max(C_0, c(delta)), and c(delta) < log(4/delta) for delta <= 1/2." I checked the harmonic measure computation in E1 and the values: c(0.25) = 2.690 < log 16 = 2.773, c(0.5) = 2.057 < log 8 = 2.079.

**Issue 3 (cosmetic; credit).** Add to Section 2: "The function F and the statements (a), (b), (c) of Lemma 2.1 are already in constructor B's third report (`turan-measurable-sharp-B/constructor_B3.md`, (1.1), (1.2) and part (c)). The removal
of one of two farthest frequencies in an induction with geometric means over the original set is also the method of O. Friedland, arXiv:2606.24823, Sections 4 and 5. New here are the mean value log 2 (Lemma 2.2) and the average over scales."

**Issue 4 (cosmetic).** Corollary 8.2, *new text:* "For m' >= 1 let e(m') be the supremum of (log|q(0)| - int log|q|dmu - cm')^+ over all q of order m' with S(q) <= K(mu,eta)m'. It is finite by (U), since w is bounded. If e(m')/m' -> 0, then
log|q(0)| - int log|q|dmu <= cm + max_{1<=k<=m} e(k) = cm+o(m) for all q of order m. Proof: remove extreme frequencies with Proposition 8.1 until the order is some k with S <= Kk, or k = 0. Each step costs at most log 2+eta <= c."

**Issue 5 (cosmetic).** Proof of Proposition 8.1: "Divide E into intervals J of length X" is not possible in general. *New text:* "Omit components of E of length 0. Let X be at most the length of the shortest remaining component, and divide each
component into intervals J with X <= |J| <= 2X, with X so small that w varies by at most X_1 on each J. As Psi decreases, int_J v dt <= |J| Psi(S|J|/m') <= |J| Psi(SX/m')." The rest is unchanged.

**Issue 6 (cosmetic).** The input (U) is quoted from a report of this project. It has a short proof from the literature: by Nazarov's theorem (1993, Theorem 1.5, constant 316) for an interval J the set of t in J with
|q(t)| <= e^{-s} sup_J|q| has measure at most 316 e^{-s/m'}|J|. Integration over s > 0 gives (1/|J|) int_J (log sup_J|q| - log|q|) dt <= m'(1+log 316). This is (U) with 316e in place of 21, and only C_1 changes.
So Theorem H rests on classical results only (Turan, Nazarov, Langer).

**Issue 7 (cosmetic; program).** Part (ii) of `checkH.py` prints "largest single scale 21.3887" and "largest average over 13 scales 6.6859". Taken at face value they speak against the theorem: for E = I the average over a
long range of scales must be at most about C_0. They are rounding errors of double precision (sums that are very small on all of [0,X]). In 400-bit arithmetic I get at most 1.2765 for one scale and at most 0.74 for averages (`test_DX_adversarial.py`). Part (ii) should be deleted. The value 1.2823 > C_0 printed by `checkH2.py` (n = 2, S = 0.65) is a quadrature error
of its 400 points; the maximum over real zeros for n = 2 and S = 0.65, with exact integration, is 1.2706.

**Issue 8 (cosmetic).** Remark (1) of Section 1 ("fat Cantor sets, periodic sets with a tiny period") needs the addition: "if all gaps of E have length at most (1-delta)r|I|". This is necessary for the hypothesis of Theorem H.

**Issue 9 (cosmetic).** Comment (2) of Section 4 is a statement without proof. It can be replaced by Section 8 of this report, if that section passes a check.

## 7. Attempts to refute the statements numerically

Extremal values sup |p(0)|/sup_E|p| for fixed list and set (Lawson iteration, upper and lower bounds within 1 percent, order m <= 10, hill climbing over the lists; `test_H_extremal.py`, `test_H_resonant.py`). Growth = (value)^{1/m}.

| set E in [0,1], base point 0 | worst list found | largest growth | e^b of Theorem H | 4/abs(E) |
|---|---|---|---|---|
| [0.1,1] (one gap at the end point, density 0.9) | polynomials (all frequencies close together) | 1.80 | 3.591 | 4.44 |
| comb, 10 teeth, density 0.9 / 0.55 | polynomials | 1.15 / 1.44 | 3.591 | 4.44 / 7.27 |
| comb, 16 teeth, density 0.55, base point in the middle of a gap | resonant progression (large gaps) | 2.03 | 3.591 | 7.27 |
| the same, density 0.3 | resonant progression | 3.89 | 10.08 | 13.3 |
| set with gaps on several scales, density about 0.6 | polynomials | 1.44 | 3.591 | 6.75 |

In rows 1, 2 and 5 two and three clusters at all distances, progressions and random lists give smaller values. (Theorem H does not claim its bound for these sets, because their gaps are longer than r. The point of the test is that no list comes close to the bound.)
Lemmas 2.1 and 2.2 were tested with the exact formula of Section 3 (up to 420 zeros); with exact integration the mean of v exceeds log 2 by at most 1.8/r in 4793 samples with r = SX/m >= 30 (`test_lemma2.py`, `test_lemma2_large.py`).

## 8. Addition (mine, not audited): the constant C_0 is not needed

**Theorem H+.** Let 0 < delta <= 1 and b > (log 2)/delta. There is r = r(delta,b) > 0 such that the conclusion of Theorem H holds.

*Proof.* Notation of the text; k(z) = log|z| - int_0^1 log|t-z|dt.
(8a) C_3 := sup_{|w|=1} int_0^infinity k^+(sw) ds/s is finite: k <= C_0; k(z) <= log|z|+1+log 2 < 0 for |z| < 1/6; k(z) <= 1/|z| for |z| >= 2. (Numerically C_3 = 1.90.)
(8b) For every eta > 0 there are r_0 = 1/K_0, rho_0 and eps' > 0 such that: if q has order m' >= 1, q(0) is not 0, |E n J_i| >= delta|J_i| for all i and S(q)X <= eps'm', then D_X(q) <= eta m' + sum k^+(z/X), where the sum is over the zeros z of q
with |z| < (rho_0+1)X, and there are at most 2m' of them. This is the proof of Lemma 3.3: the bracket in (3.3) is at most k(z_k/X) + C_2r_0 log(2/(delta r_0)) + log(1+1/rho), because the proof of Lemma 3.2 bounds the difference between
dt and mu_X for every z. The count is (Z): m' + eps'm'(rho_0+1)/pi <= 2m'.
(8c) *Constants.* eta > 0 with ((log 2)+eta)/delta + 3 eta <= b; r_0, rho_0, eps' from (8b); l := 2C_3/eta; eps := eps'e^{-l}; K with Psi(K) <= log 2+eta; C_5 := Psi(eps)/delta; an integer B with C_5 log(K/eps) <= eta B l;
X_0 := e^{-Bl}; r := r_0X_0/2.
(8d) *Blocks.* Normalisation, p_0, ..., p_m and L as in Section 4 of the text. For i = 1, ..., B let U_i = [e^{-il}, e^{-(i-1)l}], and let j_i be the smallest j < m with S_j e^{-il} <= eps m_j (j_i = m if there is none). The new point is that
one uses the same index j_i for all X in U_i. If j < j_i and X is in U_i, then S_jX > eps m_j. So (4.2) gives, for X in U_i,
  mL <= D_X(p) <= (((log 2)+eta)/delta) m + C_5 #{j < m: eps < S_jX/m_j < K} + D_X(p_{j_i}).                          (8e)
Let j_i < m and q = p_{j_i}, m' = m_{j_i}. For all X in U_i we have S(q)X <= e^l eps m' = eps'm', so (8b) applies on the whole block. All zeros that occur satisfy |z| < (rho_0+1)e^{-(i-1)l}, so there are at most 2m' of them, and by (8a)
  int_{U_i} D_X(q) dX/X <= eta m l + 2m C_3 = 2 eta m l.
If j_i = m, then D_X(p_{j_i}) = 0. Integrate (8e) over [X_0,1] with respect to dX/X and divide by Bl = log(1/X_0):
  mL <= [ ((log 2)+eta)/delta + C_5 log(K/eps)/(Bl) + 2 eta ] m <= [ ((log 2)+eta)/delta + 3 eta ] m <= bm. QED

*Consequences.* (1) Corollary H1 holds with A^{n-1} for every A > 2 in place of 3.6^{n-1} (this is still contained in N234). (2) For every fixed delta > 1/2 there is r such that (T4) holds without loss for all lists and all measurable E in I with
|E n J| >= delta|J| for all intervals J in I, |J| >= r|I|, because 2^{1/delta} < 4 <= 4|I|/|E|. For 1/4 < delta <= 1/2 the same is true if |E|/|I| <= 4/(2^{1/delta}+tau), tau > 0 fixed, r = r(delta,tau). (3) With issue 2 one can take any
b > min((log 2)/delta, c(delta)), and this minimum is < log(4/delta) for every delta in (0,1].
*Limits.* For fixed delta < 1 the base does not tend to 1 for r -> 0: let E be a comb with a tiny period, p a Chebyshev polynomial for the resonant progression and the base point the middle of a gap. The growth is
s^{-1}+(s^{-2}-1)^{1/2}, s = sin(pi delta/2) (2.17 for delta = 0.55, where 2^{1/delta} = 3.53).
*Control.* The largest average of D_X(p)/m over 16 scales in [10^{-6},1] that hill climbing found for E = I is 0.716; log 2 = 0.693, C_0 = 1.278 (`test_blocks.py`).

## 9. What the results say about the question of the sheet N129

The question is the best absolute constant A in sup_I|p| <= (A|I|/|E|)^{n-1} sup_E|p| for measurable E and all real frequencies, in particular whether limsup A_n^{meas} = 4. **It stays open.** The known bounds
4*2^{-1/(n-1)} <= A_n^{meas} <= 21 do not change, and the constructor says correctly that (T4) is not proved at a fixed ratio.
* Theorem H and Corollary H2 give A = 4 for a new class of sets: relative density >= 0.55 (after a check of Section 8: >= any fixed number > 1/2) in all intervals of length >= r|I|. There is no condition on the list. But all gaps of such
  sets have length at most (1-delta)r|I| with a tiny r. A set E that lives on one scale (for example two or three intervals) is not in this class.
* Corollary H1 concerns ratios near 1. The sheet already says that these are settled (by N234). So the range of ratios that the sheet calls open does not become smaller.
* Theorem L2 gives A = 4 up to the factor n^4 for unions of two intervals with |E| >= (3/4)|I|. For |E| >= 0.805|I| this is immediate from the exact interval theorem; new is the range 0.75 <= |E|/|I| < 0.805.
* Corollary 8.2 says that for a fixed finite union E a large spread is not the obstacle, provided that the inequality for bounded normalized spread is known in the form of a mean of log|p| with a continuous density. Such an inequality is not known.
* Proposal for the sheet: add Theorem H (with H2) and Theorem L2 as partial results; do not list H1 as a new result.

## 10. Novelty and credit (short search, 30 December 2026)

Searches for Turan-Nazarov or Remez type inequalities with an explicit constant for sets of positive density on all scales gave nothing with a constant like 4 or 2^{1/delta}. Closest: O. Kovrizhkin (Proc. Amer. Math. Soc. 129 (2001),
arXiv:math/0012186; thick sets and n frequency intervals, constants not followed), O. Friedland (arXiv:2606.24823; geometric means and removal of one of two farthest frequencies, absolute constant not specified), O. Friedland and Y. Yomdin
(arXiv:1107.0039). So Theorem H for densities away from 1, the mean value log 2 of one removal and the average over the scales are new as far as I can tell. Not new: Corollary H1 (issue 1), the function F with (a), (b), (c)
(constructor B, issue 3), the averaging operator behind Theorem L (`turan-exact-l2`). Lemma 6.1 uses Ky Fan's theorem; Lemma 7.1 is elementary.

## 11. Not checked

* The exact L^2 interval theorem (used in Theorem L2) and Theorem U were taken as quoted. The properties (A1), (A2) of the averaging operator were proved again (Section 4), and Theorem U can be replaced by Nazarov's theorem (issue 6).
* Not claimed in the statements file and only read: the heuristic limit in Section 7, the consequences (O1)-(O3), the linear programs and the gaps (G1)-(G3) in Section 8 of the text. I verified the algebra of (7.1), (7.2) and the formula for
  d w_l/d t_k; the inequality for the canonical measure used in (7.2) was only tested (`test_canonical.py`, 3833 random sets, no violation). The numbers of `leak3.py` were reproduced (largest excess at |E| = 1/2: -0.0089; constant at most 6.34).
* My Section 8 needs an independent reader before it is used.
