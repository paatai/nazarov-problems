Curated by Paata Ivanisvili

# N234: a power rate for small exceptional sets in Turan's lemma (second attack, constructor A of N133)

Started Tuesday 29 December 2026, 20:22 PT; first complete proof 21:44 PT; the parameters were made explicit at 22:29 PT.

**Status: PROVED (constructor's claim). It answers one of the open questions of the sheet N234: "It is not even known whether B_inf(x) = O(x^c) for some c > 0." Yes, with c = 1/21 up to a power of the logarithm.**
*Not claimed:* that B_inf(x) = O(sqrt x) (open); a linear rate at the centre (open); any optimality of 1/21.
*State of the checks:* a separate hostile reader re-derived Section 3 in two rounds: first `power_rate_A.md` (md5 db6f5223174dcc8d1c9e4034e1821197, same proof with non-explicit parameters), then this report with the explicit parameters (md5 aaec9caa56622689231f8b2e9cccb161). Both times: correct, no gap. After the second round only the informal
text (this page, Sections 2, 4, 7) was corrected; in Section 3 one sentence on the constants was added at the end of 3.0. Not checked by that reader: the literature section, and the cited theorems themselves.
*Depends on:* (1) [OLD] = `targets/small-exceptional-sets/constructor_A.md` (audited), Sections P0-P4, P6 and the end of P8; (2) from N133, `targets/zygmund-exponent-7/constructor_A.md` (audited): Lemma 3 of Part III (linear Remez lemma) and Theorem B; (3) Nazarov's lemma for measurable sets (N93, Theorem 1.5);
(4) Halasz's theorem of 1983, only for the two ends of I and only through [OLD], P8.

## 1. Claims

> **Setting.** I = [0,1], |.| = Lebesgue measure. For n >= 1 an n-term sum is a function f(t) = sum_{k <= n} c_k e^{i omega_k t}, omega_k real (no condition on their size or on their gaps), c_k complex. For 0 < x < 1 let B_inf(x) be the upper limit, as n -> infinity, of
> (1/n) log sup{ sup_I|f| / sup_{I \ G}|f| : f an n-term sum, f not 0, G in I measurable, |G| <= x }.
>
> **Theorem P.** There are absolute constants c > 0 and C >= 1 such that for all beta in (0,1/2], all n >= C beta^{-8}, all n-term sums f and all measurable G in I with |G| <= c beta^{21} log^{-14}(e/beta):
>   sup_I |f| <= e^{5 beta n} sup_{I \ G} |f|.
>
> **Corollary P.** B_inf(x) <= C x^{1/21} log^{2/3}(e/x) for 0 < x <= 1/2. (Known lower bound: B_inf(x) >= log((1+sqrt x)/(1-sqrt x)) >= 2 sqrt x.)

## 2. Claim ledger

| claim | status | where |
|---|---|---|
| Lemma 5: a critical step of size M_b >= Y_0 loses only a factor 1 - 2 eps of measure | [proved] | 3.2-3.4 |
| Lemma 6: the early stage (only poly(1/beta) frequencies are met) in one shot | [proved], uses Theorem B of N133 | 3.5 |
| Proposition 7, Lemma 8, Theorem P, Corollary P | [proved] | 3.6, 3.7 |
| B_inf(x) = O(sqrt x) | open | |

*Idea.* The old proof follows the band around one frequency from coarse to fine scales and loses a constant factor of the measure of the set {|P_j| large} at each of ~ (1/beta) log(1/beta) critical steps; this gives only a logarithmic rate. Here a critical step b has a size M_b: up to a factor 2 this is the larger of the number of frequencies met in the step and of the jump lambda_b - lambda_{b+1} of the quantile level. (i) A critical step of large size (M_b >= Y_0 = poly(1/beta)) loses almost nothing: the parts of
P_{b+1} in short frequency intervals are small at typical points, so by Nazarov's lemma a part that matters contains many frequencies, hence only poly(1/beta) parts matter; near a given point they are polynomials of low degree times exponentials, and Nazarov's lemma for these few terms shows that |P_{b+1}| is large on a part
1 - eps of a neighbourhood. (ii) The critical steps of small size all lie in an early stage in which only poly(1/beta) frequencies are met; Theorem B of N133 (loss (n rho + 1) log^{17}(en), harmless for so few terms) treats this stage in one shot. So the total loss of measure is a power of beta.

# 3. Proof

## 3.0. Statement and conventions

Theorem P and Corollary P are stated in Section 1. We prove Theorem P with |G| <= x(beta), x(beta) defined below.

*Framework.* [OLD] denotes `targets/small-exceptional-sets/constructor_A.md` (audited). We use its Sections P0-P4 and P6 (Lemmas 1, 2, 3, 5) with the same letters: A, C_0 = log(2A), C_1 = log(32A), C_2, C_6; r = beta^2/1152, sigma_0 = beta/(32 C_2), kap = sigma_0/8,
H = 2^{21} kap^{-2}, C_4 = max{4C_0, 8 log(8/sigma_0)}, N_0 = 16 C_2 C_4/beta, D = 240 C_1 (1+C_4)/beta. Let L = 1/beta >= 2 and l_0 = log(eL) (>= 1). Then
  sigma_0, kap ~ L^{-1};  H ~ L^2;  r ~ L^{-2};  c <= C_4 <= C l_0;  N_0, D <= C L l_0;  D >= cL;  log(A/eps) <= C l_0;  m_0 := 500C_0D/sigma_0 <= C L^2 l_0.                                                       (0.0)
We change only the other constants of P3. Let Q be a large absolute constant (chosen last), and put
  eps = 1/(8(N_0+2)),  q = an integer in [Q L^4 l_0^3, 2Q L^4 l_0^3],  K = e^{2q},  Y_0 = Q^2 L^5 l_0^3,  n_0 = C_4Y_0/sigma_0 (<= C Q^2 L^6 l_0^4),  Y_1 = QL,  M' = Q^3 L^7 l_0^5,
  v_1 = Q^{-3} L^{-14} l_0^{-9},  rho = Q^{-4} L^{-14} l_0^{-9},  v_2 = Q^{-4} L^{-7} l_0^{-5},  x(beta) = Q^{-9} L^{-21} l_0^{-14}.
P0-P4 and P6 of [OLD] use only lower bounds for q and K (q >= 4, 1 + C_6/(q-3) <= e^{kap/16}, K >= 2H(C_2+1)^2/r), rho <= 1/8, |G| <= 1/4 and x(beta) <= rho (so that {u_J > 0} in Omega has measure <= rho); all this holds for Q large. So w_j = K n e^{qj}; P_j has its frequencies in |omega| < w_{j+1} and coincides with f for |omega| <= 2w_j; Q_j := P_{j+1} - P_j has z_j terms at most, all
with 2w_j < |omega| < w_{j+2}, and |Q_j| <= e^{Theta_j} on [0,1], Theta_j = lambda_j + C_0 z_j, if z_j >= 1 (Q_j = 0 if z_j = 0); |P_j(t)| <= (16A(1+|t|))^n on R, |P_j| <= e^{C_1 n} on [0,1]; u_j = log|P_j|; Omega = [2r,1-2r]; |{t in Omega : u_i > lambda_j}| <= rho for i >= j [as lambda_i <= lambda_j].
C, c, C_7, C_8, ... are absolute constants, independent of Q. "q is large" means: Q is large; q exceeds every fixed multiple of 1 + log(QL). After Q has been fixed it is an absolute constant, too; the constants c, C in Theorem P, Corollary P and in the bound for n(beta) depend on it.

(N) for limits: Nazarov's lemma holds for E*_m = exponential polynomials sum_j T_j(t)e^{i omega_j t}, sum(deg T_j + 1) <= m (limits of m-term sums). In the form used below: for g in E*_m, J an interval, 0 < eta < 1:
  |{t in J : |g(t)| <= (eta/A)^m sup_J |g|}| <= eta |J|.                                                                                                       (0.1)
[g not 0. If E is this set and |E| > eta|J|, then sup_J|g| <= (A|J|/|E|)^{m-1} sup_E|g| <= (A/eta)^{m-1} (eta/A)^m sup_J|g| < sup_J|g|, a contradiction.]

## 3.1. Two tools [proved]

**Lemma A (Taylor polynomials).** Let F be a finite sum of exponentials with frequencies in [omega'-W, omega'+W], t real, del > 0, a real, X >= 0, and log|F(t+tau)| <= a + X max(1,|tau|/del)^{1/4} for all real tau. Let 0 < theta <= 1/2 and let N >= 1 be an integer. Then there is a polynomial T, deg T < N, with
  |F(t+tau) - e^{i omega' tau} T(tau)| <= 2 exp(a + C_7 X + W del) theta^N   for |tau| <= theta del.
*Proof.* Phi(z) = F(t+z)e^{-i omega' z} is entire, of exponential type <= W and bounded on R. For z = x+iy, |z| <= del, y not 0, Lemma 1 of [OLD] (its first step) gives log|Phi(z)| <= W|y| + int P_{|y|}(v) log|Phi(x+v)| dv <= W del + a + X int P_{|y|}(v) (2 + |v|/del)^{1/4} dv <= W del + a + C_7 X, because |y| <= del.
By continuity this holds for |z| <= del. Cauchy's estimates bound the k-th Taylor coefficient of Phi at 0 by exp(a + C_7X + W del) del^{-k}; sum over k >= N. #

**Lemma B (Remez inequality for a thin set; from the linear Remez lemma of N133).** Let g lie in a translation invariant space contained in E*_m, of dimension m >= 1, J an interval, 0 < kap_0 <= 1/4, 0 < h <= kap_0|J|/16, S' a subset of J, |g| <= 1 on J \ S', |S' + [-3h,3h]| <= v|J| with v < 1. Then with Lam = log(|J|/h)
  log|g(t)| <= C_8 (1 + m v Lam/kap_0) Lam + C_8 log(em)   for t in J with dist(t, bd J) >= kap_0|J|.
*Proof.* Cut J into closed intervals of equal length h' in [h,2h). Let V be J minus the union of those of them that do not meet S'. Since v < 1, at least one of them does not meet S'. J \ V is a finite union of closed intervals of length >= h, |g| <= 1 there, and V + [-h,h] is contained in S' + [-3h,3h].
Now apply Lemma 3 of `targets/zygmund-exponent-7/part3_exponent_one_A.md` (exponentials e^{i omega t} instead of e^{2 pi i lambda t}; the constants do not change, because the frequencies are arbitrary) with w = h. #

**Theorem B of N133** (`targets/zygmund-exponent-7/constructor_A.md`, Section 1; sup form), for E*_m by passing to the limit: if g is in E*_m, J an interval, J' the concentric interval of length |J|/5, S' in J measurable, |S'| <= v|J|, 0 < v <= 1/100, |g| <= 1 on J \ S', then log sup_{J'} |g| <= C_9 (m v + 1) log^{17}(em).                       (1.1)

## 3.2. A large step: regular points [proved]

*Hypotheses of Sections 3.2-3.4 (H).* 0 <= b < J, z_b >= 1, M := M_b >= Y_0, w := w_b, ell >= 0, and
  (G)  Theta_{b-i} <= ell + D M e^i for all 0 <= i <= b with z_{b-i} >= 1, and n <= D M e^b;
  (M)  sigma_0 M/2 <= y <= D M, where y := ell - lambda_{b+1}.
Put S = {t in Omega : u_{b+1}(t) > ell - y}; so |S| <= rho. By [OLD], Lemma 3(ii), M <= C_2 n; hence M/w <= C_2 e^{-2q-qb}. For integers l >= 2 let
  del_l = e^{(l-1)q - q/4} M/w.   So del_2 = e^{3q/4}M/w <= C_2 e^{-5q/4},  del_l <= C_2 e^{-3q} for l <= b,  del_{l+1} = e^q del_l.   Let del_* = e^{q/8} del_2 = e^{7q/8}M/w.
The numbers del_2, del_* and del_l, l <= b, are < r^2/8 (q is large); only these are used.

**Definition.** t in [r/2,1-r/2] is *regular* if sup_{|tau| <= del_l} |P_{b-l}(t+tau)| <= e^{ell + 4DMe^l} for all integers l with 2 <= l <= b. (If b < 2, every t is regular.)

**Lemma 1 (growth at regular points).** If t is regular, then for all real tau and all j in {b-2,b-1,b,b+1}, j >= 0:   u_j(t+tau) <= ell + C_{10} D M max(1,|tau|/del_*)^{1/4}.
*Proof.* (1) t+tau in [0,1], b >= 2, |tau| <= del_b. Let l in [2,b] be minimal with |tau| <= del_l. P_j = P_{b-l} + sum of at most l+1 functions Q_{b-i}, i <= l, and |Q_{b-i}| <= e^{ell+DMe^l} on [0,1]. So |P_j(t+tau)| <= e^{ell+4DMe^l} + (l+1)e^{ell+DMe^l} <= e^{ell+5DMe^l}.
 If l >= 4, then |tau| > del_{l-1} = e^{(l-3)q}del_2, so |tau|/del_* >= e^{(l-3)7q/8} and e^{l-3} <= (|tau|/del_*)^{1/4}.
(2) t+tau in [0,1], and b < 2 or |tau| > del_b. u_j <= C_1 n <= C_1 D M e^b on [0,1]; and e^{b-2} <= (|tau|/del_*)^{1/4} if b >= 3, because then |tau|/del_* >= e^{(b-2)q - q/8} >= e^{(b-2)7q/8}. As ell >= 0, the claim follows.
(3) t+tau not in [0,1]. Then |tau| >= r/2 and u_j(t+tau) <= n log(16A(2+|tau|)) <= C n (|tau|/r)^{1/8}. Here n <= DMe^b <= e^2 D M del_2^{-1/8} (for b >= 2: e^{b-2} = (del_b/del_2)^{1/q}, del_b <= 1, q >= 8). So u_j(t+tau) <= C D M (|tau|/del_*)^{1/4} e^{q/32} (del_2/(r|tau|))^{1/8}, and the last two factors have a product <= e^{q/32}(2C_2e^{-5q/4}/r^2)^{1/8} <= 1. #

**Lemma 2 (points that are not regular).** If t in [r/2,1-r/2] is not regular, there is an l with 2 <= l <= b such that u_{b+1} > ell on a subset of [t-del_l,t+del_l] of measure >= (1-eps) 2del_l.
*Proof.* Let l be the largest integer in [2,b] with sup_{|tau| <= del_l}|P_{b-l}(t+tau)| > e^{ell+4DMe^l}; F := P_{b-l}, del' := e^{q/8}del_l.
 *Growth:* u_{b-l}(t+tau) <= ell + C_{11}DMe^l max(1,|tau|/del')^{1/4} for all real tau. Let t+tau in [0,1]. If l < b and |tau| <= del_b, let l' in [l+1,b] be minimal with |tau| <= del_{l'}. By the choice of l, |P_{b-l'}(t+tau)| <= e^{ell+4DMe^{l'}}, and F = P_{b-l'} + sum of Q_{b-i}, l < i <= l'; so |F(t+tau)| <= e^{ell+5DMe^{l'}}.
 If l' > l+1, then |tau|/del' > del_{l'-1}/del' >= e^{(l'-l-1)7q/8}, so e^{l'-l-1} <= (|tau|/del')^{1/4}. If l = b, use u_{b-l} <= C_1 n <= C_1DMe^b; if l < b and |tau| > del_b, use the same bound and (|tau|/del')^{1/4} >= e^{((b-l)q - q/8)/4} >= e^{b-l}. If t+tau is not in [0,1], then as in (3) above
 u_{b-l}(t+tau) <= C n (|tau|/r)^{1/8} <= C DMe^l del_l^{-1/8}(|tau|/r)^{1/8} = C DMe^l (|tau|/del')^{1/4} e^{q/32}(del_l/(r|tau|))^{1/8}, and the last two factors have a product <= 1, since del_l <= C_2e^{-3q}.
 *Taylor polynomial:* the frequencies of F lie in |omega| < W := w_{b-l+1} = e^{q(1-l)}w, and W del' = e^{-q/8}M <= M. Lemma A with a = ell, X = C_{11}DMe^l, del', theta = e^{-q/8} (theta del' = del_l) and N = ceil(8(C_7C_{11}+1)DMe^l/q) gives |F(t+tau) - T(tau)| <= 2exp(ell + C_7C_{11}DMe^l + M - qN/8) <= 2e^{ell} for |tau| <= del_l, deg T < N.
 So sup|T| >= e^{ell+4DMe^l} - 2e^{ell} >= (1/2)e^{ell+4DMe^l} on [-del_l,del_l]. By (0.1) (eta = eps, m = N) |T| > (eps/A)^N (1/2) e^{ell+4DMe^l} >= (1/2)e^{ell+3.5DMe^l} on a part >= 1-eps, because N log(A/eps) <= (1/2)DMe^l (q is large compared with log(A/eps), and DM >= Y_0). There
 |P_{b+1}| >= |F| - sum_{i=0}^{l}|Q_{b-i}| >= (1/2)e^{ell+3.5DMe^l} - 2e^{ell} - (l+1)e^{ell+DMe^l} > e^{ell}. #

## 3.3. A large step: free points and relevant parts [proved]

Put T* = {u in [5r/2,1-5r/2] : u is regular and |S cap [u-4del_2,u+4del_2]| <= v_1 del_2} ("typical points").
**|T*| >= 3/4.** If u in [5r/2,1-5r/2] is not regular, then by Lemma 2 the density of S in some interval with centre u is >= 1-eps; if the second condition fails, it is >= v_1/8. By the maximal theorem the exceptional set has measure <= C|S|/v_1 <= C rho/v_1 = C/Q <= 1/8, and 5r <= 1/8.

*Few frequencies.* As C_0 z_{b-i} = Theta_{b-i} - lambda_{b-i} <= ell + DMe^i - lambda_{b+1} = y + DMe^i <= 2DMe^i, we have z_b + z_{b-1} + z_{b-2} <= 25DM (b >= 2). If b < 2, then n <= eDM.                                              (3.1)

**Lemma 3 (free points).** If u is in T*, then |P_{b+1}| <= e^{ell - 0.9y} on [u-del_2,u+del_2].
*Proof.* Let W = w_{b+2} = e^{2q}w (the frequencies of P_{b+1} lie in |omega| < W), R = y/(50W), S' = {x in [u-2del_2,u+2del_2] : u_{b+1}(x) > ell - 0.95y}.
 (a) *S' is thin.* Let x in S' and k_R as in Lemma 1 of [OLD]: u_{b+1}(x) <= WR/2 + int k_R(v)u_{b+1}(x+v)dv. Here u_{b+1}(x+v) <= ell - y if x+v is in [u +- 4del_2] \ S; <= ell + 2C_{10}DM if x+v is in S cap [u +- 4del_2]; <= ell + 2C_{10}DM(|v|/del_2)^{1/4} otherwise, and then |v| >= 2del_2.
 Since k_R(v) <= 4R/v^2 and R/del_2 = y e^{-11q/4}/(50M) <= De^{-11q/4}, the last part contributes at most C D^2 M e^{-11q/4} <= y/100 to the integral of (u_{b+1}-ell)^+ and has k_R-mass <= 1/100. With p = k_R-mass of S cap [u +- 4del_2] - x we get
 ell - 0.95y < y/100 + ell - y(1 - p - 1/100) + 2C_{10}DM p + y/100, so p >= 0.02 y/(y + 2C_{10}DM) >= p_0 := c sigma_0/D (use (M)). As k_R <= 1/R and the k_R-mass of |v| > 16R/p_0 is <= p_0/2, |S cap [x +- 16R/p_0]| >= p_0R/2. By Vitali's covering lemma for the intervals [x +- (16/p_0 + 1)R], x in S',
   |S' + [-R,R]| <= (C/p_0^2)|S cap [u +- 4del_2]| <= (C/p_0^2) v_1 del_2   (note that 2del_2 + 16R/p_0 < 4del_2).
 (b) *Few terms.* On J = [u-2del_2,u+2del_2] we have P_{b+1} = g + err, |err| <= 2e^{ell-y}, with g in a translation invariant space in E*_m, m <= 26DM. For b < 2 take g = P_{b+1}. For b >= 2 only P_{b-2} has to be replaced by a polynomial times 1: its frequencies satisfy |omega| < w_{b-1} = e^{-q}w; Lemma A with t = u, a = ell,
 X = C_{10}DM, del = del_* (Lemma 1), theta = 2e^{-q/8} <= e^{-q/9}, N = ceil(9(C_7C_{10}+3)DM/q) and w_{b-1}del_* = e^{-q/8}M <= M gives an error <= 2exp(ell + C_7C_{10}DM + M - qN/9) <= 2e^{ell-DM} <= 2e^{ell-y}; and N <= DM.
 (c) Off S' we have |g| <= 3e^{ell-0.95y} on J. Lemma B with kap_0 = 1/4, h = R/3, v = (C/p_0^2)v_1, Lam = log(12del_2/R) = log(600e^{11q/4}M/y) <= 3q (h <= kap_0|J|/16 and v < 1, since R/del_2 <= De^{-11q/4} and v <= C/Q) gives on [u-del_2,u+del_2]
 log|g| <= log 3 + ell - 0.95y + C_8(1 + 26DM v 12q)3q + C_8 log(26eDM) <= ell - 0.92y, because y >= sigma_0M/2 is large compared with log(DM), y >= sigma_0Y_0/2 >= cQ^2L^4l_0^3 >= (cQ/2)q is large compared with q, and by (0.0)
 DMvq^2 <= C(L l_0)(L^4l_0^2)(Q^{-3}L^{-14}l_0^{-9})(4Q^2L^8l_0^6)M = (C/Q)L^{-1}M is small compared with y >= cL^{-1}M. #

*Parts.* Let xi = e^{-q/2}w, N_* the power of 2 in [M,2M), chi(tau) = (sin tau/(pi tau)) b_{N_*}(tau) ([OLD], Lemma 2(ii)). Its symbol hat chi = 1_{[-1,1]} * beta_{N_*} is supported in [-5/4,5/4], is 1 on [-3/4,3/4], and sum_{v in Z} hat chi(omega - 2v) = 1. For v in Z let R_v be the part of P_{b+1} in which the
coefficient of e^{i omega t} is multiplied by hat chi(omega/xi - 2v): R_v = P_{b+1} * psi_v, psi_v(tau) = xi chi(xi tau)e^{2iv xi tau}. So P_{b+1} = sum_v R_v.
Bounds: ||psi_v||_1 = ||chi||_1 <= C log(HM) (as (8.1) of [OLD]), and by (2.1) of [OLD], for |tau| >= del_2: |psi_v(tau)| <= |tau|^{-1} exp(M - e^{q/9}M(|tau|/del_2)^{1/2}), because 2N_* xi del_2/H >= 2e^{q/4}M^2/H >= e^{2q/9}M^2.                      (3.2)

**Lemma 4 (relevant parts).** There is a set Rel of at most m_0 := 500C_0D/sigma_0 integers v, v not 0, such that P_{b+1} = R_0 + sum_{v in Rel} R_v + E_0 with |E_0| <= e^{ell-y/2} on [0,1].
*Proof.* Let v be not 0 and u in T*. By Lemma 3, (3.2) and Lemma 1, |R_v(u)| <= ||chi||_1 e^{ell-0.9y} + int_{|tau| >= del_2} |tau|^{-1} exp(ell + M - e^{q/9}M(|tau|/del_2)^{1/2} + C_{10}DM(|tau|/del_2)^{1/4}) dtau <= e^{ell-0.85y} + e^{ell-2DM} <= e^{ell-0.8y}. Let q_v be the number of frequencies of R_v.
They satisfy |omega| > (3/4)xi, so (if b >= 2) they are not frequencies of P_{b-2}, and |omega/xi - 2v| < 5/4; every omega satisfies this for at most two v; so by (3.1) sum_{v not 0} q_v <= 50DM. By (N) on [0,1] with the set T*, |R_v| <= (2A)^{q_v}e^{ell-0.8y} = e^{C_0q_v+ell-0.8y} on [0,1]. Let Rel = {v not 0 : C_0q_v > 0.2y}; #Rel <= 50DM C_0/(0.2y) <= m_0.
The others with q_v >= 1 are at most 50DM in number, and their sum is <= 50DM e^{ell-0.6y} <= e^{ell-y/2}. #

## 3.4. A large step loses no measure [proved]

Let eta = C_2 e^{-5q/4}.
**Lemma 5.** Let (H) hold, r <= r' <= 2r, Y in [r',1-r'] measurable and u_b > ell on Y. Then Y' := {t in [r'-eta,1-r'+eta] : u_{b+1}(t) > ell - kap M} satisfies |Y'| >= (1-2eps)|Y|.
*Proof.* *Claim:* every t in Y is the centre of an interval I_t in [t-eta,t+eta], |I_t| > 0, on which u_{b+1} > ell - kap M on a part >= 1-eps.
 If t is not regular, this is Lemma 2 (del_l <= C_2e^{-3q}). Let t be regular and Delta = e^{q/8}M/w (<= C_2e^{q/8-2q} <= eta), I_t = [t-Delta,t+Delta].
 (1) *sup_{I_t}|P_{b+1}| >= e^{ell}/4.* P_b = P_{b+1} * nu_b, where by (4.3) of [OLD] ||nu_b||_1 <= 2, |nu_b(tau)| <= w|phi(w tau)| exp(kap M/16 - (Mw|tau|/H)^{1/2}), ||phi||_1 <= 2. For |tau| >= Delta, (Mw|tau|/H)^{1/2} = (e^{q/8}M^2/H)^{1/2}(|tau|/Delta)^{1/2} >= e^{q/17}M(|tau|/Delta)^{1/2}, and
 by Lemma 1 u_{b+1}(t-tau) <= ell + C_{10}DM(|tau|/Delta)^{1/4}. So the part |tau| >= Delta of the convolution is at most 2e^{ell-M} <= e^{ell}/2, and e^{ell} < |P_b(t)| <= 2 sup_{I_t}|P_{b+1}| + e^{ell}/2.
 (2) *Few terms.* Let v in Rel or v = 0. By (3.2), Lemma 1 and (a+b)^{1/4} <= a^{1/4}+b^{1/4}, |R_v(t+tau)| <= int |psi_v(tau')||P_{b+1}(t+tau-tau')|dtau' gives log|R_v(t+tau)| <= ell + C_{12}DM max(1,|tau|/del_*)^{1/4} for all real tau. The frequencies of R_v lie in |omega - 2v xi| < (5/4)xi.
 Lemma A with omega' = 2v xi, W = (5/4)xi, del = e^{q/4}M/w (<= del_*), X = C_{12}DM, theta = e^{-q/8} (theta del = Delta), W del = (5/4)e^{-q/4}M <= M and N = ceil(8(C_7C_{12}+3)DM/q) gives a polynomial T_v, deg T_v < N, with |R_v(t+tau) - e^{2iv xi tau}T_v(tau)| <= 2e^{ell-2DM} for |tau| <= Delta.
 With Lemma 4: on I_t, P_{b+1} = g + err, g in E*_m, m = (m_0+1)N, |err| <= 2(m_0+1)e^{ell-2DM} + e^{ell-y/2} <= 2e^{ell - sigma_0M/4} <= (1/2)e^{ell - kap M}, since y >= sigma_0M/2, kap = sigma_0/8 and sigma_0M >= sigma_0Y_0 is large.
 (3) sup_{I_t}|g| >= e^{ell}/8. By (0.1) with eta = eps, |g| > (eps/A)^m e^{ell}/8 on a part >= 1-eps of I_t. Here m log(A/eps) <= (m_0+1)(8(C_7C_{12}+3)DM/q + 1) log(A/eps) <= kap M/2, because by (0.0) m_0 D log(A/eps)/q <= C L^3l_0^3/(QL^4l_0^3) = (C/Q)L^{-1} is small compared with kap >= cL^{-1}, and m_0 log(A/eps) <= CL^2l_0^2 is small compared with kap Y_0 >= cQ^2L^4l_0^3.
 So there |P_{b+1}| >= (1/8)e^{ell-kap M/2} - (1/2)e^{ell-kap M} > e^{ell-kap M}. This proves the claim.
 *Covering.* Let Y_c be a compact subset of Y. The interiors of the I_t, t in Y_c, cover Y_c; take a finite subcover in which no point lies in more than two of the intervals, and let U be its union. The part of U where u_{b+1} <= ell - kap M has measure <= eps sum|I_t| <= 2eps|U|. So |Y'| >= (1-2eps)|U| >= (1-2eps)|Y_c|. #

*Remark.* For the example ((1+cos wx)/2)^M of a peaky function the lemma does not apply, because (M) fails: there y <= C rho M.

## 3.5. The early stage in one shot [proved]

From now on, until the end of Section 3.6, we assume lambda_0 >= beta n and take mu in [beta n/2, beta n) from [OLD], Lemma 5; j_*, y_b = mu - lambda_b, S_b = sum_{j_* <= i < b, z_i >= 1} M_i (b > j_*), S_{j_*} := 0, "bad", "good" as there. So y_b >= sigma_0 S_b for j_* < b <= J; at most 1+N_0 indices are bad;
if b is bad, then Theta_{b-i} <= mu + (D/2)M_b e^i (0 <= i <= b, z_{b-i} >= 1) and n <= D M_b e^b; |{t in Omega : u_{j_*} > mu}| > rho.
Let b_1 be the smallest b in (j_*,J] with S_b >= n_0. We define a: if b_1 exists and M_{b_1-1} >= Y_0, then a = b_1 - 1; if b_1 exists and M_{b_1-1} < Y_0, then a = b_1; if b_1 does not exist, a = J. In all cases j_* <= a <= J and S_a <= n_0 + Y_0 <= 2n_0.

**Lemma 6.** If a > j_*, then |{t in [3r/2,1-3r/2] : u_a(t) > mu - Y_1}| >= (v_2/6) rho.   (If a = j_*, then |{t in Omega : u_a > mu}| > rho.)
*Proof.* Let b = j_*, w = w_b, M = M_b; b is bad. As a > b, 1 <= M <= S_a <= 2n_0. From n <= DMe^b <= 2Dn_0e^b and n >= n(beta) we get b >= 2.
 *Bounds.* For b < i < a with z_i >= 1: Theta_i = lambda_i + C_0z_i <= mu + C_0M_i <= mu + 2C_0n_0; there are at most 2n_0 such i (each M_i >= 1). So sum_{b<i<a}|Q_i| <= 2n_0 e^{mu+2C_0n_0} <= e^{mu+M'} on [0,1] (3C_0n_0 <= CQ^2L^6l_0^4 <= M').
 *Lemmas 1 and 2 hold with M' in place of M, ell = mu and P_a in place of P_{b+1}.* Indeed (G) holds for M' because M <= 2n_0 <= M'; Y_0 <= M'; M'/w <= M'/(e^{2q+qb}n) <= C_2e^{-2q-qb}; and in both proofs the sums of the Q_{b-i}, i <= l, are increased only by the sum just estimated. We denote the corresponding lengths by del_l', del_2', del_*' (M' in place of M).
 Let t in Y := {t in Omega : u_b(t) > mu}. *Claim:* t is the centre of an interval J_t of length <= e^{-2q} on which u_a > mu - Y_1 on a part >= v_2. If t is not regular (with M'), this is Lemma 2. Let t be regular.
 (1) Let Delta' = e^{q/8}M'/w, I_t = [t-Delta',t+Delta']. sup_{I_t}|P_a| >= e^{mu}/4: P_b = P_a * nu_b, because P_b = f * nu_b and P_a has the coefficients of f where the symbol of nu_b is not 0 (|omega| < w_{b+1} <= w_a). Here |nu_b(tau)| <= w|phi(w tau)|exp(kap M/16 - (Mw|tau|/H)^{1/2}) with M >= 1, and for |tau| >= Delta'
  (Mw|tau|/H)^{1/2} - kap M/16 >= (e^{q/8}M'/H)^{1/2}(|tau|/Delta')^{1/2} - M' >= 2C_{10}DM'(|tau|/Delta')^{1/4} + 4, since e^{q/8} exceeds every fixed power of QL. With Lemma 1 the part |tau| >= Delta' of the convolution is <= 2e^{mu-4} <= e^{mu}/2, and e^{mu} < |P_b(t)| <= 2sup_{I_t}|P_a| + e^{mu}/2.
 (2) Let J_t = [t-del_2',t+del_2']. On J_t, P_a = g + err, g in E*_m, m <= 2M', |err| <= 2e^{mu-DM'}: P_a = P_{b-2} + Q_{b-2} + Q_{b-1} + sum_{b<=i<a}Q_i. The Q's have at most z_{b-2}+z_{b-1}+S_a frequencies; C_0z_{b-i} = Theta_{b-i} - lambda_{b-i} <= (D/2)Me^i, as lambda_{b-i} >= lambda_b > mu; so this number is <= 6DM + 2n_0 <= 14Dn_0 <= CQ^2L^7l_0^5 <= M'.
  P_{b-2} is replaced by a polynomial of degree < N = ceil(9(C_7C_{10}+3)DM'/q) <= M' exactly as in part (b) of the proof of Lemma 3 (with M' for M).
 (3) Let v be the density of {u_a > mu - Y_1} in J_t. If v < v_2 (<= 1/100), then |g| <= 2e^{mu-Y_1} on J_t off this set, and (1.1) for J_t (I_t lies in the middle fifth of J_t) gives e^{mu}/8 <= sup_{I_t}|g| <= 2e^{mu-Y_1}exp(C_9(m v_2 + 1)log^{17}(em)). As m v_2 <= 2/Q <= 1, log(em) <= C l_0 log(eQ) and l_0^{17} <= CL,
  this gives QL = Y_1 <= log 16 + 2C_9 log^{17}(em) <= C L log^{17}(eQ), which is false for Q large. So v >= v_2.
 By Vitali's covering lemma for the J_t, t in Y, |{t in [3r/2,1-3r/2] : u_a > mu - Y_1}| >= v_2|Y|/6 >= (v_2/6)rho (recall Y in [2r,1-2r], |J_t| <= e^{-2q}). #

## 3.6. The path from a to J; lambda_0 < beta n [proved]

**Proposition 7.** If n >= n(beta) and |G| <= x(beta), then lambda_0 < beta n (for every centre omega_0).
*Proof.* Suppose lambda_0 >= beta n; notation of Section 3.5. We define for b = a, ..., J numbers ell_b, r_b and measurable Y_b in [r_b,1-r_b] with u_b > ell_b on Y_b; H_b := mu - ell_b. Start: r_a = 3r/2; if a > j_*, ell_a = mu - Y_1 and Y_a is the set of Lemma 6; if a = j_*, ell_a = mu and Y_a = {t in Omega : u_a > mu}. So |Y_a| >= (v_2/6)rho.
Step from b to b+1 (a <= b < J):
 - z_b = 0: nothing changes (P_{b+1} = P_b).
 - b good (b > j_*, y_b > C_4M_b): ell_{b+1} = ell_b - 2e^{-y_b/2}, r_{b+1} = r_b, Y_{b+1} = Y_b.
 - b bad: ell_{b+1} = ell_b - kap M_b, r_{b+1} = r_b - eta, Y_{b+1} = the set Y' of Lemma 5 (with ell = ell_b, r' = r_b, Y = Y_b).
*Size of H_b.* By construction H_b <= Y_1 + kap sum_{bad i in [a,b)} M_i + sum_{good i in [a,b)} 2e^{-y_i/2}. For the k-th good index i > j_* we have y_i > C_4M_i >= C_4 and y_i >= sigma_0S_i >= sigma_0k (S_i contains M_{j_*} and the M's of the k-1 earlier good indices); so the last sum is <= sum_k 2e^{-(C_4+sigma_0k)/4} <= (8/sigma_0)e^{-C_4/4} <= 1.
 If b >= b_1, then S_b >= n_0 and y_b >= sigma_0S_b >= sigma_0n_0 = C_4Y_0 >= 16Y_1 >= 16; moreover kap sum M_i <= kap S_b <= (kap/sigma_0)y_b = y_b/8. Hence
   H_b <= y_b/16 + y_b/8 + y_b/16 = y_b/4   for b >= b_1;     H_a <= Y_1.                                                                                                       (6.1)
*The steps are possible.* The indices b with a <= b < J satisfy b >= b_1, or b = a = b_1 - 1 and M_a >= Y_0.
 Good b: H_b <= y_b/4 (for b = a = b_1-1: y_a > C_4M_a >= C_4Y_0 >= 4Y_1). As C_0M_b < C_0y_b/C_4 <= y_b/4, Theta_b = lambda_b + C_0z_b <= mu - (3/4)y_b <= ell_b - y_b/2, and on Y_b |P_{b+1}| >= |P_b| - e^{Theta_b} > e^{ell_b}(1 - e^{-y_b/2}) >= e^{ell_b - 2e^{-y_b/2}}.
 Bad b: (H) holds with ell = ell_b. First, M_b >= Y_0: for b >= b_1 (> j_*) C_4M_b >= y_b >= C_4Y_0; for b = a = b_1-1 by the choice of a. Next H_b <= (D/2)M_b and H_b <= y_{b+1}/2: for b >= b_1, H_b <= y_b/4 <= C_4M_b/4 and y_b <= y_{b+1}; for b = b_1-1, H_a <= Y_1 <= sigma_0Y_0/2 <= sigma_0M_a/2 <= y_{a+1}/2.
  So (G): Theta_{b-i} <= mu + (D/2)M_be^i = ell_b + H_b + (D/2)M_be^i <= ell_b + DM_be^i, and n <= DM_be^b. (M): y := ell_b - lambda_{b+1} = y_{b+1} - H_b >= y_{b+1}/2 >= sigma_0S_{b+1}/2 >= sigma_0M_b/2, and y <= y_{b+1} <= (C_4+1)M_b <= DM_b, because lambda_b - lambda_{b+1} <= M_b and
  y_b <= C_4M_b (for b = j_*: y_{b+1} = mu - lambda_{b+1} < lambda_b - lambda_{b+1} <= M_b). ell_b >= 0, since H_b <= max(Y_1, mu/4) <= mu.
 There are at most 1+N_0 bad steps; so r_b >= 3r/2 - (1+N_0)eta >= r, and |Y_J| >= (1-2eps)^{1+N_0}|Y_a| >= (3/4)(v_2/6)rho = v_2 rho/8.
*End.* lambda_J = 0, so y_J = mu. If b_1 exists, H_J <= mu/4 by (6.1); otherwise a = J and H_J = Y_1 < mu/4. So |f| = |P_J| > e^{ell_J} > 1 on Y_J, i.e. Y_J is contained in G and |G| >= v_2 rho/8 = Q^{-8}L^{-21}l_0^{-14}/8 > x(beta), as Q > 8. Contradiction. #

## 3.7. The coarsest scale and the conclusion [proved]

**Lemma 8.** Let n >= n(beta), |G| <= x(beta). For every centre, |P_0| <= e^{2 beta n} on [3r,1-3r].
*Proof.* Let S_0 = {t in Omega : u_0 > beta n}; |S_0| <= rho by Proposition 7. P_0 has at most n terms, with |omega| < W := w_1 = e^{3q}n. Let R = beta n/(8W) = beta e^{-3q}/8, J = [5r/2,1-5r/2], S' = {x in J : u_0(x) > 1.5 beta n}. For x in S', Lemma 1 of [OLD] gives 1.5 beta n < WR/2 + int k_R(v)u_0(x+v)dv, where WR/2 = beta n/16;
 u_0 <= beta n on Omega \ S_0, u_0 <= C_1n on S_0, and off Omega, where |v| >= r/2, u_0(x+v) <= Cn(1+|v|^{1/2}), which by (1.1) of [OLD] contributes at most 48CnR/r <= beta n/16. So the k_R-mass p of S_0 - x satisfies p C_1n >= (3/8)beta n, p >= p_0 := 3beta/(8C_1), and |S_0 cap [x +- 16R/p_0]| >= p_0R/2.
 By Vitali's lemma |S' + [-R,R]| <= (C/p_0^2)rho <= C L^2 rho. Lemma B for e^{-1.5 beta n}P_0 on J with m = n, kap_0 = r/2, h = R/3, v = CL^2rho (< 1; h <= kap_0|J|/16, since R = beta e^{-3q}/8), Lam <= 3q + C log(eL) <= 4q:
 log|P_0| <= 1.5 beta n + C_8(1 + 8nvq/r)4q + C_8 log(en) on [3r,1-3r]. Here nvq^2/r <= C n L^2(Q^{-4}L^{-14}l_0^{-9})(4Q^2L^8l_0^6)L^2 = (C/Q^2)nL^{-2}l_0^{-3} is small compared with beta n, and q + log(en) is small compared with beta n for n >= n(beta). #

*The number n(beta).* n >= n(beta) was used only through: M' <= C_2n and n > 2eDn_0 (Section 3.5), Y_1 <= beta n/8, q + log(en) <= c beta n, K n e^{-7n} <= 1, and (n2)-(n4) of [OLD]. All this holds for n >= C beta^{-8}, since M', Dn_0 <= CL^7l_0^5 and qL <= CL^5l_0^3.

**Proof of Theorem P.** The last part of P8 of [OLD] ("All centres", "The ends") uses only Lemma 8 for all centres, the tail estimate (3.1) of [OLD], K = e^{2q} (in (n2): K n e^{-7n} <= 1 for n >= n(beta)) and Halasz's theorem; it gives sup_{[4r,1-4r]}|f| <= e^{3 beta n} and sup_I|f| <= e^{4 beta n}, if sup_{I \ G}|f| = 1 and |G| <= x(beta) = Q^{-9}beta^{21}log^{-14}(e/beta).
 This is Theorem P with c = Q^{-9}. *Corollary P:* let x_0 = x(1/2). For 0 < x <= x_0 choose beta in (0,1/2] with x(beta) = x; then beta <= C x^{1/21}log^{2/3}(e/x) and B_inf(x) <= 5beta. For x_0 <= x <= 1/2, B_inf(x) <= log(2A) <= C x^{1/21}. #

# 4. Bearing on the sheet, and what stays open

* The sheet asks for the best order of B. Known now: 2 sqrt(x) <= B_inf(x) <= C x^{1/21} log^{2/3}(e/x); before, the upper bound was C (log log(1/x))^2/log(1/x).
* For quadratic and Cantor-type sets of frequencies and general measurable sets the sheet had no better rate than the logarithmic one; they are covered by Theorem P.
* For all n at once, without an error term, the logarithmic rate of the sheet remains the right order up to the factor (log log)^2; Theorem P needs n >= C beta^{-8}.
* Open: B_inf(x) = O(sqrt x)? A linear rate at the centre for n -> infinity? (Theorem B of N133 has the factor log^{17}(en), which is not allowed here.)
* Where the exponent comes from: 21 = 7 + 14. The density of the level set after the early stage is bounded below by v_2 ~ beta^7, and the measure rho that defines the levels lambda_j is ~ beta^14; 8 of these 14 come from the factor q^2, q ~ beta^{-4}, in the linear Remez lemma. No optimality is claimed.

# 5. Literature

*Searched* 29 December 2026, 21:47 PT (web, arXiv): Turan-Nazarov inequality for sets of nearly full measure, exponent e^{B(|G|)n}, Remez-type inequalities for exponential sums. *Read:* statements of the papers below.
* Nazarov 1993, Theorem 1.5 (any measurable set, constant (A/|E|)^{n-1}); Nazarov 2000 (circle, integer frequencies: e^{A(n-1)|G|}); Halasz 1983 (one interval: e^{6n sqrt(a)}); P. Borwein, T. Erdelyi, Math. Ann. 316 (2000), 39-60, Theorem 2.1 (REAL exponents: linear rate at the centre); arXiv 2606.24823 (new proof of the measurable
 inequality, constant (C|I|/|E|)^{m-1}); arXiv 2607.10501 (sparse Fourier sums, e^{O(k sqrt(delta))} beyond the end point, for an interval); arXiv 2607.17505 (fractal sets). None of them has a power rate for general measurable G and real frequencies.
* Verdict for Theorem P and Corollary P: **NEW AS FAR AS WE CAN TELL.**
* *Credit.* The framework (filters around one frequency, levels, choice of the level mu) is that of the first proof of N234 in this collection; the question and the lemma for measurable sets are Nazarov's.

# 6. Steps to attack (hardest first)

1. Lemma 5, (1)-(3): the window I_t (radius e^{q/8}M/w) is long enough for the kernel nu_b and short enough for the Taylor polynomials; the number of terms (m_0+1)N against kap M.
2. Lemma 4: smallness of the parts R_v at typical points (kernels against the growth of Lemma 1), and the count of the relevant parts.
3. Lemma 3: the set S' is thin (mean value inequality), the use of the linear Remez lemma with Lam <= 3q; here q^2 enters the size of v_1.
4. Hypothesis (M), in particular y >= sigma_0 M/2; it comes from y_{b+1} >= sigma_0 S_{b+1} ([OLD], Lemma 5(i)). Without it, or without M >= Y_0, Lemma 5 is false or not provable in this way (peaky functions ((1+cos wx)/2)^M and their products).
5. Section 3.5: Lemmas 1 and 2 with M' in place of M and P_a in place of P_{b+1}; the kernel has the parameter M_{j_*}, which can be 1.
6. Section 3.6: the three cases for a; H_b <= y_b/4; every bad b >= a has M_b >= Y_0.
7. The comparison of the parameters in Section 3.0: every use of "Q is large".

# 7. Proposed sheet text (LaTeX)

(1) In the list after "What remains open is quantitative", replace the item on the best order of $B$ by:

```latex
\item \emph{The best order of $B$.} Let $B_\infty(x)$ be the upper limit, as $n\to\infty$, of $\frac1n$ times the logarithm of the largest possible quotient $\sup_I|P|/\sup_{I\setminus E}|P|$ with $|E|\le x$. Then
\[
 \log\frac{1+\sqrt x}{1-\sqrt x}\;\le\;B_\infty(x)\;\le\;C\,x^{1/21}\log^{2/3}\frac ex\qquad(0<x\le\tfrac12).
\]
The upper bound is of 29~December 2026. More precisely, there are absolute constants $c,C>0$ such that $\sup_I|P|\le e^{5\beta n}\sup_{I\setminus E}|P|$ for $0<\beta\le\frac12$, $n\ge C\beta^{-8}$ and $|E|\le c\,\beta^{21}\log^{-14}(e/\beta)$. The proof keeps the filters around one frequency and the choice of the level, but
the measure of the level sets is no longer lost at every critical step. The size of a step is, up to a factor~$2$, the larger of the number of frequencies met in it and of the jump of the quantile level. A critical step of large size costs only a factor $1-O(\beta/\log\frac e\beta)$: the parts of the filtered sum in short frequency intervals are small at typical points, so by
Nazarov's lemma each part that matters has many frequencies; there are at most $C\beta^{-2}\log\frac e\beta$ of them, and near a point they are polynomials of low degree times exponentials. The critical steps of small size lie in an initial stage in which the number of frequencies is bounded by a power of $1/\beta$; there the local inequality of problem N133, with its
loss $(n\rho+1)\log^{17}(en)$, is applied once. The exponent $\frac1{21}$ is not optimized. Is $B_\infty(x)=O(\sqrt x)$? (For all $n$ at once, without an error term, the rate $(\log\log\frac1x)^2/\log\frac1x$ of the theorem is optimal up to the factor $(\log\log\frac1x)^2$, see Section~\ref{sec:prev}; this factor can be necessary only for $n>c\,x^{-1/3}$, by Proposition~8.2 of the paper.)
```

(2) In "Our progress" (first page), replace "If a term $o(n)$ is admitted, the best order of $B$ remains open; it lies between $2\sqrt x$ and this function." by:

```latex
If a term $o(n)$ is admitted, $B$ can be taken much smaller, namely $Cx^{1/21}\log^{2/3}\frac ex$ (29~December 2026); the best order remains open, it is at least $2\sqrt x$.
```

(3) In "Best known results now", replace the first formula and the words after it by:

```latex
$2\sqrt x\,(1+o(1))\le B_{\mathrm{opt}}(x)\le C\,x^{1/21}\log^{2/3}\frac ex$ for general $E$ and $x\le\frac12$, by the last section (for an inequality without the term $o(n)$ the bounds are $c/\log\frac1x$ and $C(\log\log\frac1x)^2/\log\frac1x$, $x\le\frac1{10}$)
```

(4) The sentence "For quadratic and Cantor-type sets of frequencies ... no better rate than that of the theorem is known" is out of date and should be deleted.
