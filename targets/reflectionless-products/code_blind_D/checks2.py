"""Blind reconstruction D, extra checks (evidence only).
(1) R1 step 4: Psi_theta(lambda) = int_0^inf K_theta(s) s^lambda ds equals 1 at lambda = sigma-1 and sigma.
(2) Lemma A: F_{-1}(-s) / s^{1-sigma} -> c_beta D0 as s -> 0.
(3) R5(b): kernel of the n-atom system for geometric distances l_j = R^(j-1), n = 3, 4.
"""
import mpmath as mp
from rstar import consts, g_hyp

mp.mp.dps = 25
beta = mp.mpf('0.5')
s_, cb, K, K2, D0 = consts(beta)
sig = s_


def Psi(theta, lam):
    Kt = lambda s: cb * theta**beta * ((s - 1) ** 2 - theta**2) ** (-sig) / abs(s - 1) * s**lam
    a, b = 1 - theta, 1 + theta
    left = mp.quad(Kt, [0, a / 2, a])
    right = mp.quad(Kt, [b, 2 * b, 10 * b]) + mp.quad(lambda u: Kt(10 * b * mp.exp(u)) * 10 * b * mp.exp(u),
                                                     [0, 2, 8, 30, 120, 400, 1500])
    return left + right


for theta in [mp.mpf('0.3'), mp.mpf('0.7')]:
    print(f"theta={theta}: Psi(sigma-1)={mp.nstr(Psi(theta, sig - 1), 15)}  Psi(sigma)={mp.nstr(Psi(theta, sig), 15)}"
          f"  Psi(sigma-1/2)={mp.nstr(Psi(theta, sig - mp.mpf('0.5')), 15)} (< 1 expected)")


def F(l, m):
    """F_{-l}(-m) for q = 0: k(l - m) - g(m, l)."""
    kk = 0 if l == m else mp.sign(l - m) * abs(l - m) ** (-beta)
    return kk - g_hyp(beta, m, l)


for s in [mp.mpf('1e-2'), mp.mpf('1e-4'), mp.mpf('1e-6')]:
    print(f"Lemma A: s={mp.nstr(s,3)}  F_-1(-s)/s^(1-sigma) = {mp.nstr(F(1, s) / s ** (1 - sig), 12)}"
          f"   c_beta*D0 = {mp.nstr(cb * D0, 12)}")


def kernel(ls):
    n = len(ls)
    M = mp.matrix(n, n + 1)
    for i in range(n):
        for j in range(n):
            M[i, j] = F(ls[j], ls[i])
        M[i, n] = D0 * ls[i] ** (1 - sig)
    # signed maximal minors
    v = []
    for c in range(n + 1):
        cols = [j for j in range(n + 1) if j != c]
        sub = mp.matrix(n, n)
        for i in range(n):
            for jj, j in enumerate(cols):
                sub[i, jj] = M[i, j]
        v.append((-1) ** c * mp.det(sub))
    v = [x / v[-1] for x in v]
    return v


for n in [2, 3, 4]:
    for R in [mp.mpf('2.2'), mp.mpf('3'), mp.mpf('6'), mp.mpf('20')]:
        ls = [R**j for j in range(n)]
        v = kernel(ls)
        print(f"n={n} R={mp.nstr(R,3)}: kernel (w_1..w_n, b=1) = {[mp.nstr(x, 6) for x in v]}  positive={all(x > 0 for x in v)}")
