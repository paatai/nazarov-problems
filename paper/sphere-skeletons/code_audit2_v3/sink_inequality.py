# Curated by Paata Ivanisvili
# Second paper audit of version 3: tests for Section 8 and for the numerical sentence in Section 13.
# (1) Proposition 8.1: formulas (8.3), (8.4) and the bound (8.5) for random quotients psi = g1/g0.
# (2) Theorem 1.12(c): critical points of V for a spherical cap (all of D, not only the real axis).
# (3) The example of Section 13: injectivity of Phi, area, and the slope (8.8).
import numpy as np

rng = np.random.default_rng(20261222)
NT = 2048                       # angles
gl_x, gl_w = np.polynomial.legendre.leggauss(160)


co_x, co_w = np.polynomial.legendre.leggauss(40)


def polar(rmax, coarse=False):
    x, w, nt = (co_x, co_w, 256) if coarse else (gl_x, gl_w, NT)
    r = 0.5 * rmax * (x + 1)
    th = 2 * np.pi * np.arange(nt) / nt
    R, T = np.meshgrid(r, th, indexing="ij")
    return R * np.exp(1j * T), (0.5 * rmax * w * r)[:, None] * (2 * np.pi / nt)


def rho(g0, g1, z):
    a, b = np.polyval(g0, z), np.polyval(g1, z)
    da, db = np.polyval(np.polyder(g0), z), np.polyval(np.polyder(g1), z)
    return np.abs(a * db - b * da) ** 2 / (np.abs(a) ** 2 + np.abs(b) ** 2) ** 2


def coefficients(g0, g1, r):
    """Taylor coefficients f_n of F = e^H (g0(r.), g1(r.)), |F| = 1 on the unit circle."""
    e = np.exp(2j * np.pi * np.arange(NT) / NT)
    a, b = np.polyval(g0, r * e), np.polyval(g1, r * e)
    u = -0.5 * np.log(np.abs(a) ** 2 + np.abs(b) ** 2)
    c = np.fft.fft(u) / NT
    H = c[0] + 2 * sum(c[n] * e ** n for n in range(1, 400))
    E = np.exp(H)
    f0 = np.fft.fft(E * a) / NT
    f1 = np.fft.fft(E * b) / NT
    return np.stack([f0[:900], f1[:900]], axis=1)


def delta(P):
    return 2 - np.sqrt(1 - 2 * P) - np.sqrt((1 + P) / (1 - P))


def part1(samples=60):
    worst_id, worst_gap, ratio = 0.0, np.inf, 0.0
    done = 0
    while done < samples:
        d = rng.integers(1, 6)
        g0 = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1)
        g1 = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1)
        g0[-1] *= rng.uniform(0.2, 4)
        # largest r with area <= pi/2 (bisection), then a random fraction of it
        lo, hi = 0.05, 0.93
        z, w = polar(hi, True)
        if (rho(g0, g1, z) * w).sum() > np.pi / 2:
            for _ in range(30):
                mid = 0.5 * (lo + hi)
                z, w = polar(mid, True)
                if (rho(g0, g1, z) * w).sum() > np.pi / 2:
                    hi = mid
                else:
                    lo = mid
            r = 0.9995 * lo
        else:
            r = hi
        if done % 3 == 0:
            r *= rng.uniform(0.5, 1)
        z, w = polar(r)
        q = rho(g0, g1, z) * w
        lam = q.sum() / np.pi
        M = ((r / z + z.conj() / r) * q).sum() / np.pi
        f = coefficients(g0, g1, r)
        n = np.arange(len(f))
        nf = (np.abs(f) ** 2).sum(1)
        ip = (f[1:] * f[:-1].conj()).sum(1)            # <f_{n+1}, f_n>
        beta = ip[0] / nf[0]
        err = max(abs(nf.sum() - 1), abs(ip.sum()), abs((n * nf).sum() - lam),
                  abs(2 * (n[1:-1] * ip[1:]).sum() - beta - M))
        P = 1 - nf[0]
        gap = 2 * lam - abs(M) - delta(P)
        worst_id = max(worst_id, err)
        worst_gap = min(worst_gap, gap)
        ratio = max(ratio, abs(M) / (2 * lam))
        done += 1
    print(f"(1) {samples} random psi with int rho <= pi/2: largest error in (8.3), (8.4): {worst_id:.1e};")
    print(f"    min of 2 lambda - |M| - delta(P): {worst_gap:.3e} (must be >= 0);  max |M|/(2 lambda): {ratio:.4f} (< 1)")


def part2():
    print("(2) caps Phi = c zeta: zeros of dV/dzeta in the open disc")
    g = np.linspace(-1, 1, 801)
    X, Y = np.meshgrid(g, g)
    Z = X + 1j * Y
    for c2 in (0.5, 1.0, 2.0, 2.9, 3.1, 4.0, 9.0):
        area = 4 * c2 / (1 + c2)
        # (1+c^2) conj(z) - (1-c^2)|z|^2 + 2 = 0 is equivalent to dV/dzeta = 0
        roots = [x for x in np.roots([c2 - 1, 1 + c2, 2]) if abs(x) < 1 - 1e-9]
        Fz = np.abs((1 + c2) * Z.conj() - (1 - c2) * np.abs(Z) ** 2 + 2)
        inside = np.abs(Z) < 0.995
        print(f"    area {area:.4f} pi: zeros {np.round(roots, 4)};  grid minimum of the equation {Fz[inside].min():.4f}")


def part3():
    num = np.array([0.025, 0.040, 0.112, 0.0])
    den = np.array([-0.070, -0.037, -0.966, 1.0])
    print("(3) example of Section 13")
    print("    |poles|:", np.round(np.abs(np.roots(den)), 5))
    wr = np.polysub(np.polymul(np.polyder(num), den), np.polymul(num, np.polyder(den)))
    print("    |critical points|:", np.round(np.abs(np.roots(wr)), 4))
    # injectivity: the image of the unit circle is a simple curve; Phi has one pole in the disc or none
    t = 2 * np.pi * np.arange(6000) / 6000
    # finer near t = 0
    s = np.sign(t - np.pi) * np.pi * (np.abs(t - np.pi) / np.pi) ** 0.35 + np.pi
    e = np.exp(1j * np.sort(s))
    phi = np.polyval(num, e) / np.polyval(den, e)
    p = np.stack([2 * phi.real, 2 * phi.imag, np.abs(phi) ** 2 - 1], 1) / (1 + np.abs(phi) ** 2)[:, None]
    # argument principle for a few interior values
    zz = 0.999 * np.sqrt(rng.uniform(size=400)) * np.exp(2j * np.pi * rng.uniform(size=400))
    cnt = []
    for w0 in np.polyval(num, zz) / np.polyval(den, zz):
        rts = np.roots(np.polysub(num, w0 * den))
        cnt.append(int((np.abs(rts) < 1).sum()))
    print("    number of preimages in the disc of 400 random values:", sorted(set(cnt)))
    best = None
    for nr, nt in ((400, 4096), (800, 8192)):
        x, w = np.polynomial.legendre.leggauss(nr)
        # substitution r = 1 - (1-u)^3 concentrates nodes near r = 1
        u = 0.5 * (x + 1)
        r = 1 - (1 - u) ** 3
        wr_ = 0.5 * w * 3 * (1 - u) ** 2 * r
        th = 2 * np.pi * np.arange(nt) / nt
        area, M = 0.0, 0.0
        for ri, wi in zip(r, wr_):
            z = ri * np.exp(1j * th)
            q = rho(den, num, z) * wi * 2 * np.pi / nt
            area += q.sum()
            M += ((1 / z + z.conj()) * q).sum()
        print(f"    grid {nr}x{nt}: area = {4 * area / np.pi:.5f} pi,  |int (1/w + conj w) rho| / (2 int rho) = {abs(M) / (2 * area):.6f}")


part1()
part2()
part3()


def part3b():
    """The same example with formula (8.4) at r = 1 (Phi is meromorphic beyond the closed disc)."""
    num = np.array([0.025, 0.040, 0.112, 0.0])
    den = np.array([-0.070, -0.037, -0.966, 1.0])
    for nt in (2 ** 13, 2 ** 15):
        e = np.exp(2j * np.pi * np.arange(nt) / nt)
        a, b = np.polyval(den, e), np.polyval(num, e)
        c = np.fft.fft(-0.5 * np.log(np.abs(a) ** 2 + np.abs(b) ** 2)) / nt
        h = np.zeros(nt, complex)
        h[0], h[1:nt // 2] = c[0], 2 * c[1:nt // 2]
        E = np.exp(np.fft.ifft(h) * nt)
        f = np.stack([np.fft.fft(E * a) / nt, np.fft.fft(E * b) / nt], 1)[:nt // 2]
        n = np.arange(len(f))
        nf = (np.abs(f) ** 2).sum(1)
        ip = (f[1:] * f[:-1].conj()).sum(1)
        lam = (n * nf).sum()
        M = 2 * (n[1:-1] * ip[1:]).sum() - ip[0] / nf[0]
        print(f"    series, {nt} nodes: area = {4 * lam:.7f} pi,  M = {M.real:.7f}{M.imag:+.1e}i,  |M|/(2 lambda) - 1 = {abs(M) / (2 * lam) - 1:.4e},"
              f"  tail {np.abs(f[-200:]).max():.0e}, sum ||f_n||^2 - 1 = {nf.sum() - 1:.0e}")


part3b()
