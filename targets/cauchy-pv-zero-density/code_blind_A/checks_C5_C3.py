# Curated by Paata Ivanisvili
"""Sanity checks (evidence only) for Sections 3, 4, 6 of blind_reconstruction_A.md.

(A) complex example for C5 with n = 2, F = {-1, 1}, P = 1, Q = z^2 - 1:
      s = eps(z) (z^2-1)^(-1/2),  eps = -1 inside the circle |z - 3i| = 1, +1 outside,
      nu = pi^{-1} dbar s = arcsine measure on [-1,1]  +  (1/pi) (jump of s) n/2 H^1 on the circle.
    We compute C(nu) by quadrature at random points and compare C(nu)^2 with P/Q, and C_eps(nu) at points of
    the circle and of (-1,1) for small eps (should tend to 0).
(B) positive example with n = 4, two intervals [-3,-1] and [1,3], P = z^2: density |P/Q|^(1/2)/pi; mass 1; PV = 0.
(C) C3: gradient of the potential of g dx on a segment: one-sided limits are +- pi g n.
"""
import numpy as np

rng = np.random.default_rng(1)


def s0(z):
    """(z^2-1)^(-1/2), branch ~ 1/z, cut [-1,1]"""
    return 1.0 / (np.sqrt(z - 1) * np.sqrt(z + 1))


# (A) ---------------------------------------------------------------
N = 200000
t = (np.arange(N) + 0.5) * np.pi / N
xa = np.cos(t)                      # arcsine measure: equal weights
wa = np.full(N, 1.0 / N)
M = 200000
ph = (np.arange(M) + 0.5) * 2 * np.pi / M
c, R = 3j, 1.0
n_out = np.exp(1j * ph)
zc = c + R * n_out
# dbar s = (1/2) * (s_out - s_in) * n_out dH^1 on the circle; s_out - s_in = 2 s0
wc = (1 / np.pi) * 0.5 * (2 * s0(zc)) * n_out * (2 * np.pi * R / M)
pts = np.concatenate([xa.astype(complex), zc])
wts = np.concatenate([wa.astype(complex), wc])


def C(z, eps=0.0):
    d = z - pts
    m = np.abs(d) > eps
    return np.sum(wts[m] / d[m])


print("(A) complex example, n = 2")
for k in range(5):
    z = complex(rng.uniform(-2, 2), rng.uniform(-1.5, 5))
    v = C(z)
    print(f"   z = {z:.3f}  inside circle: {abs(z-c)<1}   |C(nu)^2 - P/Q| = {abs(v*v - 1/(z*z-1)):.2e}")
for z in [c + np.exp(0.7j), c + np.exp(2.9j), 0.3 + 0j, -0.8 + 0j]:
    print("   PV at", np.round(z, 3), ":", ["%.2e" % abs(C(z, e)) for e in (1e-1, 1e-2, 1e-3)])

# (B) ---------------------------------------------------------------
print("(B) positive example, n = 4, P = z^2, Q = (z^2-1)(z^2-9)")
# u = x^2 maps [1,3] to [1,9]; density |x|/(pi sqrt((x^2-1)(9-x^2))) dx on both intervals = half of arcsine in u
u = 5 + 4 * np.cos(t)
xb = np.sqrt(u)
pts = np.concatenate([xb, -xb]).astype(complex)
wts = np.concatenate([np.full(N, 0.5 / N), np.full(N, 0.5 / N)]).astype(complex)
for z in [0.4 + 0.3j, 2 + 1j, -1 - 2j]:
    v = C(z)
    print(f"   z = {z}   |C(nu)^2 - P/Q| = {abs(v*v - z*z/((z*z-1)*(z*z-9))):.2e}")
for z in [1.5 + 0j, -2.2 + 0j]:
    print("   PV at", z, ":", ["%.2e" % abs(C(z, e)) for e in (1e-1, 1e-2, 1e-3)])

# (C) ---------------------------------------------------------------
print("(C) one-sided gradients: segment direction tau = exp(i a), n = i tau, density g(x)")
a = 0.6
tau = np.exp(1j * a)
n = 1j * tau
L = 400000
tt = (np.arange(L) + 0.5) / L * 2 - 1
g = lambda s: 1 + 0.5 * s
pts = tt * tau
wts = (g(tt) * 2 / L).astype(complex)
x0 = 0.25
r = 1e-3
pv = C(x0 * tau, 1e-3)
for side in (+1, -1):
    grad = np.conj(C(x0 * tau + side * r * n))
    print("   side", side, " gradU - conj(PV) =", np.round(grad - np.conj(pv), 4), "  +-pi g n =", np.round(side * np.pi * g(x0) * n, 4))
