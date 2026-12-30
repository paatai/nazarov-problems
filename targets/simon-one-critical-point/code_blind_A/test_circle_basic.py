# Curated by Paata Ivanisvili
"""Checks for the circle:
(1) local formula = integral of W log|a|^2;
(2) scaling: H(alpha^t) = O(t^{2m+1}) for alpha^t_n = t sum_k zeta_k(tn) e^{-i theta_k n},
    and t^{-(2m+1)} H -> (w0/2pi) sum_k int xi^{2m} log|a(xi; zeta_k)|^2 dxi  (decoupling);
(3) every homogeneous part H_{2j}(alpha^t) is O(t^{2m+1});
(4) control: for unequal multiplicities or non-regular critical sets the power is different."""
import numpy as np
from circle_lib import H, H_integral, weight_coeffs, local_terms, weight

rng = np.random.default_rng(1)
print("(1) local formula versus integral")
for (m, N, th0) in [(1, 1, 0.3), (2, 1, 0.0), (3, 1, 1.1), (4, 1, 0.0), (2, 2, 0.4), (3, 3, 0.2), (2, 4, 0.0)]:
    n = 12
    al = 0.4 * (rng.normal(size=n) + 1j * rng.normal(size=n))
    al = al / np.maximum(1, np.abs(al) / 0.7)
    pad = np.concatenate([al, np.zeros(N * m + 2)])
    print("  m=%d N=%d  local %.12f  integral %.12f" % (m, N, H(pad, m, N, th0), H_integral(al, m, N, th0, 1 << 15)))


def bump(x):
    y = np.zeros_like(x)
    i = np.abs(x) < 1
    y[i] = np.exp(1 - 1 / (1 - x[i] ** 2))
    return y


def zetas(N):
    fs = [lambda x: 1.5 * bump(x / 1.5) * np.exp(1j * 1.3 * x), lambda x: 1.2 * bump((x - 0.3) / 1.2) * (1 + 0.5j * x),
          lambda x: -0.9 * bump((x + 0.4) / 1.1) * np.exp(-2j * x * x)]
    return fs[:N]


def zs_a2(f, xi, L=2.0, steps=4000):
    """|a(xi)|^2 for the system Y' = -[[0, f e^{i xi x}],[conj, 0]] Y, integrated from the right."""
    h = 2 * L / steps
    b = np.zeros_like(xi, dtype=complex)
    a = np.ones_like(xi, dtype=complex)
    xs = L - h * (np.arange(steps) + 0.5)
    vals = f(xs)
    for x, v in zip(xs, vals):
        q = v * np.exp(1j * xi * x)
        r = np.abs(v) * h
        ch, sh = np.cosh(r), (np.sinh(r) / r * h if r > 0 else h)
        b, a = ch * b + sh * q * a, sh * np.conj(q) * b + ch * a
    return np.abs(a) ** 2


print("(2) scaling limit; ratio t^{-(2m+1)} H / limit")
for (m, N, th0) in [(1, 1, 0.0), (2, 1, 0.7), (3, 1, 0.0), (2, 2, 0.4), (3, 2, 0.0), (2, 3, 0.3)]:
    fs = zetas(N)
    xi = np.linspace(-60, 60, 6001)
    w0 = (N ** 2 / 2) ** m
    lim = 0
    for f in fs:
        lim += w0 / (2 * np.pi) * np.trapezoid(xi ** (2 * m) * np.log(zs_a2(f, xi)), xi)
    out = []
    for t in [0.1, 0.05, 0.025]:
        n = np.arange(-int(2 / t) - 2, int(2 / t) + N * m + 3)
        al = sum(t * f(t * n) * np.exp(-1j * (th0 + 2 * np.pi * k / N) * n) for k, f in enumerate(fs))
        out.append(H(al, m, N, th0) / t ** (2 * m + 1) / lim)
    print("  m=%d N=%d limit %.6f ratios" % (m, N, lim), ["%.5f" % o for o in out])

print("(3) homogeneous parts: H_{2j}(alpha^t)/t^{2m+1} by interpolation in the amplitude")
for (m, N, th0) in [(3, 1, 0.0), (2, 2, 0.4), (4, 1, 0.0)]:
    fs = zetas(N)
    for t in [0.08, 0.04, 0.02]:
        n = np.arange(-int(2 / t) - 2, int(2 / t) + N * m + 3)
        al = sum(t * f(t * n) * np.exp(-1j * (th0 + 2 * np.pi * k / N) * n) for k, f in enumerate(fs))
        deg = m + 3
        s = np.sqrt(np.linspace(0.15, 1.0, deg) * 1.0)
        vals = np.array([H(si * al, m, N, th0) for si in s])
        V = np.array([[si ** (2 * j) for j in range(1, deg + 1)] for si in s])
        co = np.linalg.solve(V, vals)
        print("  m=%d N=%d t=%.3f:" % (m, N, t), ["%.4f" % (co[j] / t ** (2 * m + 1)) for j in range(m + 1)])
