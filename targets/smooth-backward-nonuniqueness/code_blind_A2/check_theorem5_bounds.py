# Curated by Paata Ivanisvili
# Theorem 5, analytic part: size of ||Q(w)|| in the complex strip |Im w| <= c, in logarithmic scale,
# from the exact expressions of all factors (no use of the inequalities of the report except
# the triangle inequality).  Evidence only.
import numpy as np
from scipy.special import wofz

eps = 1.0 / 16
theta = 3 * eps / 5
q = 1 + theta
beta = theta / 8
delta0 = 0.02
K = 2.0e4
c = 3.0e-5
KMAX = 12000

# weight sequence close to the quasi-analytic boundary: lambda_l = log(l+e)^1.3  (sum 1/(l lambda_l) < infinity)
lam = lambda l: np.log(l + np.e) ** 1.3
k_all = np.arange(KMAX)
T0 = np.maximum(1 / lam(np.floor(np.exp(np.minimum(k_all * np.log(q) / 2, 700)))), np.exp(-k_all * np.log(q) / 4))
C0 = np.cosh(1.0)


def T(w):
    return C0 * np.sum(T0 / np.cosh(beta * (w - k_all)))


def tt(w):
    gd = lambda z: 2 * np.arctan(np.tanh(z / 2))
    return C0 * np.sum(T0 * (gd(beta * (w - k_all)) - gd(beta * (0 - k_all)))) / beta


def setup(N0, kblocks):
    k = np.arange(kblocks + 2)
    N = N0 * q ** k
    tk = np.array([tt(float(j)) for j in k])
    tau = tk[1:] - tk[:-1]
    n = np.ceil(2 * eps * N[:-1] * tau / np.pi)
    epsk = np.pi * n / (2 * N[:-1] * tau)
    al = np.pi / (2 * tau)
    Gam = np.array([N[j] * T(float(j)) for j in k])
    return N, tk, tau, n, epsk, al, Gam


def logabs_y(s):
    return 0.5 * np.log((5 * np.cosh(2 * s.imag) + 3 * np.cos(2 * s.real)) / 8)


Ly = 0.5 * np.log(5 / 8)


def logabs_adj(xi, sign):
    # log |exp(-xi J^T) y_sign| / |y_sign|^2
    v1 = (np.cos(xi) - sign * np.sin(xi) / 4) / np.sqrt(2)
    v2 = (2 * np.sin(xi) + sign * np.cos(xi) / 2) / np.sqrt(2)
    return 0.5 * np.log(abs(v1) ** 2 + abs(v2) ** 2) - 2 * Ly


def logE(W):
    # log |calE(W)|, calE(W) = erfc(-W)/2 ; for Re W > 0 the bound 1 + |1 - calE|
    if W.real <= 0:
        return -(W * W).real + np.log(abs(0.5 * wofz(-1j * W)))
    other = -(W * W).real + np.log(abs(0.5 * wofz(1j * W)))
    return np.logaddexp(0.0, other)


def cut(w, p, L):
    W = np.sqrt(L) * np.sinh(w - p)
    lE, l1E = logE(W), logE(-W)
    lD = -(W * W).real + np.log(np.sqrt(L / np.pi) * abs(np.cosh(w - p)))
    return lE, l1E, lD


def logQ(w, N, tk, tau, n, epsk, al, Gam, kb):
    t = tt(w)
    logc = np.zeros(kb + 1)
    lu_end = [-N[k] * tau[k] + n[k] * Ly for k in range(kb + 1)]     # log|u_k(t_{k+1})|
    lu_beg = [n[k] * Ly for k in range(kb + 1)]                       # log|u_k(t_k)|
    for k in range(kb):
        logc[k + 1] = logc[k] + lu_end[k] - lu_beg[k + 1]
    lf, lell, Sm1 = [], [], []
    for k in range(kb + 1):
        z = t - tk[k]
        lu = -N[k] * z.real + n[k] * logabs_y(-np.pi / 4 + al[k] * z)
        lvm = N[k] * z.real + n[k] * logabs_adj(al[k] * z, -1)
        lvp = N[k] * z.real + n[k] * logabs_adj(al[k] * (t - tk[k + 1]), +1)
        LA, LB = K * Gam[k], K * Gam[k + 1]
        a = cut(w, k - delta0, LA) if k else (0.0, -np.inf, -np.inf)
        bb = cut(w, k + 1 + delta0, LB)
        G = cut(w, k, LA) if k else (0.0, -np.inf, -np.inf)
        G1 = cut(w, k + 1.0, LB)
        H = cut(w, k + 0.5, LA)
        lchi1 = np.logaddexp(a[2] + bb[1], a[0] + bb[2])
        lf.append(lchi1 + logc[k] + lu)
        lgm = min(np.logaddexp(G[0], H[0]), np.logaddexp(G[1], H[1]))
        lgp = min(np.logaddexp(H[0], G1[0]), np.logaddexp(H[1], G1[1]))
        lell.append(np.logaddexp(lgm + lvm, lgp + lvp) - logc[k] - np.log(N[k]))
        lg = min(np.logaddexp(G[0], G1[0]), np.logaddexp(G[1], G1[1]))
        Sm1.append(lg + np.logaddexp(a[1] + bb[1], bb[0]))            # |chi-1| <= |a-1||b| + |b-1|
    lf, lell, Sm1 = map(np.array, (lf, lell, Sm1))
    LF = 0.5 * np.logaddexp.reduce(2 * lf)
    LL = 0.5 * np.logaddexp.reduce(2 * lell)
    LS = np.logaddexp.reduce(Sm1)
    return LF + LL - np.log(abs(T(w))), LS


def run(d0, KK, cc, gammas, kb=9):
    global delta0, K, c
    delta0, K, c = d0, KK, cc
    print('eps = %g, delta = %g, K = %g, c = %.2e' % (eps, delta0, K, c))
    grid = np.unique(np.concatenate([np.linspace(-0.5, 0.5, 41), np.linspace(-4 * delta0, 4 * delta0, 129)]))
    for Gam0 in gammas:
        N0 = Gam0 / T(0.0)
        dat = setup(N0, kb)
        Gam = dat[-1]
        worstQ, worstS, wq, ws = -np.inf, -np.inf, None, None
        for m in range(0, 6):
            for xi in grid:
                for y in (-c, -c / 2, 0.0, c / 2, c):
                    lq, ls = logQ(complex(m + xi, y), *dat, kb)
                    if lq / Gam[m] > worstQ:
                        worstQ, wq = lq / Gam[m], (round(float(m + xi), 5), y)
                    if ls / Gam[m] > worstS:
                        worstS, ws = ls / Gam[m], (round(float(m + xi), 5), y)
        print('  Gamma_0 = %.0e: sup log||Q||/Gamma_m = %.3e at w = %s;  sup log|S-1|/Gamma_m = %.3e at w = %s' % (Gam0, worstQ, wq, worstS, ws))
    print('  bound in the report: -0.09*eps*delta = %.3e' % (-0.09 * eps * delta0))


if __name__ == '__main__':
    print('sum of T_k^0 =', T0.sum(), ' T(0..3) =', [round(float(T(float(j)).real), 4) for j in range(4)])
    run(0.02, 2.0e4, 3.0e-5, (1e7, 1e8))                                   # milder parameters
    run(1 / 250, 1.0e5, np.sqrt(eps / 250 / (40 * 1.0e5)), (1e8, 1e9))     # the parameters of the report
