"""Numerical checks for constructor_B.md, sections 4-6 and 8.

(1) Lemma H: density of sigma = hitting time of r_1 from x = 1 (and the analytic bound (*) at t = 1/(2 gamma)).
(2) Lemma E: E_1 sigma = int_{r1}^1 M(z)/m(z) dz versus 1.5 log(gamma)/gamma.
(3) Lemma F (conjecture): the density of the hitting time of 1/2 by BESQ^{2-gamma/4} started at y0 satisfies
    s f(s; y0) <= C gamma^{1/2}; computed by numerical Laplace inversion (mpmath, Talbot) of
    E e^{-lam T} = (y0/y1)^{mu/2} K_mu(sqrt(2 lam y0)) / K_mu(sqrt(2 lam y1)),  mu = gamma/8, y1 = 1/2.
Usage: python hitting_checks.py [part]   (part in {1,2,3}; default all)
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

R1 = 2 ** -0.5


def Hrel(r, g):
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    a = (r >= R1) & (r < 1)
    out[a] = (g / 4) * (np.log(r[a]) + 1 - r[a] ** 2) - (g / 8) * (1 - np.log(2))
    b = r >= 1
    out[b] = -(g / 4) * np.log(r[b]) - (g / 8) * (1 - np.log(2))
    return out


def b_drift(r, g):
    r = np.asarray(r, dtype=float)
    out = 1 / r
    a = (r >= R1) & (r < 1)
    out[a] = (1 + g / 4) / r[a] - g * r[a] / 2
    c = r >= 1
    out[c] = (1 - g / 4) / r[c]
    return out


def V_pot(r, g):
    """V = b^2/4 + b'/2 on (r1, inf)."""
    r = np.asarray(r, dtype=float)
    A = 1 + g / 4
    B = 1 - g / 4
    out = np.where(r < 1, (A ** 2 - 2 * A) / (4 * r ** 2) + g ** 2 * r ** 2 / 16 - g * (A + 1) / 4,
                   (B ** 2 - 2 * B) / (4 * r ** 2))
    return out


def seg_int(f, a, b, n=12):
    xs, ws = leggauss(n)
    cuts = [a] + [c for c in (R1, 1.0) if a < c < b] + [b]
    tot = 0.0
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        x = 0.5 * (hi - lo) * xs + 0.5 * (hi + lo)
        tot += 0.5 * (hi - lo) * np.sum(ws * f(x))
    return tot


def part1():
    print("(1) Lemma H")
    for g in [100.0, 300.0, 1000.0, 3000.0, 1e4]:
        rr = np.linspace(R1 + 1e-9, 3, 200001)
        print(f"  g={g:7.0f}: min V on (r1,3) = {V_pot(rr, g).min():.3f}  vs  -(g/2+1) = {-(g / 2 + 1):.3f}")
        # analytic bound (*) at t = 1/(2g), sup over x
        t = 1 / (2 * g)
        xs = R1 + np.concatenate((np.linspace(1e-6, 0.3, 30001), np.linspace(0.3, 3, 3001)))
        logm = lambda x: np.log(x) + Hrel(x, g)
        bound = np.exp(0.5 * (logm(np.array([R1]))[0] - logm(xs)) + (g / 2 + 1) * t) * (xs - R1) / (
            2 * np.sqrt(np.pi) * t ** 1.5) * np.exp(-(xs - R1) ** 2 / (4 * t))
        # chain: nodes on [r1, rmax], absorbing at r1, start at x=1
        rmax = 1.15 if g >= 1000 else 1.6
        h = min(0.5 / g, 0.05 * g ** -0.5)
        r = np.arange(R1, rmax + h / 2, h)
        N = len(r)
        mfun = lambda x: x * np.exp(Hrel(x, g) - Hrel(np.array([1.0]), g)[0] * 0)  # m up to the factor e^{H(0)}
        edges = np.concatenate(([r[0]], 0.5 * (r[1:] + r[:-1]), [r[-1]]))
        M = np.array([seg_int(mfun, edges[i], edges[i + 1]) for i in range(N)])
        Rs = np.array([seg_int(lambda x: 1 / mfun(x), r[i], r[i + 1]) for i in range(N - 1)])
        c = 1 / Rs
        # interior nodes 1..N-1 (node 0 absorbing), reflecting at rmax
        n = N - 1
        K = np.zeros((n, n))
        for i in range(1, N):
            j = i - 1
            # edge to the left (i-1,i) with conductance c[i-1]
            K[j, j] -= c[i - 1]
            if i - 1 >= 1:
                K[j, j - 1] += c[i - 1]
            if i <= N - 2:
                K[j, j] -= c[i]
                K[j, j + 1] += c[i]
        Mi = M[1:]
        Ms = np.sqrt(Mi)
        A = K / Ms[:, None] / Ms[None, :]
        lam, U = np.linalg.eigh(A)
        k = int(np.argmin(abs(r - 1.0))) - 1
        ts = np.linspace(1e-5, 6 * np.log(g) / g, 3000)
        # P_t(k, 1) for interior index 0 (node adjacent to r1)
        Pk0 = (U[k, :] * U[0, :]) @ np.exp(np.outer(lam, ts)) * np.sqrt(Mi[0] / Mi[k])
        f = Pk0 * c[0] / Mi[0]
        mean = np.trapezoid(ts * f, ts)
        print(f"     sup_x bound(*) at t=1/(2g): {bound.max() / g:.4f} g   (claim <= 0.9 g)")
        print(f"     chain: N={N}, max density of sigma from 1 = {f.max() / g:.4f} g at t={ts[f.argmax()] * g:.3f}/g;"
              f" mass={np.trapezoid(f, ts):.4f}, mean={mean * g / np.log(g):.4f} log(g)/g")


def part2():
    print("(2) Lemma E: E_1 sigma = int_{r1}^1 M(z)/m(z) dz")
    for g in [100.0, 300.0, 1e3, 1e4, 1e5, 1e6]:
        # work with log m relative to m(r1); M(z)/m(z) = int_z^inf exp(logm(y)-logm(z)) dy
        logm = lambda x: np.log(x) + Hrel(np.atleast_1d(x), g)
        def ratio(z):
            lz = logm(z)[0]
            f = lambda y: np.exp(logm(y)[0] - lz)
            w = min(1.0 - z, 50 / g + 10 * g ** -0.5) if z < 1 else 0
            val = 0.0
            if z < 1:
                val += quad(f, z, z + w, limit=200)[0]
                if z + w < 1:
                    val += quad(f, z + w, 1, limit=200)[0]
                val += np.exp(-lz) * (1 / (g / 4 - 2)) * np.exp(Hrel(np.array([1.0]), g)[0])
            return val
        zs = R1 + np.concatenate((np.linspace(0, 20 * g ** -0.5, 400), np.linspace(20 * g ** -0.5, 1 - R1, 600)[1:]))
        zs = zs[zs < 1]
        vals = np.array([ratio(z) for z in zs])
        E1 = np.trapezoid(vals, zs)
        print(f"  g={g:8.0f}: E_1 sigma = {E1:.5g} = {E1 * g / np.log(g):.4f} log(g)/g   (claim <= 1.5 log(g)/g)")


def part3():
    import mpmath as mp
    mp.mp.dps = 30
    print("(3) Lemma F (conjecture): sup over y0 of s f(s;y0) / g^{1/2}, BESQ^{2-g/4} hitting 1/2")
    for g in [100, 1000, 10000]:
        mu = mp.mpf(g) / 8
        y1 = mp.mpf(1) / 2
        best = 0
        rows = []
        for T in [0.05, 0.2, 1.0, 4.0]:
            y0 = y1 + (mp.mpf(g) / 4 - 2) * T  # E T_{1/2} = T
            F = lambda lam: (y0 / y1) ** (mu / 2) * mp.besselk(mu, mp.sqrt(2 * lam * y0)) / mp.besselk(mu, mp.sqrt(2 * lam * y1))
            sd = 2 * np.sqrt(2) * T / np.sqrt(g)
            ss = [T + k * sd for k in (-1.0, -0.5, 0.0, 0.25, 0.5, 1.0)]
            fs = []
            for s in ss:
                if s <= 0:
                    continue
                val = mp.invertlaplace(F, s, method='talbot')
                fs.append((s, float(val)))
            m = max(s * v for s, v in fs) / np.sqrt(g)
            best = max(best, m)
            rows.append((T, m, max(v for s, v in fs) * sd * np.sqrt(2 * np.pi)))
        for T, m, rel in rows:
            print(f"  g={g:6d} T={T:5.2f}: max_s s f(s)/g^(1/2) = {m:.4f};  max f * sd*sqrt(2pi) = {rel:.3f}")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["1", "2", "3"]
    if "1" in parts:
        part1()
    if "2" in parts:
        part2()
    if "3" in parts:
        part3()
