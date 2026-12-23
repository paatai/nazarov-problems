"""Audit 2: can one take s_0 = 1/2 in Theorem 3(a) if DG(0) != 0 and A is indefinite?   (third open question of Section 10)

Test example (see addendum_s0.md):  G(x) = L x, H = l^2(N_0;R^2), coordinates (p_j,q_j),
  A = diag(R^{-2j} ; -R^{-2j-1}),   L_{ij} = (2m/pi)/(j-i) C for j-i odd, 0 for j-i even,   C = [[0,1],[-1,0]].
L is self-adjoint with |L| = m.  Prediction for R -> infinity: kappa has a kernel on the solutions in H^s for
  1/2 < s < s_1 = 1/2 + log(1/r_0)/(2 log R),   log((1+r_0)/(1-r_0)) = pi^2/(2 artanh m).
We truncate to j < N, compute all decaying solutions x(t) = sum_i c_i e^{-mu_i t} p_i exactly (generalized eigenvalue
problem M p = mu A p, M = 1-L positive definite) in high precision, and minimize |kappa(x)|_{K_s}^2/[x]_s^2.
Evidence only.
"""
from mpmath import mp, mpf, matrix, eigsy, gamma, log, pi, atanh, exp, sqrt, eye, diag, cholesky, lu_solve, inverse, nstr
import sys, time
mp.dps = 70

def build(N, R, m):
    n = 2*N; a = []
    for j in range(N): a += [mpf(R)**(-2*j), -mpf(R)**(-2*j-1)]
    M = eye(n)
    for i in range(N):
        for j in range(N):
            if (j-i) % 2:
                v = 2*mpf(m)/pi/(j-i)
                M[2*i, 2*j+1] -= v; M[2*i+1, 2*j] += v            # 1 - L, L_ij = v*C
    return a, M

def solutions(a, M):
    """M p = mu A p, mu > 0: with M = K K^T, K^{-1} A K^{-T} u = (1/mu) u, p = K^{-T} u."""
    n = len(a); K = cholesky(M); Ki = inverse(K)
    S = Ki*diag(a)*Ki.T; S = (S+S.T)/2
    E, U = eigsy(S)
    idx = [i for i in range(n) if E[i] > 0]
    P = Ki.T*U
    return [1/E[i] for i in idx], matrix([[P[r, i] for i in idx] for r in range(n)])

def ratios(N, R, m, svals):
    a, M = build(N, R, m); mu, P = solutions(a, M); k = len(mu); assert k == N
    MP = M*P; PP = P.T*P; out = []
    for s in svals:
        s = mpf(s); g = gamma(-2*s)
        # Gram matrix of the seminorm [x]_s^2 in the coefficients c, and of |kappa|^2_{K_s}
        G = matrix(k, k); Q = matrix(k, k)
        sc = [mu[i]**(mpf(1)/2-s) for i in range(k)]                 # normalisation of the modes
        for i in range(k):
            for j in range(k):
                G[i, j] = sc[i]*sc[j]*PP[i, j]*2*g/(mu[i]+mu[j])*((mu[i]+mu[j])**(2*s)-mu[i]**(2*s)-mu[j]**(2*s))
                Q[i, j] = sc[i]*sc[j]*sum(a[r]**(1-2*s)*MP[r, i]*MP[r, j] for r in range(0, 2*N, 2))
        K = cholesky((G+G.T)/2); Ki = inverse(K); T = Ki*Q*Ki.T
        E = eigsy((T+T.T)/2, eigvals_only=True)
        out.append((sqrt(abs(E[0])), sqrt(E[k-1])))
    return out

if __name__ == '__main__':
    import math
    m = 0.99; V = atanh(mpf(m)); r0 = mp.tanh(pi**2/(4*V))
    print("m = %s, r_0 = tanh(pi^2/(4 artanh m)) = %s" % (m, nstr(r0, 6)))
    print("w = R^{-2(s-1/2)} fixed.  min |kappa|_{K_s}/[x]_s for N scales, and its factor per scale;")
    print("prediction for R -> infinity: factor r_0/w if w > r_0 (kernel), factor -> 1 if w < r_0 (no kernel)")
    for R in (10, 100):
        for w in (mpf('0.95'), mpf('0.88'), mpf('0.6')):
            s = mpf(1)/2+log(1/w)/(2*log(mpf(R))); prev = None; line = ""
            for N in (12, 18, 24):
                mp.dps = int(2*N*math.log10(R))+70
                r = ratios(N, R, m, [s])[0][0]
                line += "  N=%d: %s%s" % (N, nstr(r, 4), " (factor %s)" % nstr((r/prev)**(mpf(1)/6), 4) if prev else ""); prev = r
            print("  R=%4d w=%s s=%s %s   predicted: %s" % (R, nstr(w, 3), nstr(s, 5), line, nstr(r0/w, 4) if w > r0 else "-> 1")); sys.stdout.flush()
