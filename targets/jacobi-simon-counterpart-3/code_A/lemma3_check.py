"""Checks for Lemma 3 (third-order gap formula, all components, real alpha) and for Step 1 of its proof.
(1) exact (sympy): the three-term recursion of sigma_m = z^{-m}(Phi_{2m} + Phi*_{2m}) for the Szego recursion, and
    prod p_m^2 = prod (1 - alpha_n^2) over a period.
(2) numerical: random real P-periodic alpha with a_h = c^3 tau at one index h and all other Fourier coefficients of
    size c; ratio  g_h / (8 sin(theta_h) |a_h - T_h(a)|)  (1 <= h < N), and for h = 0, N the edges
    (2 - E_+)/(4|a_0 - T_0|^2), (2 + E_-)/(4|a_N - T_N|^2).  The ratios must tend to 1 at rate c^2."""
import itertools
import random
import sympy as sp
import mpmath as mp

# (1) exact identity
z, a, b, c, d, e, f, x, y = sp.symbols('z a b c d e f x y')
# alpha_{2m-2} = a, alpha_{2m-1} = b, alpha_{2m} = c, alpha_{2m+1} = d ; start with Phi_{2m-2} = x, Phi*_{2m-2} = y
step = lambda al, u, w: (z * u - al * w, w - al * z * u)
u, w = x, y
s_m1 = u + w
u, w = step(a, u, w); u, w = step(b, u, w); s_0 = u + w
u, w = step(c, u, w); u, w = step(d, u, w); s_1 = u + w
sig = [s_m1 * z, s_0, s_1 / z]          # z^{-m} s_m up to the common factor z^{-m}
q = (1 - b) * c - (1 + b) * a
lhs = (z + 1 / z) * sig[1]
rhs = (1 - b) / (1 - d) * sig[2] + q * sig[1] + (1 - b ** 2) * (1 - a ** 2) * sig[0]
print('(1) recursion for sigma_m, difference:', sp.simplify(lhs - rhs))
al = sp.symbols('a0:6')
P2 = sp.prod([(1 - al[(2 * m - 3) % 6]) * (1 - al[(2 * m - 2) % 6] ** 2) * (1 + al[(2 * m - 1) % 6]) for m in range(3)])
print('    prod p_m^2 - prod (1 - alpha_n^2) (N = 3):', sp.expand(P2 - sp.prod([1 - t ** 2 for t in al])))

# (2) numerics
mp.mp.dps = 50
random.seed(5)


def floquet_edges(p, q):
    N = len(q); out = []
    for eps in (1, -1):
        M = mp.matrix(N)
        for i in range(N):
            M[i, i] = q[i]
        for i in range(1, N):
            M[i, i - 1] += p[i]; M[i - 1, i] += p[i]
        M[0, N - 1] += eps * p[0]; M[N - 1, 0] += eps * p[0]
        out += list(mp.eigsy(M, eigvals_only=True))
    return sorted(out)


def geronimus(alpha):
    L = len(alpha); N = L // 2; A = lambda k: alpha[k % L]
    p = [mp.sqrt((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(N)]
    q = [(1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2) for n in range(N)]
    return p, q


def test(N, h):
    P = 2 * N
    w = lambda j: mp.expjpi(-mp.mpf(2 * j) / P)        # w_j = e^{-i theta_j}
    unit = {}
    for j in range(N + 1):
        r = mp.mpc(random.uniform(-1, 1), 0 if j in (0, N) else random.uniform(-1, 1))
        unit[j] = r; unit[(-j) % P] = mp.conj(r)
    tau = unit[h]
    res = []
    for ee in (4, 5, 6):
        c0 = mp.mpf(2) ** -ee
        a = {j: c0 * unit[j] for j in range(P)}
        a[h] = c0 ** 3 * tau; a[(-h) % P] = mp.conj(a[h])
        T = mp.mpc(0)
        for j1, j2, j3 in itertools.product(range(P), repeat=3):
            if (j1 + j2 + j3 - h) % P or any(j in (h, (-h) % P) for j in (j1, j2, j3)):
                continue
            T += w(j1) * w(j2) / ((1 - w(j2) * w(j3)) * (1 - w(j1) * w(j2))) * a[j1] * a[j2] * a[j3]
        alpha = [mp.re(mp.fsum(a[j] * w(j) ** n for j in range(P))) for n in range(P)]
        ed = floquet_edges(*geronimus(alpha))
        if h == 0:
            r = (2 - ed[-1]) / (4 * abs(a[0] - T) ** 2)
        elif h == N:
            r = (2 + ed[0]) / (4 * abs(a[N] - T) ** 2)
        else:
            i = N - h                                   # gap i from the bottom is at 2cos(pi (N-i)/N)
            g = ed[2 * i] - ed[2 * i - 1]
            r = g / (8 * mp.sin(mp.pi * h / N) * abs(a[h] - T))
        res.append(float(r - 1))
    rates = [res[0] / res[1], res[1] / res[2]]
    print(f'N={N} h={h}: ratio - 1 = ' + ' '.join('%.3e' % r for r in res) + '   successive quotients (-> 4): ' + ' '.join('%.2f' % r for r in rates), flush=True)


for N, h in ((3, 1), (3, 2), (4, 0), (4, 3), (5, 2), (5, 5), (6, 1), (6, 0), (7, 3)):
    test(N, h)
