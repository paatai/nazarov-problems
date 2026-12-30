Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_4.md`, md5 fab72e555e0e4e123696275488137091, with the corrections F1-F3 of the hostile audit (`audit_hostile_4.md`). The audited version is kept unchanged.)*

# N130: a function with a small product |E||Sigma| has critical lags at c log M scales

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, fourth text. It combines Theorem J of `constructor_3.md` (deletion of far parts without critical lags) with the column process of `targets/one-sided-distribution-3/constructor_A.md`, called [3A] (audited: valid; depends on N134).

**Status: Theorem N and Corollary O PROVED from Theorem J (`constructor_3.md`, both checks passed) and Section 6 of [3A]. State of the checks: `AUDIT.md`.** Not claimed: questions (a), (b), (c) in general; anything about sets with critical lags at more than c log M separate groups of scales.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). delta is the constant of `constructor_3.md` (delta = 10^{-6} e^{-800}).

**Setting S(M,N).** M >= 1, N >= 0 an integer, M_* := 7^{-N-1} M; f in L^2(R), ||f|| <= 1; E, Sigma in (-X,0) measurable, log_2 X <= e^{M_*/50}, and int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M}.
An integer i with 2^i >= M^3 is a *critical scale* if there are x, y in E, or x, y in Sigma, with 2^i <= |x| < 2^{i+1} and
  delta M_*/|x| <= |x-y| <= M^3/|x|.
(Every interval in E at the distance r that is longer than delta M_*/r makes the scale of r critical.)

> **Theorem N.** Let f in L^2(R), and suppose that for a sequence M -> infinity there are N, E, Sigma, X as in S(M,N) such that all critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 1 if N = 0; the intervals may contain scales that are not critical), and
>   7^N J (1+|E|)(1+|Sigma|) <= M/log^5 M.   (1.1)
> Then f = 0.

> **Corollary O.** Let 0 < theta < 1 and let f in L^2(R), f not 0. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0) with log_2 X <= e^{M^{1/2}}, ||f|| <= 1, int_{R_- \ E}|f|^2 + int_{R_- \ Sigma}|f^|^2 <= e^{-2M} and
>   (1+|E|)(1+|Sigma|) <= M^{1-theta},
> the number of the scales i with 2^i >= M^3 for which E or Sigma contains x, y with 2^i <= |x| < 2^{i+1}, delta M^{1-theta/2}/|x| <= |x-y| <= M^3/|x|, is at least (theta/5) log M.

*Meaning.* Let f be a counterexample to question (c) of the sheet, or any f not 0 with |E||Sigma| <= M^{1-theta} for arbitrarily large M (with the mild tail condition). For these M there are at least c log M different dyadic scales r at which E or Sigma contains two points at a distance between M^{1-theta/2}/r and M^3/r (up to the factor delta). Nothing else is assumed about E and Sigma. For N = 0 Theorem N is Theorem K of `constructor_3.md` (there without a condition on the far measures).
If *all* scales between M^3 and X are critical and there are at most J of them, it is contained in Theorem 2 of [3A] up to logarithms (N = 1). So Theorem N interpolates between the two results: free passage through the scales without critical lags, a small additive loss for a group of J consecutive critical scales, and a constant factor for each change from one regime to the other.

## 2. Two deletion steps

For a function F with ||F|| <= 1 and sets E', Sigma' in R_- we say that F *has the level m with (E',Sigma')* if ||F 1_{R_- \ E'}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma'}|| <= e^{-m}. All cut-offs below have values in [0,1].

**Step J (Theorem J of `constructor_3.md`).** *There is an absolute constant M_1 such that the following holds. Let m >= M_1, R >= m^2, E', Sigma' in (-X',0), log_2(X'/R) <= e^{m/50}, let F have the level m with (E',Sigma'), and suppose that no x, y in E' and no x, y in Sigma' satisfy |x| >= R/2 and delta m/|x| <= |x-y| <= m^3/|x|. Then*
  F' = alpha(D)[alpha F], *with a function alpha = 1-a, alpha = 1 on [-1.49R,infinity), alpha = 0 on (-infinity,-1.51R],*
*has the level m/6 with (E' cap (-2R,0), Sigma' cap (-2R,0)), and ||F'|| <= 1.*

**Step T (removal of the outermost columns, [3A]).** *There are absolute constants c_2 in (0,1) and M_2 such that the following holds. Let m >= M_2, let F have the level m with (E',Sigma'), let E', Sigma' be bounded, |E'| <= a, |Sigma'| <= b, Y >= 10^9 max(a,b) log m, and let J' >= 1 be such that E' and Sigma' lie in (-2^{J'-1}Y,0). If*
  J' a b log^2 m <= c_2 m, J' log m <= c_2 m, a, b >= 1,
*then F' = beta(D)[beta F], with a function beta = 1-theta_Y, beta = 1 on [-Y/2,infinity), beta = 0 on (-infinity,-Y], has the level 0.88m with (E' cap (-Y,0), Sigma' cap (-Y,0)), and ||F'|| <= 1.*

*Proof of Step T.* (i) *Claim:* ||(theta_Y F)^||_{L^2(R_-)} <= e^{-0.95m}. This is the last statement of Proposition 12 of [3A] with M = m and with Y in place of X_* = 2.4*10^7 kappa a, kappa = 1+log(ceil(8m)). In Section 6 of [3A] (case (T1)) the number X_* is used only in this way:
- the columns are [-2X_i,-X_i/2], X_i = 2^i X_*, and Proposition 7 there needs X_i >= 2.4*10^7 kappa a. This holds for X_i = 2^i Y, since Y >= 10^9 a log m >= 2.4*10^7 kappa a for large m;
- (6.a) bounds the number of the columns that E' meets by 6J. Here this number is at most J' <= 6J', because the column i >= 0 meets (-2^{J'-1}Y,0) only if 2^{i-1} < 2^{J'-1}. So one can take J = J' in the rest of Section 6 there (Lemma 10, Proposition 11, Proposition 12);
- (6.b), (6.c) and Lemma 9 (E' is bounded) do not depend on X_*.
The conditions (1.2) of [3A] are the two conditions above, if c_2 is small enough. The number N_0 in Lemma 2 of [3A] need not be ceil(8m). For a function of the level m' the proof there uses only 8m' <= N_0 <= 9m' (N_0 <= 9m' for R_X <= S_X/24, and N_0 >= 8m' for the part |s| > R_X in Proposition 5 and for the terms e^{-N_0} in Proposition 8); kappa = 1+log N_0. We take N_0 = ceil(8m) for the level m in (i) and for the level m' = 0.94m in (iii); this is allowed, because 8m' <= ceil(8m) <= 8.52m'+1 <= 9m' for large m. So the function beta is the same in both variables. The cut-off theta_Y = theta(x/Y) is that of Lemma 2 of [3A]: theta = 1 on (-infinity,-1], theta = 0 on [-1/2,infinity).
(ii) Let G = beta F = F - theta_Y F. Then G = 0 on (-infinity,-Y], |G| <= |F|, and on R_- \ Sigma' we have ||G^|| <= e^{-m}+e^{-0.95m} <= e^{-0.94m}. So G has the level 0.94m with (E' cap (-Y,0),Sigma').
(iii) Apply (i) to the function G^# = conj(G^), for which E' and Sigma' change their roles, with 0.94m in place of m (c_2 is chosen a little smaller; here the first column needs Y >= 2.4*10^7 kappa b, which holds): ||(theta_Y(D)G) 1_{R_-}|| <= e^{-0.95*0.94m} <= e^{-0.89m}. Now F' = beta(D)G = G - theta_Y(D)G. On R_- \ (E' cap (-Y,0)) its norm is at most e^{-0.94m}+e^{-0.89m} <= e^{-0.88m}.
F'^ = beta(xi)G^ vanishes on (-infinity,-Y], and |F'^| <= |G^|. QED

## 3. The cut-offs absorb each other

**Lemma 1.** *Let gamma_1, ..., gamma_n be cut-offs of the types alpha (Step J with parameters m_s, R_s) and beta (Step T with m_s, Y_s), where gamma_s = 1 on [-u_s,infinity) and gamma_s = 0 on (-infinity,-v_s]; so (u_s,v_s) = (1.49R_s,1.51R_s) or (Y_s/2,Y_s). Let v_{s+1} <= u_s/2 for all s < n, and u_s >= m_s^2, m_s >= m for all s, where m is large. Then for every g in L^2(R), ||g|| <= 1,*
  || gamma_n(D)gamma_n ... gamma_2(D)gamma_2 gamma_1(D)gamma_1 g - gamma_n(D)gamma_n g || <= C n e^{-m}.

*Proof.* *Multiplication by gamma_s moves frequencies by less than u_s/10, up to an operator of the norm C e^{-m}.* For the type alpha this is Step 1 in the proof of Theorem J (the shift is at most g_0 <= R_s/100, the error e^{-2m_s}). For the type beta it follows from Lemma 2 of [3A]: outside of 0 the transform of theta_Y is a function Theta_Y with
|Theta_Y(t)| <= Omega(Y|t|)/(2 pi |t|), and with N_0 = ceil(8m_s), lambda = pi/(2e kappa), r_0 = N_0/(lambda Y) the integral of |Theta_Y| over |t| >= r_0 is at most e^{-8m_s}; here r_0 <= C m_s log(m_s)/Y <= Y/40 = u_s/20, because Y >= m_s^2.
Let s < n and P = gamma_{s+1}(D)gamma_{s+1}. Then P gamma_s(D)gamma_s - P = P (gamma_s(D)-1)gamma_s + P(gamma_s-1). The second term is 0, since gamma_{s+1}(gamma_s-1) = 0. In the first term (gamma_s(D)-1)gamma_s g has frequencies <= -u_s; after the multiplication by gamma_{s+1} they are <= -u_s+u_{s+1}/10 < -v_{s+1}, up to C e^{-m};
and gamma_{s+1}(D) removes them. So P gamma_s(D)gamma_s g = P g + O(e^{-m}) for every g with ||g|| <= 1. Beginning with s = 1 we can cancel the factors one after the other. All operators have norms <= 1. QED

## 4. Proof of Theorem N

We may assume ||f|| <= 1. Let M be large, M in the sequence, a = 1+|E|, b = 1+|Sigma|. By (1.1) 7^N <= M, so N <= log M, J a b <= 7M_*/log^5 M, and in particular M_* >= (log^5 M)/7 -> infinity, a <= M.

*The intervals.* Let n_0 = ceil(3 log_2 M). We join two of the N intervals if there are fewer than 12 integers between them, and we cut off what lies below n_0. This gives intervals [p_1,q_1], ..., [p_{N'},q_{N'}], N' <= N, ordered from above, with q_{l+1} <= p_l-12, p_{N'} >= n_0, which contain all critical scales and have together at most J+12N <= 13J elements.

*The process.* We begin with F_0 = f, which has the level M with (E,Sigma), and we go inwards. For l = 1, ..., N':

(J_l) If the present sets are not contained in (-2^{q_l+10},0), apply Step J with R = 2^{q_l+2}. The scales i with 2^i >= R/2 = 2^{q_l+1} that the present sets meet are not critical, since the present sets lie in (-2^{p_{l-1}},0) (for l = 1: in (-X,0)). The present level m satisfies M_* <= m <= M (see below), so [delta m/|x|,m^3/|x|] is contained in the window of the definition of a critical scale.
Moreover R >= M^3 >= m^2 and log_2(X/R) <= e^{M_*/50} <= e^{m/50}. After this step, or without it, the sets lie in (-2^{q_l+10},0).

(T_l) Apply Step T with Y = 2^{p_l} and J' = q_l-p_l+11. Its conditions: Y >= M^3 >= 10^9 max(a,b) log M, since a, b <= ab <= M; J' <= 11(q_l-p_l+1) <= 143J, so J' a b log^2 M <= 1001 M_*/log^3 M <= c_2 m, and J' log m <= J' a b log^2 M. After this step the sets lie in (-2^{p_l},0).

Finally, if p_{N'} > n_0+12 (or N' = 0 and X > 2^{n_0+12}), apply Step J once more with R = 2^{n_0+2}; the scales between n_0 and p_{N'} are not critical.

*The levels.* There are at most N+1 steps J and N steps T, so the level is always at least M(1/6)^{N+1}(0.88)^N >= 7^{-N-1}M = M_*, because 0.88/6 > 1/7. At the end we have a function F with ||F|| <= 1 and the level M_* with (E_0,Sigma_0), where E_0, Sigma_0 are contained in E, Sigma and in (-2^{n_0+13},0), a subset of (-2^{14}M^3,0).

*F is close to f.* The cut-offs satisfy v_{s+1} <= u_s/2: a step J_l after T_{l-1} has v = 1.51*2^{q_l+2} <= 2^{q_l+3} <= 2^{p_{l-1}-9}, while u = 2^{p_{l-1}-1} for T_{l-1}; a step T_l after J_l has v = 2^{p_l} <= 2^{q_l}, while u = 1.49*2^{q_l+2}; if J_l is omitted, then T_l has v = 2^{p_l}, and the step before it has u = 2^{p_{l-1}-1} >= 2^{p_l+11}. All u_s are >= 2^{n_0-1} >= M^3/4 >= M^2 >= m_s^2, and m_s >= M_*.
By Lemma 1, F = gamma(D)[gamma f] + O((2N+1)e^{-M_*}) with the last cut-off gamma (if there was no step at all, F = f), and gamma = 1 on [-M^3/4,infinity). So
  ||F-f|| <= ||f 1_{(-inf,-M^3/4)}|| + ||f^ 1_{(-inf,-M^3/4)}|| + C(log M) e^{-M_*} -> 0,
since M_* >= (log^5 M)/7.

*The inner part.* This is the end of the proof of Theorem B in `constructor.md`, Section 8, with M' = M_*. Let b' = |Sigma_0|+log M. We use Theorem 1 of [3A], condition (T1), for F with the numbers a, b' and J_0 = 20+5 log M (E_0 lies in (-2^{14}M^3,0), and a >= 1, so E_0 meets at most 15+3log_2 M of the intervals [-2^{i+1}a,-2^i a)). By (1.1)
  J_0 a b' log^2(2+M_*) <= (20+5 log M) a b (1+log M) log^2(2+M) <= C M_*/log M <= c_0 M_*,
and J_0 log(2+M_*) <= c_0 M_*. The theorem gives w = w_M: R -> [0,1] with w >= 1-e^{-c_1 M_*} on {|x| <= c_1 M_*/b'} and int_{-b'}^{b'}|(wF)^|^2 <= e^{-2c_1 M_*}. As M -> infinity, b' >= log M -> infinity and M_*/b' -> infinity, because b' <= 7M_*/log^5 M + log M and M_* >= (log^5 M)/7. So wF -> f in L^2(R), and
int_{-B}^{B}|f^|^2 = lim int_{-B}^{B}|(wF)^|^2 = 0 for every B > 0. Hence f = 0. QED

## 5. Proof of Corollary O

Suppose that the statement is false: there are a sequence M -> infinity and sets E, Sigma as in the corollary for which the number n_c of the scales described there is less than (theta/5) log M. Let N = n_c and M_* = 7^{-N-1}M. Since log 7 < 1.95, 7^N <= M^{0.39 theta} and M_* >= M^{1-0.39 theta}/7 >= M^{1-theta/2} for large M. So every critical scale in the sense of S(M,N) is one of the n_c scales; they are covered by N intervals of one element each, J = max(1,N) <= log M. Moreover log_2 X <= e^{M^{1/2}} <= e^{M_*/50}, because M_* >= M^{1-theta/2} >= 50 M^{1/2} for large M,
and 7^N J (1+|E|)(1+|Sigma|) <= M^{0.39 theta} (log M) M^{1-theta} <= M/log^5 M for large M. Theorem N gives f = 0, a contradiction. QED

## 6. Remarks

* **What the constant factor is paid for.** Step J works with an energy density, that is, with a quadratic form. The noise e^{-m} in f enters linearly, so an energy is known up to e^{-m}, and a norm up to e^{-m/2}. This is why each use of Theorem J costs a constant factor of the level, and why the number of the groups of critical scales is limited by c log M. Inside of one group the loss is additive.
* **Open.** Critical lags at more than c log M groups of scales. For a critical chain ([4B]) one has to expect critical lags at a positive proportion of M^c scales. See Section 9 of `constructor_3.md`.
* **The tail condition** log_2 X <= e^{M_*/50} is needed in Step J only.

## 7. Claim ledger, points for an auditor

| claim | tag |
|---|---|
| Step J | quoted: Theorem J of `constructor_3.md` |
| Step T | [proved] from Section 6 of [3A] (the proof there is used with another first column) |
| Lemma 1, Theorem N, Corollary O | [proved], Sections 3-5 |
| Section 6 | remarks |

Steps to attack hardest: (1) Step T (i): that Section 6 of [3A] uses X_* only as described, and that the number of the columns counts only from Y outwards; (2) the levels in Section 4, in particular that the window of the critical scales is taken for all levels between M_* and M; (3) Lemma 1: the later cut-off must lie strictly inside the earlier one, in x and in xi; (4) the bookkeeping of the intervals (joining, the scales just above q_l).
