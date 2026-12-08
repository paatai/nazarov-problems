"""Numerical checks for Section 5 (polynomial clusters; Theorem C) and for the gluing barrier discussed in Section 6.

  (1) the cross-term formula for int e^{iDx} U_k(t) U_l(t) W_0(x) dx against quadrature, and the sum identity;
  (2) Watson's inequality (x^2 - nu^2)^(1/2) (J_nu^2 + Y_nu^2) < 2/pi and its consequence
      |J_nu(x)| <= (2/pi)^(1/2) (4/3)^(1/4) x^(-1/2) for x >= 2 nu; Landau's constant c_L;
  (3) the constants of Theorem C and of the Landau variant;
  (4) exact column sums of the cross-Gram matrix for 41 equally spaced clusters at gaps 4.6 n^2 and 7 n^(9/4);
  (5) end-to-end: the Loewdin basis of a few cluster configurations at gap 4.6 n^2 (orthonormality, sup on I);
  (6) two clusters of size n: the column-sum norm eta(D) of the cross-Gram matrix of the Chebyshev blocks at distance D,
      evaluated at D = n, and the smallest gap D*(n) beyond which eta stays <= 1/2 (scan with step 0.01, refined near
      the last crossing of 1/2; the gluing method needs D of order n^2).
Evidence only.  Run:  nice -n 10 python3 check_clusters.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import time
import numpy as np
import mpmath as mp
from scipy.special import jv, zeta
from scipy.optimize import brentq, minimize_scalar

T0 = time.time()
OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_clusters_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def cross_formula(k, l, D):
    lam = 1.5 * D
    tot = 0j
    for j in range(min(k, l) + 1):
        m = abs(k - l) + 2 * j
        tot += (1j ** m) * (m + 1) * jv(m + 1, lam)
    return np.exp(0.5j * D) * 2 / lam * tot


def cross_block(n1, n2, D):
    """X[k, l] = <e^{i eta' x} U_l, e^{i eta x} U_k>_{W_0} with D = eta' - eta, k < n1, l < n2 (vectorised formula:
    the sum over m = |k-l|, |k-l|+2, ..., k+l of i^m (m+1) J_{m+1} is a difference of same-parity partial sums)."""
    lam = 1.5 * D
    mm = np.arange(n1 + n2 - 1)
    cm = (1j ** mm) * (mm + 1) * jv(mm + 1, lam)
    P = np.zeros(len(mm) + 2, complex)            # P[m + 2] = sum of c_{m'} over m' <= m, m' = m mod 2
    for m in mm:
        P[m + 2] = P[m] + cm[m]
    K, L = np.meshgrid(np.arange(n1), np.arange(n2), indexing="ij")
    return np.exp(0.5j * D) * 2 / lam * (P[K + L + 2] - P[np.abs(K - L)])


say("check_clusters.py -- Section 5 (Theorem C) and the gluing barrier of Section 6")
say("=" * 100)
say("(1) cross terms: formula versus quadrature (mpmath, 30 digits)")
mp.mp.dps = 30


def U(k, t):
    th = mp.acos(t)
    return mp.sin((k + 1) * th) / mp.sin(th)


for (k, l, D) in [(0, 0, 1.3), (2, 5, 7.7), (4, 4, -3.1), (7, 3, 40.0), (10, 12, 200.0)]:
    f = lambda x: mp.expj(D * x) * U(k, (2 * x - 1) / 3) * U(l, (2 * x - 1) / 3) * 4 / (3 * mp.pi) * mp.sqrt(
        1 - ((2 * x - 1) / 3) ** 2)
    q = mp.quad(f, mp.linspace(-1, 2, 41))
    say(f"  (k, l, D) = ({k:2d}, {l:2d}, {D:6.1f}): |quadrature - formula| = {abs(complex(q) - cross_formula(k, l, D)):.2e}")
dev = max(abs(cross_block(9, 7, D)[k, l] - cross_formula(k, l, D)) for D in [2.5, 31.0, 400.0] for k in range(9)
          for l in range(7))
say(f"  vectorised block formula versus the term-by-term formula: max deviation {dev:.1e}")
ok = all(sum(abs(k - l) + 2 * j + 1 for j in range(min(k, l) + 1)) == (k + 1) * (l + 1) for k in range(40) for l in range(40))
say(f"  sum identity sum_j (m_j + 1) = (k+1)(l+1) for k, l < 40: {ok}")

say()
say("(2) Bessel bounds (mpmath, 30 digits)")
worst_F, worst_ratio, monotone = 0, 0, True
KW = mp.sqrt(2 / mp.pi) * mp.mpf(4 / 3) ** 0.25
for nu in [1, 2, 3, 5, 10, 20, 40, 63]:
    xs = [nu * (1 + mp.mpf(i) / 50) for i in range(1, 50)] + [2 * nu * mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(121)]
    Fs = [mp.pi / 2 * mp.sqrt(x * x - nu * nu) * (mp.besselj(nu, x) ** 2 + mp.bessely(nu, x) ** 2) for x in xs]
    monotone &= all(Fs[i] < Fs[i + 1] for i in range(len(Fs) - 1))
    worst_F = max(worst_F, max(Fs))
    worst_ratio = max(worst_ratio, max(abs(mp.besselj(nu, x)) * mp.sqrt(x) for x in xs if x >= 2 * nu) / KW)
say(f"  (pi/2)(x^2 - nu^2)^(1/2)(J^2 + Y^2): max {mp.nstr(worst_F, 12)} (< 1), increasing along every grid: {monotone}")
say(f"  max over x >= 2 nu of |J_nu(x)| x^(1/2) / ((2/pi)^(1/2)(4/3)^(1/4)) = {mp.nstr(worst_ratio, 8)} (<= 1);"
    f"  (2/pi)^(1/2)(4/3)^(1/4) = {mp.nstr(KW, 10)}")
x0 = mp.findroot(lambda x: mp.diff(lambda y: y ** (mp.mpf(1) / 3) * mp.besselj(0, y), x), 0.8)
cL = x0 ** (mp.mpf(1) / 3) * mp.besselj(0, x0)
say(f"  Landau's constant: max_x x^(1/3) J_0(x) = {mp.nstr(cL, 12)} at x = {mp.nstr(x0, 8)}")
grid = np.linspace(0.01, 400, 400000)
mx = max((grid ** (1 / 3) * np.abs(jv(nu, grid))).max() for nu in range(1, 61))
say(f"  max over integers 1 <= nu <= 60 and 0 < x <= 400 of x^(1/3)|J_nu(x)| = {mx:.8f} (<= c_L)")

say()
say("(3) constants")
kw = float(KW)
colW = 4 * kw * zeta(1.5) * (2 / 3) ** 1.5
colL = 4 * float(cL) * zeta(4 / 3) * (2 / 3) ** (4 / 3)
say(f"  Watson route: column sums <= 4 (2/pi)^1/2 (4/3)^1/4 zeta(3/2) (2/3)^3/2 n^3 g^-3/2 = {colW:.6f} n^3 g^-3/2;"
    f" threshold (2 * {colW:.4f})^(2/3) = {(2 * colW) ** (2 / 3):.6f}; at g = 4.6 n^2: {colW / 4.6 ** 1.5:.6f}")
say(f"  Landau route: column sums <= 4 c_L zeta(4/3) (2/3)^4/3 n^3 g^-4/3 = {colL:.6f} n^3 g^-4/3;"
    f" at g = 7 n^(9/4): {colL / 7 ** (4 / 3):.6f}")
m, M = 8 * np.sqrt(2) / (9 * np.pi), 4 / (3 * np.pi)
say(f"  m = 8 sqrt2/(9 pi) = {m:.6f}, M = 4/(3 pi) = {M:.6f}, (M/m)^1/2 = {np.sqrt(M / m):.6f} = (9/8)^1/4 = "
    f"{(9 / 8) ** 0.25:.6f}; sup term 1.5 (mM)^1/4 = {1.5 * (m * M) ** 0.25:.6f}")

say()
say("(4) exact column sums, 41 equally spaced clusters of size n (largest column)")
say(f"{'n':>3} {'g = 4.6n^2':>12} {'bound':>8} {'g = 7n^9/4':>12} {'bound':>8}")
for n in [1, 2, 3, 4, 6, 8, 12, 16]:
    row = []
    for g in [4.6 * n * n, 7 * n ** 2.25]:
        blocks = {dd: np.abs(cross_block(n, n, dd * g)) for dd in range(1, 41)}
        best = 0
        for i0 in [0, 10, 20]:
            colsum = sum(blocks[abs(i - i0)].sum(axis=0) for i in range(41) if i != i0)
            best = max(best, colsum.max())
        bound = kw * n * n * (n + 1) * 2 * zeta(1.5) * (1.5 * g) ** -1.5 if g == 4.6 * n * n else \
            float(cL) * n * n * (n + 1) * 2 * zeta(4 / 3) * (1.5 * g) ** (-4 / 3)
        row += [best, bound]
    say(f"{n:3d} {row[0]:12.4f} {row[1]:8.4f} {row[2]:12.4f} {row[3]:8.4f}")

say()
say("(5) end-to-end Loewdin bases at gap g = 4.6 n^2 (r clusters of size n)")
Mq = 8000
kq = np.arange(1, Mq + 1)
tq = np.cos(kq * np.pi / (Mq + 1))
wq = np.pi / (Mq + 1) * np.sin(kq * np.pi / (Mq + 1)) ** 2 * (2 / np.pi)   # int F W_0 dx = (2/pi) int F (1-t^2)^1/2 dt
xq = (3 * tq + 1) / 2
xI = np.linspace(0, 1, 20001)
tI = (2 * xI - 1) / 3
for (n, r) in [(3, 5), (6, 4), (10, 3)]:
    g = 4.6 * n * n
    etas = g * np.arange(r)
    N = n * r
    G = np.eye(N, dtype=complex)
    for i in range(r):
        for ip in range(r):
            if i != ip:
                G[i * n:(i + 1) * n, ip * n:(ip + 1) * n] = cross_block(n, n, etas[ip] - etas[i])
    eta_col = np.abs(G - np.eye(N)).sum(axis=0).max()
    lam, V = np.linalg.eigh(G)
    A = (V * lam ** -0.5) @ V.conj().T

    def basis(x, t):
        th = np.arccos(t)
        cols = []
        for i in range(r):
            for k in range(n):
                cols.append(np.exp(1j * etas[i] * x) * np.sin((k + 1) * th) / np.sin(th))
        return np.array(cols).T @ A

    Bq = basis(xq, tq)
    orth = np.abs((Bq.conj().T * wq) @ Bq - np.eye(N)).max()
    sup = np.abs(basis(xI, tI)).max()
    say(f"  n = {n:2d}, r = {r}: column-sum norm {eta_col:.4f}, max |Gram - Id| by quadrature {orth:.1e}, "
        f"sup_I |u| = {sup:.4f} (<= 1.5), constant max{{(9/8)^1/4, sup (mM)^1/4}} = "
        f"{max((9 / 8) ** 0.25, sup * (m * M) ** 0.25):.6f}")

say()
say("(6) two clusters of size n, Chebyshev blocks, weight W_0: eta(D) = column-sum norm of the cross-Gram matrix")
say("    eta(D) is evaluated at D = n itself.  D* = last crossing of 1/2: scan of [0.02, 3] n^2 with step 0.01; every local")
say("    maximum of the scan after the last sampled crossing that exceeds 0.45 is refined (bounded Brent), and the crossing")
say("    is located by bisection.  Beyond the scan, the estimate in the proof of Theorem C gives")
say("    eta(D) <= K_W n^2 (n+1) (3D/2)^(-3/2) <= 1/2 for D >= Dg = (2/3)(2 K_W n^2 (n+1))^(2/3) if 3Dg/2 >= 2(2n-1).")


def eta_many(n, Ds):
    """eta(D) for two blocks of size n at each distance D in Ds (cross_block vectorised over D)."""
    Ds = np.atleast_1d(np.asarray(Ds, float))
    lam = 1.5 * Ds
    mm = np.arange(2 * n - 1)
    cm = (1j ** mm) * (mm + 1) * jv(mm + 1, lam[:, None])
    P = np.zeros((Ds.size, 2 * n + 1), complex)
    for m in mm:
        P[:, m + 2] = P[:, m] + cm[:, m]
    K, L = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    return (np.abs(P[:, K + L + 2] - P[:, np.abs(K - L)]) * (2 / lam)[:, None, None]).sum(axis=1).max(axis=1)


def eta1(n, D):
    return eta_many(n, [D])[0]


dev = max(abs(eta1(n, D) - np.abs(cross_block(n, n, D)).sum(axis=0).max()) for n in [2, 7, 16]
          for D in [0.3, 5.0, 77.7, 900.0])
say(f"  vectorised eta(D) versus cross_block: max deviation {dev:.1e}")
h = 0.01
for n in [2, 4, 8, 16, 32]:
    lo, hi = 0.02 * n * n, 3.0 * n * n
    Ds = lo + h * np.arange(int(round((hi - lo) / h)) + 1)
    etas = np.concatenate([eta_many(n, Ds[i:i + 2000]) for i in range(0, Ds.size, 2000)])
    i_last = np.nonzero(etas > 0.5)[0][-1]
    peaks = []                                    # (D, eta) at the local maxima of the scan from i_last on
    for i in range(max(i_last, 1), Ds.size - 1):
        if etas[i] >= etas[i - 1] and etas[i] >= etas[i + 1]:
            if etas[i] > 0.45:
                r = minimize_scalar(lambda D: -eta1(n, D), bounds=(Ds[i - 1], Ds[i + 1]), method="bounded",
                                    options={"xatol": 1e-9})
                peaks.append((r.x, -r.fun))
            else:
                peaks.append((Ds[i], etas[i]))
    A = max([Ds[i_last]] + [D for D, v in peaks if v > 0.5])
    Dstar = brentq(lambda D: eta1(n, D) - 0.5, A, Ds[np.searchsorted(Ds, A, side="right")], xtol=1e-10)
    vmax, Dmax = max((v, D) for D, v in peaks if D > Dstar)
    slope = np.abs(np.diff(etas[i_last:])).max() / h
    Dg = (2 / 3) * (2 * kw * n * n * (n + 1)) ** (2 / 3)
    say(f"  n = {n:2d}: eta(D) at D = n: {eta1(n, float(n)):.3f}; D* = {Dstar:8.3f} = {Dstar / n ** 2:.3f} n^2")
    say(f"          eta > 1/2 at the start of the scan: {bool(etas[0] > 0.5)}; largest local maximum after D*: "
        f"{vmax:.4f} at D = {Dmax:.2f}; max |eta(D + h) - eta(D)|/h after the last crossing: {slope:.2f}")
    say(f"          Dg = {Dg / n ** 2:.3f} n^2; Dg < 3 n^2 and 3Dg/2 >= 2(2n-1): {bool(Dg < hi and 1.5 * Dg >= 2 * (2 * n - 1))}")
say()
say(f"total time {time.time() - T0:.1f} s")
OUT.close()
