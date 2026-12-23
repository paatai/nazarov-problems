"""Curated by Paata Ivanisvili

Audit checks of the law (1.1)  dbar(t u e^{tC}) + d(e^{tC}) = t gamma(t) dbar(e^{tC})   (evidence only).
 1. Length on a line of any direction and density: both sides tested against smooth functions by area quadrature, complex t, also beyond the first pole.
 2. The same function t gamma(t) from point masses on a line, through the dual numbers k = 1/z + j conj(z)/z^2 (Section 4 of the audited file).
 3. Local form on smooth arcs: chi(x,t) = t u_pv(x) + e^{-2ia}(s cot s - 1), s = pi theta e^{-ia} t; exact non-flat candidates (circles |z| = x^i; three
    lines at 60 degrees; area measure of a disc).
 4. Closed curves that cross the support: coefficients of t^1, t^2, t^3 of int lambda_t for the circles |z| = x^i.
 5. w_s = G lambda_s - (z^k/k) lambda_{s+N} is closed off the support for arbitrary N and arbitrary constants gamma(s), gamma(s+N).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(11)
K = lambda w: np.conj(w) / w ** 2


def scot(s): return s * np.cos(s) / np.sin(s) - 1


def part1():
    gx, gw = leggauss(120)
    worst = 0.0
    for _ in range(40):
        D, al = rng.uniform(0.3, 2), rng.uniform(0, np.pi)
        t = complex(*rng.uniform(-1, 1, 2)) * rng.uniform(0.2, 2.5) / D
        p, b1, b2 = [complex(*rng.normal(size=2)) * 0.4 for _ in range(3)]
        A = B = 0
        for sgn in (1, -1):
            x = 7 * gx; y = sgn * 3.5 * (gx + 1)
            X, Y = np.meshgrid(x, y); W = np.outer(3.5 * gw, 7 * gw)
            z = np.exp(1j * al) * (X + 1j * Y); q = z - p
            g = np.exp(-abs(q) ** 2); pol = 1 + b1 * q + b2 * np.conj(q)
            dphi, dbphi = g * (b1 - np.conj(q) * pol), g * (b2 - q * pol)
            C, u = -sgn * 1j * np.pi * D * np.exp(-1j * al), -sgn * 1j * np.pi * D * np.exp(-3j * al)
            E = np.exp(t * C)
            A -= np.sum(W * E * dbphi); B -= np.sum(W * (t * u * E * dbphi + E * dphi))
        s = np.pi * D * np.exp(-1j * al) * t
        worst = max(worst, abs(B - np.exp(-2j * al) * scot(s) * A) / (abs(A) + abs(B)))
    print(f"1. line, area quadrature, 40 random (D, angle, t, test function), |t| up to 2.5 sqrt2/D (first pole at 1/D): relative error {worst:.1e}")


def ps_mul(a, b, M):
    c = np.zeros_like(a)
    for i in range(M + 1):
        for l in range(M + 1 - i): c[..., i + l] += a[..., i] * b[..., l]
    return c


def ps_exp(a, M):
    e = np.zeros_like(a); e[..., 0] = 1
    for n in range(1, M + 1):
        for k in range(1, n + 1): e[..., n] += k * a[..., k] * e[..., n - k] / n
    return e


def ps_log(e, M):
    a = np.zeros_like(e)
    for n in range(1, M + 1):
        a[..., n] = e[..., n] - sum(k * a[..., k] * e[..., n - k] for k in range(1, n)) / n
    return a


def part2():
    M = 8
    D, al = 0.7, 0.9
    n = np.arange(1, 400001); n = np.concatenate([n, -n]).astype(float)
    a = 0.01; w = a * n * np.exp(1j * al); m = D * a
    chi = np.zeros(M + 1, complex)
    for r in range(1, M + 1): chi[r] = (-1) ** (r - 1) * np.sum(m ** r * (1 / w) ** (r - 1) * K(w))       # j-part of (m k)^r / r
    ser = np.zeros(M + 1, complex)                                 # Taylor coefficients of e^{-2ia}(s cot s - 1)
    from math import factorial
    bern = {2: 1 / 6, 4: -1 / 30, 6: 1 / 42, 8: -1 / 30}
    for r in (2, 4, 6, 8): ser[r] = np.exp(-2j * al) * (-1) ** (r // 2) * 2 ** r * bern[r] / factorial(r) * (np.pi * D * np.exp(-1j * al)) ** r
    print("2. point masses on a line, coefficients of t^2,...,t^8 of the j-part: max relative error %.1e; odd coefficients at most %.1e"
          % (max(abs(chi[r] - ser[r]) / abs(ser[r]) for r in (2, 4, 6, 8)), max(abs(chi[r]) for r in (1, 3, 5, 7))))


X0 = (3 - 5 ** 0.5) / 2
RAD = X0 ** np.arange(-60, 61)                                     # radii; masses 2 pi r (density 1)


def ring_fields(z):
    """C and u of sum over i in Z of length on |z| = x^i; circles outside z contribute 0 to both (C up to a constant)"""
    r = abs(z)[..., None]; m = 2 * np.pi * RAD * (RAD < r)
    return np.sum(m, -1) / z, np.sum(m * (r ** 2 - 2 * RAD ** 2), -1) / z ** 3


def part3():
    t = 0.21 + 0.13j
    print("3. circles |z| = x^i:")
    vals = []
    for ang in (0, 0.3, 0.8):
        z = np.exp(1j * ang); e = 1e-9
        Cp, up = ring_fields(np.array([z * (1 + e)])); Cm, um = ring_fields(np.array([z * (1 - e)]))
        n = z / abs(z); a = ang + np.pi / 2; s = np.pi * np.exp(-1j * a) * t
        E = lambda C: np.exp(t * C)
        direct = np.conj(n) ** 2 + t * (up * E(Cp) - um * E(Cm)) / (E(Cp) - E(Cm))
        local = t * (up + um) / 2 + np.exp(-2j * a) * scot(s)
        vals.append(direct[0])
        print(f"   point e^{{i{ang}}}: u_pv = {abs((up + um) / 2)[0]:.1e}, chi(x,t) from the jumps {direct[0]:.6f}, from the local formula {local[0]:.6f}")
    print(f"   chi(x,t) is not constant (spread {np.ptp(np.abs(np.array(vals) - vals[0])):.3f}): the law holds at order t^2 and fails at order t^3")
    print("   three lines at 60 degrees: order-3 numbers e^{-4ia} =", np.round(np.exp(-4j * np.arange(3) * np.pi / 3), 3), ": not constant")
    # area measure of the unit disc: C = pi conj z, u = 0 inside; C = pi/z, u = pi(|z|^2-1)/z^3 outside
    gx, gw = leggauss(200); th = np.arange(400) * 2 * np.pi / 400
    worst = 0
    for _ in range(10):
        t = complex(*rng.normal(size=2)); p, b1, b2 = [complex(*rng.normal(size=2)) * 0.5 for _ in range(3)]
        A = B = 0
        for lo, hi in ((0, 1), (1, 8)):
            r = lo + (hi - lo) * (gx + 1) / 2; W = (np.outer(gw * (hi - lo) / 2 * r, np.full(400, 2 * np.pi / 400)))
            z = np.outer(r, np.exp(1j * th)); q = z - p; g = np.exp(-abs(q) ** 2); pol = 1 + b1 * q + b2 * np.conj(q)
            dphi, dbphi = g * (b1 - np.conj(q) * pol), g * (b2 - q * pol)
            C, u = (np.pi * np.conj(z), 0 * z) if hi == 1 else (np.pi / z, np.pi * (abs(z) ** 2 - 1) / z ** 3)
            E = np.exp(t * C); A -= np.sum(W * E * dbphi); B -= np.sum(W * (t * u * E * dbphi + E * dphi))
        worst = max(worst, abs(B) / abs(A))
    print(f"   area measure of a disc (not AD-regular): |left side| / |dbar e^(tC)| = {worst:.1e}, so all orders hold with gamma = 0")


def part4():
    # a closed curve that crosses the circles: ellipse-like curve about a point off the centre
    k = 2000; gx, gw = leggauss(24)
    f = lambda a: 0.55 + 0.9 * np.cos(a) + 0.35j + 0.8j * np.sin(a) * (1 + 0.3 * np.cos(a))
    df = lambda a: -0.9 * np.sin(a) + 0.8j * (np.cos(a) * (1 + 0.3 * np.cos(a)) - 0.3 * np.sin(a) ** 2)
    a = np.linspace(0, 2 * np.pi, 200001); rr = np.log(abs(f(a))) / np.log(X0)
    cuts = [0.0, 2 * np.pi]
    for i in np.nonzero(np.floor(rr[1:]) != np.floor(rr[:-1]))[0]:
        lo, hi, lev = a[i], a[i + 1], max(np.floor(rr[i]), np.floor(rr[i + 1]))
        for _ in range(60):
            mid = (lo + hi) / 2
            if (np.log(abs(f(mid))) / np.log(X0) - lev) * (rr[i] - lev) > 0: lo = mid
            else: hi = mid
        cuts.append(lo)
    cuts = np.unique(np.concatenate([np.array(cuts), np.linspace(0, 2 * np.pi, k)]))
    I = np.zeros(4, complex)
    for lo, hi in zip(cuts, cuts[1:]):
        s = (lo + hi) / 2 + (hi - lo) / 2 * gx; w = (hi - lo) / 2 * gw; z = f(s); dz = df(s) * w; C, u = ring_fields(z)
        I[1] += np.sum(C * np.conj(dz) - u * dz); I[2] += np.sum(C ** 2 / 2 * np.conj(dz) - u * C * dz)
        I[3] += np.sum(C ** 3 / 6 * np.conj(dz) - u * C ** 2 / 2 * dz)
    print(f"4. closed curve crossing the circles {len(cuts) - k} times: coefficients of t, t^2, t^3 of the period: {abs(I[1]):.1e}, {abs(I[2]):.1e}, {abs(I[3]):.3f} (third one: h not constant)")


def part5():
    P = np.array([0.3 + 0.2j, -0.5 + 0.1j, 0.1 - 0.6j, 0.9 + 0.8j]); m = np.array([0.4, 0.3, 0.5, 0.2])
    C = lambda z: np.sum(m / (z[..., None] - P), -1); u = lambda z: np.sum(m * K(z[..., None] - P), -1)
    worst = 0; gx, gw = leggauss(60)
    for _ in range(20):
        N, s = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); g1, g2 = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); k = int(rng.integers(1, 5))
        c0, R = 1.9 - 0.4j, 0.7                                     # a disc without point masses
        n = 400; th = np.arange(n) * 2 * np.pi / n; z = c0 + R * np.exp(1j * th)
        G = np.array([np.sum(gw / 2 * (zz - c0) * (c0 + (zz - c0) * (gx + 1) / 2) ** (k - 1) * np.exp(N * C(c0 + (zz - c0) * (gx + 1) / 2))) for zz in z])
        dz = 1j * R * np.exp(1j * th) * 2 * np.pi / n; dzb = np.conj(dz)
        lam = lambda t, g: np.exp(t * C(z)) * dzb - t * (u(z) - g) * np.exp(t * C(z)) * dz
        a, b = G * lam(s, g1), z ** k / k * lam(s + N, g2)
        worst = max(worst, abs(np.sum(a - b)) / np.sum(abs(a) + abs(b)))
    print(f"5. period of w_s over a circle off the support, 20 random (N, s, k, constants): relative size {worst:.1e}")


if __name__ == "__main__":
    part1(); part2(); part3(); part4(); part5()
