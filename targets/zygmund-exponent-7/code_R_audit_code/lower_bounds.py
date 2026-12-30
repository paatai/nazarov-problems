# Curated by Paata Ivanisvili
# (A) beta* >= 1 with R = 1: Erdos-Turan sets S_p = {2pk + (k^2 mod p)}, J = [-x,x], x = (p-1)/(4 pi e^2 p^2).
#     Exact (80 to 200 digits) computation of C(J,S_p) = 1/(smallest eigenvalue of (hat chi_J(l-l'))), against 2 pi e^{2p}.
# (B) Section 4: Chebyshev example: |P(0)| = cosh(2d arcsinh(a/sqrt(b^2-a^2))) >= (1/2) e^{c n rho}, and |P| <= 1 off H.
# (C) for the remark on single functions: K_d = sup |q(0)|^2 / sum_{l in B} |q(l)|^2 over polynomials q of degree <= d,
#     B = S_p - p^2 without 0: it stays bounded for d <= c p (Lemma Q1 of the audit report).
import math
import mpmath as mp
import numpy as np


def S(p): return [2*p*k + (k*k) % p for k in range(p)]


def partA():
    for p in (5, 7, 11, 13, 17):
        mp.mp.dps = 60 + 12*p
        lam = S(p)
        diffs = [a - b for a in lam for b in lam if a != b]
        assert len(diffs) == len(set(diffs)), 'not a B_2 set'
        x = mp.mpf(p - 1)/(4*mp.pi*mp.e**2*p**2)
        A = mp.matrix(p, p)
        for i in range(p):
            for j in range(p):
                d = lam[i] - lam[j]
                A[i, j] = 2*x if d == 0 else mp.sin(2*mp.pi*d*x)/(mp.pi*d)
        # smallest eigenvalue by inverse iteration
        v = mp.matrix([mp.mpf(1)/(k + 1) for k in range(p)])
        for _ in range(12):
            v = mp.lu_solve(A, v); v = v/mp.norm(v)
        ev = (v.T*A*v)[0]
        logC = -mp.log(ev)
        print('p=%2d R=1 checked; |J|=%.5f  log C(J,S_p)=%.2f  lower bound log(2 pi e^{2p})=%.2f  |J| log C=%.3f'
              % (p, 2*x, logC, 2*p + math.log(2*math.pi), 2*x*logC))


def partB():
    mn = 9
    for n in (3, 4, 5, 10, 50, 1000):
        for rho in (1e-4, 1e-3, 1e-2):
            d = (n - 1)//2; b = 2.5; a = rho*b
            P0 = math.cosh(2*d*math.asinh(a/math.sqrt(b*b - a*a)))
            y = np.linspace(a, b, 20001); u = (2*y*y - a*a - b*b)/(b*b - a*a)
            assert u.min() >= -1 - 1e-12 and u.max() <= 1 + 1e-12
            c = math.log(2*P0)/(n*rho); mn = min(mn, 2*d*math.asinh(rho)/(n*rho))
    print('(B) argument of T_d in [-1,1] off H; exponent 2d arcsinh(rho)/(n rho) >= %.3f for all tested n >= 3' % mn)


def partC():
    for p in (31, 61, 101, 199):
        B = np.array([l - p*p for l in S(p)]); B = B[B != 0]
        x = B/p**2
        out = []
        for frac in (0.02, 0.05, 0.1, 0.2, 0.4, 0.7):
            d = max(1, int(frac*p))
            # orthonormal polynomials on the points x (discrete Lanczos), evaluated at 0
            q_prev = np.zeros(len(x)); q = np.ones(len(x))/math.sqrt(len(x)); z_prev = 0.0; z = 1/math.sqrt(len(x)); K = z*z; beta = 0.0
            Qs = [q]
            for k in range(d):
                al = (x*q*q).sum(); r = x*q - al*q - beta*q_prev
                for w in Qs: r -= (w*r).sum()*w
                nb = np.linalg.norm(r); znew = ((0 - al)*z - beta*z_prev)/nb
                q_prev, q, z_prev, z, beta = q, r/nb, z, znew, nb
                Qs.append(q); K += z*z
            out.append('d=%.2fp: %.3g' % (frac, K))
        print('(C) p=%3d  sup|q(0)|^2/sum|q|^2: ' % p + ', '.join(out))


if __name__ == '__main__':
    partA(); partB(); partC()
