"""Numerical evidence for item (B): circles with free radii, then annuli with area measure.

Fourier modes decouple.  For the conjugate measure the mode p gives the matrix
    M_p[l,j] = rho_l^(p-n_j)/(l-j),  j<l, n_j<=p,
and for the measure itself the mode q (any integer) gives
    N_q[l,j] = rho_l^(q+n_j)/(l-j),  j<l, q+n_j>=0.
All powers are evaluated through logarithms (log1p / expm1), because n_j=4*16^(j-1) is huge.
"""
import numpy as np
from math import pi, log

rng = np.random.default_rng(20261222)


def n(j):
    return 4.0 * 16.0 ** (j - 1)


def H(m):
    return float(sum(1.0 / s for s in range(1, m + 1)))


def logrho(d, t):
    """log rho_l for 1-rho_l = t_l*16^(1-l), l=2..d ; t in [1/2,1] is exactly rho in [r_l,(1+r_l)/2]."""
    l = np.arange(2, d + 1)
    return np.log1p(-t * 16.0 ** (1.0 - l))


def M(d, lr, p):
    A = np.zeros((d - 1, d))
    for a, l in enumerate(range(2, d + 1)):
        for j in range(1, l):
            if n(j) <= p:
                A[a, j - 1] = np.exp((p - n(j)) * lr[a]) / (l - j)
    return A


def N(d, lr, q):
    A = np.zeros((d - 1, d))
    for a, l in enumerate(range(2, d + 1)):
        for j in range(1, l):
            if q + n(j) >= 0:
                A[a, j - 1] = np.exp((q + n(j)) * lr[a]) / (l - j)
    return A


def nrm2(A):
    return float(np.linalg.norm(A, 2) ** 2)


print("== B1. annuli: 1-|z| in [t/2,t], t=16^(1-l); disjoint iff 16^(-l) < 16^(1-l)/2 :",
      all(16.0 ** (-l) < 0.5 * 16.0 ** (1 - l) for l in range(2, 60)))

print("\n== B2. circles with arbitrary radii in [r_l,(1+r_l)/2], chosen independently")
print("  d | sup C(conj mu) random radii | extreme radii (t=1/2) | min C-lower-bound/(9/16d sum H^2) | C(mu) at mode 0 / log^2 d (min over radii)")
for d in (2, 3, 5, 8, 12, 16, 20):
    best_up, worst_low, minC0 = 0.0, np.inf, np.inf
    base = 9.0 / (16 * d) * sum(H(l - 1) ** 2 for l in range(2, d + 1))
    trials = 200 if d <= 12 else 80
    for _ in range(trials):
        t = rng.uniform(0.5, 1.0, d - 1)
        if rng.random() < 0.3:
            t = rng.choice([0.5, 1.0], d - 1)
        lr = logrho(d, t)
        up = 0.0
        for k in range(1, d + 1):
            up = max(up, nrm2(M(d, lr, n(k))))
            extra = 0.0 if k == d else np.exp(rng.uniform(0, np.log(n(k + 1) - n(k) - 1)))
            up = max(up, nrm2(M(d, lr, n(k) + np.floor(extra))))
        best_up = max(best_up, up)
        A0 = N(d, lr, 0.0)
        f0 = np.ones(d) / np.sqrt(d)
        worst_low = min(worst_low, float(np.sum((A0 @ f0) ** 2)) / base)
        minC0 = min(minC0, nrm2(A0) / log(d) ** 2)
    lr = logrho(d, np.full(d - 1, 0.5))
    ext = max(nrm2(M(d, lr, n(k))) for k in range(1, d + 1))
    print(f" {d:2d} | {best_up:9.5f} | {ext:9.5f} | {worst_low:7.4f} | {minC0:7.4f}")

print("\n== B3. second part of M_p: Hilbert-Schmidt bound (pi^2/6) sum exp(-(15/4)16^s) =",
      pi ** 2 / 6 * sum(np.exp(-3.75 * 16.0 ** s) for s in range(6)),
      "; total with pi^2:", pi ** 2 + pi ** 2 / 6 * sum(np.exp(-3.75 * 16.0 ** s) for s in range(6)))
worst = 0.0
for d in (5, 10, 20):
    lr = logrho(d, np.full(d - 1, 0.5))
    for k in range(2, d + 1):
        A = M(d, lr, n(k))[: k - 1]           # rows l=2..k
        worst = max(worst, float(np.sum(A ** 2)))
print("   largest actual squared Hilbert-Schmidt norm of the rows l<=k:", worst)


def moment(l, m):
    """integral of rho^m against 2 rho d rho/(b^2-a^2) on [a,b]=[r_l,(1+r_l)/2]."""
    de = 16.0 ** (1.0 - l)
    la, lb = np.log1p(-de), np.log1p(-de / 2)
    return 2.0 / (m + 2) * np.exp((m + 2) * lb) * -np.expm1(-(m + 2) * (lb - la)) / (de * (1 - 0.75 * de))


def gram_bar(d, p):
    G = np.zeros((d, d))
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            if n(i) <= p and n(j) <= p:
                G[i - 1, j - 1] = sum(moment(l, (p - n(i)) + (p - n(j))) / ((l - i) * (l - j))
                                      for l in range(max(i, j) + 1, d + 1))
    return G


def gram(d, q):
    G = np.zeros((d, d))
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            if q + n(i) >= 0 and q + n(j) >= 0:
                G[i - 1, j - 1] = sum(moment(l, 2 * q + n(i) + n(j)) / ((l - i) * (l - j))
                                      for l in range(max(i, j) + 1, d + 1))
    return G


print("\n== B4. annuli with normalized area measure (density c_l phi phi*, c_l = 1/A(annulus))")
print("  d | C(conj mu) (max over modes) | C(mu) at mode 0 | f0-value | f0-value/log^2 d | A-ratio (1/c_l)/16^(1-l) min..max")
for d in (2, 5, 10, 20, 40):
    up = max(np.linalg.eigvalsh(gram_bar(d, n(k)))[-1] for k in range(1, d + 1))
    G = gram(d, 0.0)
    f0 = np.ones(d) / np.sqrt(d)
    val = f0 @ G @ f0
    ratios = [1 - 0.75 * 16.0 ** (1.0 - l) for l in range(2, d + 1)]
    print(f" {d:2d} | {up:9.5f} | {np.linalg.eigvalsh(G)[-1]:9.4f} | {val:8.4f} | {val / log(d) ** 2:7.4f} | {min(ratios):.5f}..{max(ratios):.5f}")

print("\n== B5. brute force for d=3 on a grid (no Fourier decoupling), random polynomials")
d = 3
nn = [4, 64, 1024]
deg = 1300
Nth = 8192
th = np.exp(2j * pi * np.arange(Nth) / Nth)
for trial in range(3):
    fh = (rng.normal(size=(d, deg + 1)) + 1j * rng.normal(size=(d, deg + 1))) * (1.0 / np.sqrt(1 + np.arange(deg + 1)))
    fh /= np.sqrt(np.sum(np.abs(fh) ** 2))
    # Gauss-Legendre in rho on each annulus, weight 2 rho/(b^2-a^2)
    x, w = np.polynomial.legendre.leggauss(12)
    tot_bar = tot = 0.0
    for l in (2, 3):
        a = 1 - 16.0 ** (1 - l)
        b = (1 + a) / 2
        for xi, wi in zip(x, w):
            rho = (a + b) / 2 + (b - a) / 2 * xi
            ww = wi * (b - a) / 2 * 2 * rho / (b ** 2 - a ** 2)
            vals = np.array([np.fft.ifft(fh[j] * rho ** np.arange(deg + 1), Nth) * Nth for j in range(d)])
            s_bar = sum(th ** nn[j - 1] * vals[j - 1] / (l - j) for j in range(1, l))
            s = sum(th ** (-nn[j - 1]) * vals[j - 1] / (l - j) for j in range(1, l))
            tot_bar += ww * np.mean(np.abs(s_bar) ** 2)
            tot += ww * np.mean(np.abs(s) ** 2)
    # same number from the mode matrices
    chk_bar = 0.0
    for p in range(deg + nn[-1] + 1):
        v = np.array([fh[j, p - nn[j]] if 0 <= p - nn[j] <= deg else 0 for j in range(d)])
        if np.any(v != 0):
            chk_bar += np.real(np.conj(v) @ gram_bar(d, float(p)) @ v)
    print(f"   trial {trial}: grid value conj {tot_bar:.8f}, from modes {chk_bar:.8f};  grid value mu {tot:.6f}")
