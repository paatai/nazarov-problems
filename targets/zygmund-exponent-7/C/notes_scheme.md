Curated by Paata Ivanisvili

# N133, constructor C: the local statement (LF') with exponent one

Status: WORKING NOTES (scheme of a complete proof, 29 Dec evening; every step still has to be written out and checked).

## 0. Scheme (saved first, details below later)
Claim (LF)_theta, 0<theta<=1: f sum of n exponentials (real frequencies, multiplicities allowed), I=[a-l,a+l], |H|<=rho|I|, rho<=1/4, |f|<=1 on I\H  ==>  log|f(a)| <= A n^theta (n rho+1), A=A(theta).
Induction on n, n>=n_0(theta) (small n: Turan). Write rho^=rho+1/n, so the bound is A n^{1+theta} rho^.
0. Normalization: I=[-1,1], h=log|f(0)| in (1,1.001] A n^{1+theta} rho^ (raise rho), |f(t)|<=exp(h(1-|t|)^{-2}) (maximize log|f(u)|(1-|u|)^2 and rescale).
1. Levels w_i=n^{-C_1 i}w_0; C_i = chain components of the frequencies at resolution w_i; P_c = part of f with frequencies in c = f*phi_c; m_i(x)=max_c log|P_c(x)|.
   Let i_a = first level where every cluster has <= (1-t_0)n frequencies, i_*=i_a-1 (giant cluster with > (1-t_0)n).
2. GOAL: at level i_a all |P_c| <= e^{s_1}, s_1=(theta t_0/4)h, outside U with |U| <= |H|+eps_1 rho^. Then the induction hypothesis for each P_c (n_c<=(1-t_0)n) gives
   h <= log n + s_1 + (1-t_0)^theta (1+small) A n^{1+theta} rho^ < h, a contradiction.
3. EARLY LEVELS i<=i_*-1: on windows of length 8n^3/w_i f is a sum of D_0<=2t_0 n terms (giant = Taylor polynomial of degree C h/log n). Induction hypothesis (or trace bound if D_0 v small):
   m_i(x)<= s_1/2 wherever the density of H near x is <= 128 rho^, i.e. outside measure 1/64.
4. FLAT level: |{m_i > 3s_1/4}| <= |H|+eps_1 rho^/2. If i' is the last flat level before i_*, then i_*-i' <= A n^{theta/(1+theta)} polylog:
   profile S_i(y) (heights exceeded on measure y, outside V*={maximal density of H >1-eps_3}); non-flat levels are steep at some dyadic y: S_i(y)-S_i(2y)>=2 gamma, gamma=h/polylog.
   Upper block: relevant clusters at level i+m have n_c >= n(rho^/(P y))^{1/(1+theta)} (induction hypothesis), so their number K satisfies K^{1+theta} <= P y/rho^.
   Lower block: at typical points of the top y-set the density v of H is <= P rho^/y; relevant clusters = Taylor polynomials of degree q ~ gamma/(m log n) (relative frozenness away from the zeros of P_c), D=K(q+1),
   loss <= C A D^{1+theta} v <= A P q^{1+theta} <= gamma/4 if q <= (gamma/(AP))^{1/(1+theta)}. So within m=gamma/q levels either S(y) grows by gamma or S(2y) catches up. Potential sum_j S_i(y_j) <= polylog*h.
5. SHORT: filling from level i' to i_a costs (number of levels)*polylog*(n rho+1) <= A n^{theta/(1+theta)} polylog n rho^ << s_1. Exact linear relations from random shifts, two-sided filling of gaps by stable
   recurrences, unknown set grows only by a factor 1+eps; typical end points instead of shrinking intervals.

## 0'. Scheme of the reduction beta* = 1 (saved 29 Dec, to be written out)
E, |E|=mu, |f|<=1 on E, n = C R/mu. One step: gain |E| -> |E|(1+c r/log^2 n), cost exp(C A (n log n)^{1+theta} r), some r in [c/n,1/100] (or gain c/log n, cost C^n).
(R1) s(x) = largest scale up to which the density of E^c near x is <= c_1/n; sigma = 3/4-quantile of s on E. Random shifts t_k in [0,sigma]: relations with POLYNOMIAL loss (exceptional subspace, exchangeability, translations):
     there are V, dim V <= k=C n log n, and T_bad, |T_bad|<=n^{-C}sigma, with dist(f(.+t),V) <= C sqrt n for all t in [0,sigma]\T_bad.
(R2) COLUMN SUBSET SELECTION (volume sampling: k columns span all columns up to (k+1) x the optimal rank-k error) applied to the columns c_lambda e(lambda t), lambda in Lambda, t in [0,sigma]\T_bad:
     there are k frequencies lambda_j in Lambda with f(x+t) = sum_j a_j(x)e(lambda_j t) + err(x,t), ||err||_{L^2} <= n^C. So on typical windows of length <= sigma f IS a k-term exponential sum up to n^C. No factor C^n.
(R3) covering: windows Q, |Q|<=sigma/50, with density r of E^c in Q comparable to the density in 5Q; (LF)_theta fills E^c in Q at cost A k^theta(k r+1).
(R4) iteration: doubling |E| costs C A (R/mu)^{1+theta} polylog; geometric sum. Result: log C(E,Lambda) <= C_theta (R/mu)^{1+theta}, beta*=1.
