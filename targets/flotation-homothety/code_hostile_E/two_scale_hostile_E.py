"""Hostile audit E, check 3: the two-scale estimates (E3-2s) and (E4-2s) of Proposition E.5, Steps 1-4.

For h = 1 + f (pi-periodic trigonometric f, d3 = 0.01; no normalisation and no equation needed for Steps 1-4):
  X3 = ||(Phi_lambda - Phi_0)''||      (spectral second derivative of quadrature values),
  X4 = osc(E - Psi_2),  E = (Phi_lambda - Phi_0)/lambda^2,  Psi_2 = h^3 Xi(theta,0)/6,  Xi = -1/(P S^3)   (main.tex lem:psi2),
against
  (E3-2s)  e30 lam^2 d3 + e3< lam^2 ||rho_<''|| + e3> lam ||rho_>'|| + e3q lam d1 d2,
  (E4-2s)  e40 lam^2 d3 + e4< lam^2 ||rho_<''|| + e4> lam ||rho_>'||,
for the splits f_< = f, f_< = 0 and f_< = V_{N0} f (de la Vallee Poussin, N0 = ceil(kappa/lam), kappa = 0.091, 0.5).
Constants: my enclosures (constants_hostile_E.py), rounded up.  Evidence only.
"""
import numpy as np

rng = np.random.default_rng(7)
e30, e3s, e3r, e3q = 1.402944184, 0.2374691915, 0.6356467953, 2.705176692
e40, e4s, e4r = 2.432944652, 0.02917744618, 0.1301681147


def fval(ks, a, b, x, n=0):
    out = np.zeros_like(x)
    for k, ak, bk in zip(ks, a, b):
        kn = float(k) ** n
        c, s = np.cos(k * x), np.sin(k * x)
        ph = n % 4
        out += kn * ((ak * c + bk * s) if ph == 0 else (-ak * s + bk * c) if ph == 1 else
                     (-ak * c - bk * s) if ph == 2 else (ak * s - bk * c))
    return out


def beta_plus(ks, a, b, th, u, iters=10):
    beta = th + np.arccos(np.clip(u, -1, 1))
    for _ in range(iters):
        al = beta - th
        h0, h1, h2 = 1 + fval(ks, a, b, beta), fval(ks, a, b, beta, 1), fval(ks, a, b, beta, 2)
        G = h0 * np.cos(al) - h1 * np.sin(al) - u
        beta = beta - G / (-(h0 + h2) * np.sin(al))
    return beta


def bco(ks, a, b, th, u):
    be = beta_plus(ks, a, b, th, u)
    return (1 + fval(ks, a, b, be)) * np.sin(be - th) + fval(ks, a, b, be, 1) * np.cos(be - th)


def ell(ks, a, b, th, u):
    return bco(ks, a, b, th, u) + bco(ks, a, b, th, -u)


def spec_d2(v):
    M = len(v)
    F = np.fft.fft(v)
    k = np.fft.fftfreq(M, 1.0 / M)
    F[np.abs(k) > M // 3] = 0
    return np.real(np.fft.ifft(-(k ** 2) * F))


def even_near(x):
    return max(int(round(x / 2.0)) * 2, 4)


def family(name, lam):
    if name == "low 4..12":
        ks = np.array([4, 6, 8, 10, 12])
        return ks, rng.normal(size=5) / ks ** 3, rng.normal(size=5) / ks ** 3
    if name == "mode 4 + mode ~1/lam":
        k = even_near(1 / lam)
        return np.array([4, k]), np.array([1.0, 0.0]), np.array([0.0, 3.0 / k ** 3])
    if name == "pair ~1/lam":
        k = even_near(1 / lam)
        return np.array([k, k + 4]), np.array([1.0, 0.0]), np.array([0.3, 1.0])
    if name == "pair ~3/lam":
        k = even_near(3 / lam)
        return np.array([k, k + 6]), np.array([1.0, 0.5]), np.array([0.0, 1.0])
    raise KeyError


def vp_symbol(k, N):
    k = np.abs(k)
    return np.clip(2.0 - k / N, 0.0, 1.0) if N > 0 else np.zeros_like(k, dtype=float)


xg, wg = np.polynomial.legendre.leggauss(48)
print("(E3-2s) and (E4-2s): ratios X3/bound and X4/bound, d3 = 0.01")
print(f"{'family':24s} {'lam':>6s} {'split':>10s} {'X3/(E3-2s)':>11s} {'X4/(E4-2s)':>11s}")
worst3 = worst4 = 0.0
for nm in ["low 4..12", "mode 4 + mode ~1/lam", "pair ~1/lam", "pair ~3/lam"]:
    for lam in [0.1, 0.05, 0.025]:
        ks, a, b = family(nm, lam)
        M = int(2 ** np.ceil(np.log2(max(2048, 16 * ks.max()))))
        th = np.linspace(0, 2 * np.pi, M, endpoint=False)
        aa = np.array([np.max(np.abs(fval(ks, a, b, th, j))) for j in range(4)])
        s = 0.01 / aa.sum()
        a, b, aa = a * s, b * s, aa * s
        d = np.cumsum(aa)
        h = 1 + fval(ks, a, b, th)
        # Phi_lambda = 1/2 int_0^h ell(theta, lam v) dv ; Phi_0 = 1/2 h ell(theta, 0)
        Phil = np.zeros(M)
        for xi, wi in zip(xg, wg):
            v = 0.5 * h * (xi + 1)
            Phil += wi * ell(ks, a, b, th, lam * v)
        Phil *= 0.25 * h
        Phi0 = 0.5 * h * ell(ks, a, b, th, 0 * th)
        X3 = np.max(np.abs(spec_d2(Phil - Phi0)))
        be0 = beta_plus(ks, a, b, th, 0 * th)
        P0 = 1 + fval(ks, a, b, be0) + fval(ks, a, b, be0, 2)
        Xi0 = -1.0 / (P0 * np.sin(be0 - th) ** 3)
        Psi2 = h ** 3 * Xi0 / 6
        Ecal = (Phil - Phi0) / lam ** 2
        X4 = np.ptp(Ecal - Psi2)
        for split in ["f_<=f", "f_<=0", "VP k=.091", "VP k=0.5"]:
            if split == "f_<=f":
                sym = np.ones(len(ks))
            elif split == "f_<=0":
                sym = np.zeros(len(ks))
            else:
                kap = 0.091 if "091" in split else 0.5
                sym = vp_symbol(ks, int(np.ceil(kap / lam)))
            al, bl = a * sym, b * sym
            ar, br = a * (1 - sym), b * (1 - sym)
            rs2 = np.max(np.abs(fval(ks, al, bl, th, 2) + fval(ks, al, bl, th, 4)))
            rr1 = np.max(np.abs(fval(ks, ar, br, th, 1) + fval(ks, ar, br, th, 3)))
            B3 = e30 * lam ** 2 * d[3] + e3s * lam ** 2 * rs2 + e3r * lam * rr1 + e3q * lam * d[1] * d[2]
            B4 = e40 * lam ** 2 * d[3] + e4s * lam ** 2 * rs2 + e4r * lam * rr1
            worst3, worst4 = max(worst3, X3 / B3), max(worst4, X4 / B4)
            print(f"{nm:24s} {lam:6.3f} {split:>10s} {X3 / B3:11.4f} {X4 / B4:11.4f}")
print(f"max ratio (E3-2s) = {worst3:.4f}, max ratio (E4-2s) = {worst4:.4f}; all <= 1: {worst3 <= 1 and worst4 <= 1}")
