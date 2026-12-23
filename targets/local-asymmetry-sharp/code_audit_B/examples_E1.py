# Curated by Paata Ivanisvili
# Evidence only (not used in any proof): Theorem E1 on explicit quasiregular maps.
#
#   w = M(x0 + N psi(z)) - M(x0),  M(s) = exp(e^s) 1_Pi(s) + m(s),   Pi = {Re s > 0, |Im s| < pi},
#
# M is the classical entire function that is bounded outside the half-strip Pi (m is a Cauchy integral over the
# boundary of Pi, on whose horizontal sides exp(e^s) = exp(-e^x)); psi is a K-quasiconformal map of the plane:
#   affA : (x,y) -> (x, K y)          affB : (x,y) -> (K x, y)
#   radA : z -> z |z|^(1/K-1)         radB : z -> z |z|^(K-1)
#   beads: radial stretchings z -> c + s (z-c)/s |(z-c)/s|^(1/K-1) in m0 disjoint discs of radius s centred on the
#          positive axis, identity elsewhere (it pinches the strip at many places)
#   beadsB: the same with exponent K-1 instead of 1/K-1.
# Output: area{|z|<1/4, u>0}, L = log(3+beta), area*L, K*area*L, and L^(-K) (the order that the area distortion
# theorem alone would give).
import numpy as np

rng = np.random.default_rng(20261221)
X0 = 1.0


def m_part(s, nx=60, ny=80):
    """Cauchy integral (1/2 pi i) int exp(e^t)/(t-s) dt over the boundary of Pi, clockwise.
    (nx, ny) nodes; near the boundary of Pi more nodes are needed for accuracy (used in the checks only; for the signs in run()
    the values there are far below M(x0), so the default is enough)."""
    s = np.asarray(s, dtype=complex)
    xs, wx = np.polynomial.legendre.leggauss(nx)
    x = 2.0 * (xs + 1.0)          # [0,4]; exp(-e^4) ~ 1e-24
    wx = 2.0 * wx
    ys, wy = np.polynomial.legendre.leggauss(ny)
    y = np.pi * ys
    wy = np.pi * wy
    out = np.zeros(s.shape, dtype=complex)
    # clockwise: from +inf - i pi to -i pi, up to +i pi, to +inf + i pi
    for xi, wi in zip(x, wx):
        g = np.exp(-np.exp(xi))
        out += -wi * g / (xi - 1j * np.pi - s)
        out += wi * g / (xi + 1j * np.pi - s)
    for yi, wi in zip(y, wy):
        out += 1j * wi * np.exp(np.exp(1j * yi)) / (1j * yi - s)
    return out / (2j * np.pi)


def entire_check():
    """M is entire: compare M just left and right of the left side of Pi and across the top side."""
    eps = 0.35
    a = m_part(np.array([-eps + 0.7j, 1.0 + 1j * (np.pi + eps)]))
    # mean value property of M at a point near the contour, circle radius 1.2 (nodes avoid the contour)
    out = []
    for c in (0.0 + 0.4j, 1.3 + 1j * np.pi, 2.0 + 0.3j):
        th = (np.arange(1000) + 0.5) * 2 * np.pi / 1000
        s = c + 1.2 * np.exp(1j * th)
        inside = (s.real > 0) & (np.abs(s.imag) < np.pi)
        v = m_part(s, 1500, 3000) + np.where(inside, np.exp(np.exp(np.where(inside, s, 0))), 0)
        d1 = np.mean(v * np.exp(1j * th))       # Fourier coefficient of index -1: 0 for an analytic function
        out.append(abs(d1) / np.max(np.abs(v)))
    return a, out


def signs(s, M0):
    """sign of Re M(s) - M0, without overflow."""
    inside = (s.real > 0) & (np.abs(s.imag) < np.pi)
    res = -np.ones(s.shape)
    ex = np.exp(np.clip(s.real, None, 700.0))
    e_re = ex * np.cos(s.imag)
    e_im = ex * np.sin(s.imag)
    big = inside & (e_re > 40)
    res[big] = np.sign(np.cos(e_im[big]))
    small = inside & ~big & (e_re > -2)
    if small.any():
        val = np.exp(e_re[small]) * np.cos(e_im[small]) + m_part(s[small]).real - M0
        res[small] = np.sign(val)
    return res


def psi_inv(name, K, zeta, beads):
    """inverse map and its Jacobian at zeta."""
    if name == "id":
        return zeta, np.ones(zeta.shape)
    if name == "affA":
        return zeta.real + 1j * zeta.imag / K, np.full(zeta.shape, 1.0 / K)
    if name == "affB":
        return zeta.real / K + 1j * zeta.imag, np.full(zeta.shape, 1.0 / K)
    if name in ("radA", "radB"):
        q = K if name == "radA" else 1.0 / K     # inverse is z|z|^(q-1), Jacobian q |z|^(2q-2)
        r = np.abs(zeta)
        return zeta * r ** (q - 1), q * r ** (2 * q - 2)
    if name in ("beads", "beadsB"):
        q = K if name == "beads" else 1.0 / K
        z = zeta.copy()
        jac = np.ones(zeta.shape)
        cs, s = beads
        for c in cs:
            d = (zeta - c) / s
            r = np.abs(d)
            idx = r < 1
            z[idx] = c + s * d[idx] * r[idx] ** (q - 1)
            jac[idx] = q * r[idx] ** (2 * q - 2)
        return z, jac
    raise ValueError(name)


def psi_fwd(name, K, z, beads):
    if name == "radB":
        return z * np.abs(z) ** (K - 1)
    cs, s = beads
    w = z.copy()
    for c in cs:
        d = (z - c) / s
        r = np.abs(d)
        idx = (r < 1) & (r > 0)
        w[idx] = c + s * d[idx] * r[idx] ** (K - 1)
    return w


def psi_abs_max(name, K, rad):
    """max of Re psi over |z| <= rad (it is attained on the positive axis for all maps used here)."""
    if name in ("id", "affA", "beads", "beadsB"):
        return rad
    if name == "affB":
        return K * rad
    if name == "radA":
        return rad ** (1.0 / K)
    if name == "radB":
        return rad ** K
    raise ValueError(name)


def run(name, K, N, M0, n=300_000):
    m0 = max(2, int(N // 6))
    s = 0.25 / (2 * m0)
    cs = [(2 * j + 1) * s for j in range(m0)]
    lg = lambda R: np.exp(X0 + N * psi_abs_max(name, K, R))
    if name in ("radB", "beadsB"):
        # psi^{-1} has an unbounded Jacobian here: sample z uniformly in |z| < 1/4 instead
        nn = 3 * n
        z = 0.25 * np.sqrt(rng.random(nn)) * np.exp(2j * np.pi * rng.random(nn))
        if name == "radB" and N * 0.25 ** K < 0.05:
            pos = (z.real > 0)                    # u is a small perturbation of a linear function of psi(z): half of the disc
        else:
            pos = signs(X0 + N * psi_fwd(name, K, z, (cs, s)), M0) > 0
        area = pos.mean() * np.pi / 16
        err = pos.std() / np.sqrt(nn) * np.pi / 16
        if name == "radB":
            Mr = lambda R: np.exp(np.exp(X0 + N * R ** K)) + m_part(np.array([X0 + N * R ** K + 0j])).real[0] - M0
            big = X0 + N * 0.75 ** K > 5
            beta = (lg(0.75) if big else np.log(Mr(0.75))) - (lg(0.125) if X0 + N * 0.125 ** K > 5 else np.log(Mr(0.125)))
        else:
            beta = lg(0.75) - lg(0.125)
        L = np.log(3 + beta)
        return area, err, L
    # {u>0} is contained in {zeta: x0 + N zeta in Pi}; sample zeta there with weight the Jacobian of psi^{-1}
    xmax = psi_abs_max(name, K, 0.25)
    xmin = -X0 / N
    ymax = np.pi / N
    x = xmin + (xmax - xmin) * rng.random(n)
    y = -ymax + 2 * ymax * rng.random(n)
    zeta = x + 1j * y
    z, jac = psi_inv(name, K, zeta, (cs, s))
    ok = np.abs(z) < 0.25
    sg = signs(X0 + N * zeta, M0)
    vals = jac * ok * (sg > 0)
    vol = (xmax - xmin) * 2 * ymax
    area = vals.mean() * vol
    err = vals.std() / np.sqrt(n) * vol
    # growth: log sup|u| over |z|<R is e^{x0 + N max Re psi} up to O(1)
    beta = lg(0.75) - lg(0.125)
    L = np.log(3 + beta)
    return area, err, L


if __name__ == "__main__":
    a, chk = entire_check()
    M0 = float((np.exp(np.exp(X0)) + m_part(np.array([X0 + 0j])).real)[0])
    # bound of M outside Pi on a sample
    t = np.concatenate([-0.02 + 1j * np.linspace(-3.3, 3.3, 200), np.linspace(0, 5, 200) + 1j * 3.17])
    print("analyticity test (coefficient of index -1, relative):", ["%.1e" % c for c in chk])
    print("M(x0) = %.3f, max |M| on a sample just outside Pi = %.3f" % (M0, np.max(np.abs(m_part(t, 1500, 3000)))))
    print("%7s %5s %5s %11s %9s %8s %8s %9s %11s" % ("map", "K", "N", "area", "mc.err", "L", "area*L", "K*area*L", "L^(-K)"))
    for name in ("id", "affA", "affB", "radA", "radB", "beads", "beadsB"):
        for K in ((1,) if name == "id" else (2, 4, 8, 16)):
            for N in (12, 24, 48, 96):
                if name == "affB" and K * N > 400:
                    continue
                A, e, L = run(name, float(K), N, M0)
                print("%7s %5d %5d %11.4e %9.1e %8.2f %8.3f %9.3f %11.2e" % (name, K, N, A, e, L, A * L, K * A * L, L ** (-K)))
