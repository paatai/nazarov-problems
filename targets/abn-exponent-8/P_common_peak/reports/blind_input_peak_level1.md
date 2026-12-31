Curated by Paata Ivanisvili

# Blind reconstruction, level 1: two exact inequalities for pairs of finite unions of intervals

Notation. e(u) = exp(2 pi i u), F^(w) = int F(x) e(-wx) dx. S and T are finite unions of bounded intervals (their components), PW_T = {F in L^2(R): F^ = 0 off T}.
lambda_0(S,T) = max{ int_S |F|^2 / int_R |F|^2 : F in PW_T, F not 0 } < 1, eps(S,T) = 1 - lambda_0(S,T). A top function is an F in PW_T for which the maximum is attained. eps_n = eps(S,T) for two intervals S, T with |S||T| = n (it depends on n only); eps_n decreases in n and eps_n ~ 2 pi (2n)^{1/2} exp(-pi n).

**You may use** (known theorem of Abreu and Speckbacher, arXiv:2607.19192, Theorem 1.1): if I is an interval and E has finite measure, then int_{R\E} |W|^2 >= eps_{|E||I|} int_R |W|^2 for all W in PW_I.

**Theorem 1.** Let T = (-b,-a) u (a,b), 0 < a < b, and let S be a union of M bounded intervals. For 0 < h <= (3a/b)^{1/2}/(2 pi b):
 eps(S,T) >= lambda_0(S,T) (2 pi a h)^2/(16 |S||T|) eps_{n'}, n' = (|S|+Mh)|T|.
Consequence: for fixed S, T there is c(S,T) > 0 with eps(S,tT) >= c(S,T) t^{-1/2} exp(-pi t|S||T|) for t >= 1.

**Theorem 2.** Let T be cut, up to finitely many points, into N intervals T_1 < ... < T_N, sum |T_j| = |T| (neighbours may touch). Let S be a union of M intervals, F in PW_T, ||F|| = 1, int_{R\S} |F|^2 = eps. Assume that there are a real c and constants sigma_j with |sigma_j| = 1 such that F^(w) = sigma_j e(-cw) p(w) on T_j, p >= 0, m_j = int_{T_j} p > 0. For 0 < eta <= 1/|hull T| put
 Delta(eta) = int...int prod_{j<k} 2 sin(pi eta (w_k-w_j)) prod_j (p(w_j)/m_j) dw_j, w_j in T_j.
Then eps >= (1-eps) Delta(eta)^2/(N^{N+2}|S||T|) eps_{n'}, n' = (|S|+M(N-1)eta)|T|.
(Another constant in place of N^{N+2} that depends only on N is enough.)
Consequence: for fixed S, T, if the assumption holds for a top function of (S,tT) for a sequence t -> oo (with the pieces tT_j), then eps(S,tT) >= exp(-pi t|S||T| - o(t)) along this sequence.

**Theorem 3.** S is called optimal for T if eps(S',T) >= eps(S,T) for all measurable S' with |S'| = |S|; in the same way T optimal for S.
(a) If S = c-S for some c and T is a finite union that is optimal for S, then a top function of (S,T) satisfies the assumption of Theorem 2, where the T_j are the components of T. So for EVERY measurable T' with |T'| = |T| one has eps(S,T') >= eps(S,T) >= the bound of Theorem 2.
(b) If S = c-S and T = c'-T and each of the two sets is optimal for the other one, then with K = min(number of components of S, number of components of T), g = the smallest gap of the set with K components and H = the length of its hull:
 log(1/eps(S,T)) <= pi |S||T| + O(K^2 log(e + |S||T| M N H/g)), with an absolute constant in O, if |S||T| >= 1 and K >= 2.

Task: prove or disprove each statement. Say for each one: PROVED / PROVED WITH CHANGES / NOT PROVED / FALSE.
