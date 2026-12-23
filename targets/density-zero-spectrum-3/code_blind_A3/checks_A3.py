# Curated by Paata Ivanisvili
"""Numerical checks for blind_reconstruction_A3.md (evidence only; no proof uses them).

1  class splitting (3.2): the constant does not depend on R; sum over classes is the identity
2  class splitting for bounded chirps: norms do not depend on the bandwidth N, while cutting
   into pieces of bounded bandwidth gives a sum of sup norms of order sqrt(N)
3  Lemma S: size of r, measure of {b != 0}
4  one stage of Theorem A': telescoping identity (T is small here, so the new remainder is
   not small; the size of r is tested in check 3)
5  Lemma Q: decay of the Fourier coefficients of G and H, uniformly in M and eta
"""
import numpy as np

rng = np.random.default_rng(3)


def gauss(n):
    return np.polynomial.legendre.leggauss(n)


XB, WB = gauss(2000)
XB = XB / 2
WB = WB / 2
BRAW = np.exp(-1 / (0.5 - XB) - 1 / (0.5 + XB))
BNORM = np.sum(WB * BRAW)
BVAL = BRAW / BNORM


def beta(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 0.5
    out[m] = np.exp(-1 / (0.5 - x[m]) - 1 / (0.5 + x[m])) / BNORM
    return out


def beta_hat(xi):
    xi = np.atleast_1d(np.asarray(xi, float))
    out = np.empty(xi.shape)
    for s in range(0, xi.size, 4000):
        out.flat[s:s + 4000] = np.cos(np.outer(xi.flat[s:s + 4000], XB)) @ (WB * BVAL)
    return out


GRID = np.linspace(-0.5, 0.5, 200001)
CDF = np.concatenate([[0], np.cumsum((beta(GRID)[1:] + beta(GRID)[:-1]) / 2) * (GRID[1] - GRID[0])])
CDF /= CDF[-1]


def plateau(x, a):
    """1_[-a,a] * beta"""
    return np.interp(x + a, GRID, CDF, left=0, right=1) - np.interp(x - a, GRID, CDF, left=0, right=1)


def kappa(x):
    return plateau(x, 0.5)


def zeta(x):
    return plateau(x, 1.5)


def kappa_hat(x):
    x = np.asarray(x, float)
    return np.sinc(x / (2 * np.pi)) * beta_hat(x)


B0 = float(beta(np.array([0.0]))[0])


def chi(t):
    """chi^ = beta/beta(0): support [-1/2,1/2], chi^(0) = 1"""
    return beta_hat(t).reshape(np.shape(t)) / (2 * np.pi * B0)


def kernel(L, M):
    """V = D^{2M}/mean on a fine grid of one period; returns function and mean"""
    n = 1 << int(np.ceil(np.log2(16 * L * M)))
    x = 2 * np.pi * np.arange(n) / n

    def D(y):
        y = np.asarray(y, float)
        s = np.sin(y / 2)
        with np.errstate(divide="ignore", invalid="ignore"):
            d = np.sin(L * y / 2) / (L * s)
        return np.where(np.abs(s) < 1e-13, 1.0, d)

    mean = np.mean(D(x) ** (2 * M))
    return (lambda y: D(np.mod(y + np.pi, 2 * np.pi) - np.pi) ** (2 * M) / mean), n


print("== 1. class splitting, constant in (3.2)")
print("partition of unity: max|sum kappa(x-m) - 1| =",
      f"{np.max(np.abs(sum(kappa(np.linspace(-0.5, 0.5, 1001) - m) for m in range(-2, 3)) - 1)):.1e}",
      "  max_{1<=l<=20}|kappa^(2 pi l)| =", f"{np.max(np.abs(kappa_hat(2 * np.pi * np.arange(1, 21)))):.1e}")
for R in (1, 2, 3, 10, 50, 300):
    j = np.arange(-60 * R, 60 * R + 1)
    k = np.abs(kappa_hat(2 * np.pi * j / R)) / R
    print(f"R={R:4d}  sum|beta_j| = {k.sum():.3f}   sum|beta_j|(1+2pi|j|/R)^4 = {(k * (1 + 2 * np.pi * np.abs(j) / R) ** 4).sum():.1f}")

print("== 2. bounded chirps exp(i N t^2/6) on |t| < 3 (frequencies up to N, modulus <= 1)")
n = 1 << 18
P = 2 * np.pi * 8
t = P * (np.arange(n) / n - 0.5)
xi = 2 * np.pi * np.fft.fftfreq(n, d=P / n)
env = np.clip(1 - np.abs(t) / 3, 0, None)
for N in (32, 128, 512, 1024):
    p = np.fft.ifft(np.fft.fft(env * np.exp(1j * N * t * t / 6)) * plateau(xi / (4 * N), 0.75))
    ph = np.fft.fft(p)
    row = []
    for R in (2, 5, 20):
        sup = 0
        tot = np.zeros(n, complex)
        for c in range(R):
            d = np.mod(xi - c + R / 2, R) - R / 2
            q = np.fft.ifft(ph * (kappa(d) if R > 2 else kappa(d) + kappa(d - R) + kappa(d + R)))
            sup = max(sup, np.max(np.abs(q)))
            tot += q
        row.append(f"R={R}: {sup / np.max(np.abs(p)):.2f} (sum error {np.max(np.abs(tot - p)):.0e})")
    single = 0.0
    lim = N + 60
    for m in range(-lim, lim + 1):
        idx = np.abs(xi - m) < 1
        z = np.zeros(n, complex)
        z[idx] = ph[idx] * kappa(xi[idx] - m)
        single += np.max(np.abs(np.fft.ifft(z)))
    print(f"N={N:5d} |p|={np.max(np.abs(p)):.2f}  max_c|P_c p|/|p|: " + "; ".join(row)
          + f";  unit pieces: sum of sups = {single:.1f}, over sqrt N = {single / np.sqrt(N):.2f}")

print("== 3. Lemma S: r = (tail of chi) + (V off its peak); measure of {b != 0} counted exactly")
for eta, T, M in ((0.5, 50, 8), (0.5, 100, 10), (0.5, 200, 14), (0.5, 400, 18), (0.1, 400, 18)):
    eps = eta / (8 * T)
    L = int(np.ceil(2 * np.pi / eps))
    V, _ = kernel(L, M)
    sup_V = float(V(np.array([0.0]))[0])
    off = float(np.max(V(np.concatenate([np.linspace(eps, 40 * eps, 200001), np.linspace(40 * eps, np.pi, 200001)]))))
    s_ = np.linspace(T, 6 * T, 20001)
    tail = float(np.max(np.abs(chi(s_)) * (1 - zeta(s_ / T)))) * sup_V
    peak = float(np.max(np.abs(chi(np.linspace(0, 5, 501))))) * off
    worst = 0.0
    for lam in (1.0, 1.7, 37.3, 1000.1):
        kk = np.arange(-int(3 * T * lam / (2 * np.pi)) - 2, int(3 * T * lam / (2 * np.pi)) + 3)
        lo = np.maximum((2 * np.pi * kk - 2 * eps) / lam, -2 * T)
        hi = np.minimum((2 * np.pi * kk + 2 * eps) / lam, 2 * T)
        worst = max(worst, float(np.sum(np.clip(hi - lo, 0, None))))
    print(f"eta={eta} T={T} M={M} L={L}: |V|={sup_V:.1e} <= {2 * np.pi * L * np.sqrt(M):.1e}; "
          f"V off the peak {off:.1e} <= {2 * np.pi * L * np.sqrt(M) * 4.0 ** -M:.1e}; "
          f"measure {worst:.3f} <= {eta}; sup|r| <= {tail:.1e} + {peak:.1e}")

print("== 4. one stage of Theorem A' (R = 3 classes, |j| <= J)")
nn = 1 << 21
P = 2 * np.pi * 12
t = P * (np.arange(nn) / nn - 0.5)
xi = 2 * np.pi * np.fft.fftfreq(nn, d=P / nn)
env = np.clip(1 - np.abs(t) / 3, 0, None)
f = env * sum(2.0 ** (-0.5 * k) * np.cos(2.0 ** k * t + k * k) for k in range(0, 9))
N = 300
p = np.fft.ifft(np.fft.fft(f) * plateau(xi / N, 0.75))
R, J = 3, 12
T, M, eta = 12, 12, 0.02
eps = eta / (8 * T)
L = int(np.ceil(2 * np.pi / eps))
V, _ = kernel(L, M)
tg = np.linspace(t[0] - J - 1, t[-1] + J + 1, 60001)
chg = chi(tg)
sumh = np.zeros(nn, complex)
sumB = np.zeros(nn, complex)
new = f - p
bad = np.zeros(nn, bool)
for c in range(R):
    d = np.mod(xi - c + R / 2, R) - R / 2
    pc = np.fft.ifft(np.fft.fft(p) * kappa(d))
    for j in range(-J, J + 1):
        lam = 40 + 60 * rng.random()
        s = t - j
        ch = np.interp(s, tg, chg)
        x = np.mod(lam * s + np.pi, 2 * np.pi) - np.pi
        th = zeta(x / eps)
        Vv = V(x)
        b = ch * zeta(s / T) * Vv * th
        sumB += pc * b
        bad |= b != 0
        new = new + pc * (ch * Vv - b)
        sumh += pc * ch * (Vv - 1)
    new = new + pc * (1 - sum(np.interp(t - j, tg, chg) for j in range(-J, J + 1)))
print(f"|f| = {np.max(np.abs(f)):.2f}, |f-p| = {np.max(np.abs(f - p)):.3f}, |new remainder| = {np.max(np.abs(new)):.3f},"
      f" identity error = {np.max(np.abs(sumh - (sumB + new - f))):.1e}")
print(f"measure of the exceptional set {np.mean(bad) * P:.2f} <= sum of eta = {eta * R * (2 * J + 1):.2f};"
      f" |sum B| = {np.max(np.abs(sumB)):.0f}; |f - sum B| off the set minus |f| = "
      f"{np.max(np.abs((f - sumB)[~bad] - f[~bad])):.1e}")

print("== 5. Lemma Q: coefficients of G = V theta, H = V(1 - theta); c0 = 0.5")
c0 = 0.5
y = np.linspace(1, 900, 3000)
bh = np.abs(beta_hat(y))
ok = bh > 1e-14
print(f"sup |beta^(x)| exp(2 c0 sqrt x) for x in [1,900] above rounding: {np.max((bh * np.exp(2 * c0 * np.sqrt(y)))[ok]):.2f}")
for M, eta in ((2, 1.0), (2, 0.1), (4, 1.0), (4, 0.1), (8, 1.0), (8, 0.1), (10, 1.0)):
    for eta in (eta,):
        T = 9.0 * M * M
        eps = eta / (8 * T)
        L = int(np.ceil(2 * np.pi / eps))
        V, n = kernel(L, M)
        n = max(n, 1 << 20)
        x = 2 * np.pi * np.arange(n) / n
        x = np.where(x > np.pi, x - 2 * np.pi, x)
        Vv = V(x)
        th = zeta(x / eps)
        Gn = np.abs(np.fft.fft(Vv * th)) / n
        H = Vv * (1 - th)
        Hn = np.abs(np.fft.fft(H)) / n
        k = np.abs(np.fft.fftfreq(n, 1 / n))
        w = np.exp(c0 * np.sqrt(eps * k) - 3 * c0 * np.sqrt(M))
        sel = Gn > 1e-13
        qG = np.max((Gn * w)[sel])
        selH = Hn > 1e-15 * max(1, np.max(H))
        qH = np.max((Hn * np.exp(M / 2 + (c0 / 2) * np.sqrt(eps * k)) / L)[selH]) if selH.any() else float("nan")
        print(f"M={M:2d} eta={eta:4.1f} L={L:7d} sup|G_n|={np.max(Gn):.2f}  C_G={qG:.2e}  sup H={np.max(H):.1e} "
              f"bound {2 * np.pi * L * np.sqrt(M) * 4.0 ** -M:.1e}  C_H={qH:.2e}")
