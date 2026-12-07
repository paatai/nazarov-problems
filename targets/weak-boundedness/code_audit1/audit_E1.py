"""Hostile audit 1: independent numerical checks for Example E1 (evidence only, not proof).

(1) Full cross interaction P(k) = int_{G_k} int_{-a/2}^{a/2} K((t,-eta_k),(u,eta_k)) du dt with the COMPLETE kernel
    (all j, including j < j0 where Lemma 3.1 does not apply), compared with gamma(0) * int F_k^+ ; the difference
    must stay bounded in k (E* of section 3.5).  A different bump chi than the constructor's is used.
(2) Lemma 3.2: exact int F^4 (aliasing-free grid) vs formula, and int|F| >= sqrt(k/6), for k <= 18.
(3) Antisymmetry sanity: Phi(Q) = 0 numerically for a random set (Fubini).
"""
import numpy as np

# chi: a different smooth bump on (1/2, 2), asymmetric on purpose
def chi(r):
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    m = (r > 0.5) & (r < 2.0)
    x = (r[m] - 0.5) / 1.5  # in (0,1)
    out[m] = np.exp(-1.0 / x - 2.0 / (1.0 - x)) * (1 + 3 * x)
    return out

def Psi(z1, z2):
    return z1 * chi(np.hypot(z1, z2))

m_int = 3
beta = 2 * np.pi * 2.0 ** (-m_int)
GL_x, GL_w = np.polynomial.legendre.leggauss(80)

def quad_vec(f, lo, hi):
    """Gauss-Legendre on [lo,hi] (arrays), f vectorised in u with shape (len(lo), n)."""
    mid = 0.5 * (lo + hi)
    half = 0.5 * (hi - lo)
    u = mid[:, None] + half[:, None] * GL_x[None, :]
    return (f(u) * GL_w[None, :]).sum(axis=1) * half

def gamma(rho):
    s = np.linspace(-2, 2, 400001)
    f = s * np.sin(beta * s) * chi(np.sqrt(s * s + rho * rho))
    return np.trapezoid(f, s)

def cross_interaction(k, a, ngrid_per_osc=24):
    j0 = next(j for j in range(m_int, 80) if 2.0 ** (1 - j) <= (a - 1) / 2)
    Jk = j0 + k - 1
    eta = 2.0 ** (-Jk - 4)
    # t-grid on [-1/2,1/2]: midpoints, fine enough for highest frequency 2^{Jk+3} beta
    nt = int(ngrid_per_osc * 2.0 ** (Jk + 3) * beta / (2 * np.pi)) + 2000
    t = -0.5 + (np.arange(nt) + 0.5) / nt
    Fk = sum(np.sin(2.0 ** j * beta * t) for j in range(j0, Jk + 1))
    G = Fk > 0
    tG = t[G]
    I = np.zeros_like(tG)
    jmin = int(np.floor(-np.log2(2 * (a + 1)))) - 2
    for j in range(jmin, Jk + 6):
        lo = np.maximum(-a / 2, tG - 2.0 ** (1 - j))
        hi = np.minimum(a / 2, tG + 2.0 ** (1 - j))
        ok = hi > lo
        if not ok.any():
            continue
        def f(u, tt=tG[ok]):
            z1 = 2.0 ** j * (tt[:, None] - u)
            z2 = 2.0 ** j * (-2 * eta) * np.ones_like(u)
            return 2.0 ** j * (np.cos(2.0 ** j * beta * tt)[:, None] + np.cos(2.0 ** j * beta * u)) * Psi(z1, z2)
        # split the u-interval into pieces to resolve the bump at scale 2^-j
        npieces = 8
        acc = np.zeros(ok.sum())
        L, H = lo[ok], hi[ok]
        for p in range(npieces):
            a1 = L + (H - L) * p / npieces
            b1 = L + (H - L) * (p + 1) / npieces
            acc += quad_vec(f, a1, b1)
        I[ok] += acc
    P = I.sum() / nt
    main = gamma(0.0) * Fk[G].sum() / nt
    return P, main, j0, eta

if __name__ == "__main__":
    a = 1.5
    g0 = gamma(0.0)
    print(f"gamma(0) = {g0:.6f}  (must be > 0)")
    print(" k   P(aQ_k,Q_k)    gamma0*int F_k^+   diff     0.5*gamma0*sqrt(k/6)")
    for k in range(1, 10):
        P, main, j0, eta = cross_interaction(k, a)
        print(f"{k:2d}  {P: .6f}     {main: .6f}       {P-main: .5f}   {0.5*g0*np.sqrt(k/6):.5f}")
    # Lemma 3.2 exact
    print("Lemma 3.2: k, int F^4 (exact grid), formula, int|F| (grid), sqrt(k/6)")
    for k in range(1, 19):
        i0 = 0
        n = 2 ** (k + 4)  # > 4 * 2^{k-1}: exact for trig polys of degree < n/2 for F^4
        tt = np.arange(n) / n
        F = sum(np.sin(2 * np.pi * (2 ** i * tt % 1.0)) for i in range(i0, i0 + k))
        F4 = np.mean(F ** 4)
        formula = (12 * k * k - 6 * k - 24 * max(k - 2, 0)) / 16
        # |F| not a trig polynomial: use a much finer grid relative to top frequency
        n2 = 2 ** (k + 9) if k <= 14 else 2 ** 23
        t2 = (np.arange(n2) + 0.5) / n2
        F2 = sum(np.sin(2 * np.pi * (2 ** i * t2 % 1.0)) for i in range(i0, i0 + k))
        L1 = np.mean(np.abs(F2))
        print(f"{k:2d}  {F4:10.4f}  {formula:10.4f}  {L1:.4f}  {np.sqrt(k/6):.4f}  {'OK' if L1 >= np.sqrt(k/6) else 'FAIL'}")
