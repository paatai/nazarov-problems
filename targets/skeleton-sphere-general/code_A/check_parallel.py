# Curated by Paata Ivanisvili
# Floating-point check (evidence only) of the weighted configurations of Section 7:
# weights 1 at the four zeros of p(z) = 1 - 2 nu z^2 + kappa z^4 and weight w = n-4 at infinity.
# For each parameter set: all critical points of V, their types, and the end points of all separatrices.
# usage: python3 check_parallel.py
import numpy as np
from scipy.integrate import solve_ivp


def setup(n, k0, eps, eta):
    nu, kap = n / 4 - eta, k0 + 1j * eps
    u = np.roots([kap, -2 * nu, 1])
    if abs(u[0] - u[1]) == 0:
        raise ValueError
    u = sorted(u, key=lambda t: -np.angle(t))          # u[0] in the upper half-plane
    Z = [np.sqrt(u[0]), -np.sqrt(u[0]), np.sqrt(u[1]), -np.sqrt(u[1])]
    return nu, kap, np.array(Z)


def grad(z, nu, kap, n):
    """gradient of V as a complex number (Euclidean metric of the chart)"""
    p, dp = 1 - 2 * nu * z**2 + kap * z**4, -4 * nu * z + 4 * kap * z**3
    return np.conj(dp / p) - n * z / (1 + abs(z) ** 2)


def newton(z, nu, kap, n):
    """zeros of G(z) = p'/p - n conj(z)/(1+|z|^2) from an array of starting points"""
    for _ in range(80):
        p, d1, d2 = 1 - 2 * nu * z**2 + kap * z**4, -4 * nu * z + 4 * kap * z**3, -4 * nu + 12 * kap * z**2
        r = 1 + abs(z) ** 2
        G = d1 / p - n * np.conj(z) / r
        a, b = d2 / p - (d1 / p) ** 2 + n * np.conj(z) ** 2 / r**2, -n / r**2          # G_z, G_zbar
        det = abs(a) ** 2 - abs(b) ** 2
        dz = (np.conj(a) * G - b * np.conj(G)) / det
        s = np.minimum(1, 0.2 / (abs(dz) + 1e-300))
        z = z - s * dz
    return z[(abs(G) < 1e-10) & np.isfinite(z)]


def critical(nu, kap, n):
    x = np.linspace(-4, 4, 121)
    X, Y = np.meshgrid(x, x)
    s = np.concatenate([(X + 1j * Y).ravel(), 0.1 * (X + 1j * Y).ravel(), 0.01 * (X + 1j * Y).ravel()]) + 1e-4j + 3e-5
    with np.errstate(all='ignore'):
        z = newton(s, nu, kap, n)
    out = []
    for t in z:
        if all(abs(t - o) > 1e-7 for o in out):
            out.append(t)
    res = []
    for t in out:
        p, d1, d2 = 1 - 2 * nu * t**2 + kap * t**4, -4 * nu * t + 4 * kap * t**3, -4 * nu + 12 * kap * t**2
        a = d2 / p - (d1 / p) ** 2 + n * np.conj(t) ** 2 / (1 + abs(t) ** 2) ** 2
        b = n / (1 + abs(t) ** 2) ** 2
        # V(t+h) - V(t) = (1/2) Re(a h^2) - (b/2)|h|^2 + ...
        up = np.exp(-0.5j * np.angle(a))
        res.append((t, 'saddle' if abs(a) > b else 'max', up))
    return res


def follow(z0, sign, nu, kap, n, Z, maxima):
    """sign=-1: descending, ends at a zero, at infinity (n>4); sign=+1: ascending, ends at a maximum"""
    def rhs(t, y):
        z = y[0] + 1j * y[1]
        g = sign * grad(z, nu, kap, n)
        g = g / (abs(g) / (1 + abs(z) ** 2) + 1e-14)      # unit speed on the sphere
        return [g.real, g.imag]
    targets = list(Z) if sign < 0 else list(maxima)
    y, T = np.array([z0.real, z0.imag]), 0
    for _ in range(4000):
        z = y[0] + 1j * y[1]
        d = [abs(z - c) for c in targets]
        if min(d) < (1e-3 if sign < 0 else 2e-4):
            return int(np.argmin(d))
        if abs(z) > 300:
            return 'inf'
        h = 0.25 * min(min(d) / (1 + abs(z) ** 2), 0.05) + 1e-5
        y = solve_ivp(rhs, (0, h), y, rtol=1e-10, atol=1e-13, method='DOP853').y[:, -1]
    return None


def main():
    cases = [(4, 3, 0.5, 3e-4), (4.25, 4, 1.0, 5e-4), (4.5, 4, 1.0, 5e-4), (4.6, 4, 1.0, 5e-4), (5, 4, 1.0, 5e-4),
             (5.5, 5, 1.5, 5e-4), (6, 6, 1.5, 5e-4), (7, 9, 2.0, 5e-4)]
    for n, k0, eps, eta in cases:
        nu, kap, Z = setup(n, k0, eps, eta)
        C = critical(nu, kap, n)
        mx = [c[0] for c in C if c[1] == 'max']
        sd = [c for c in C if c[1] == 'saddle']
        S, M = len(sd), len(mx) + (1 if n == 4 else 0)
        print('n=%g kappa=%g%+gi eta=%g  zeros z0,-z0,z1,-z1 = %s' % (n, k0, eps, eta, np.round(Z, 4)))
        print('  finite maxima', np.round(mx, 4), ' M=%d S=%d  S-M=%d (expected %d)' % (M, S, S - M, 2 if n == 4 else 3))
        for t, _, up in sd:
            e = 1e-4 if abs(t) < 0.2 else 1e-3
            dn = [follow(t + s * e * 1j * up, -1, nu, kap, n, Z, mx) for s in (1, -1)]
            asc = [follow(t + s * e * up, 1, nu, kap, n, Z, mx) for s in (1, -1)]
            print('  saddle %8.4f%+8.4fi  descending ends: %s  ascending: %s' % (t.real, t.imag, dn, asc))


if __name__ == '__main__':
    main()
