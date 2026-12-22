# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  (a) Corollary 2: mu(p)/|p-2k| near p = 2, 4 against Gamma(2k) R(2k)/2, R(2k) computed directly from F_{2k}.
(b) The right-hand side of (4.6) of the deposit of H. Wu for the Gamma density, int gamma_p(t) e^{-2 u_0(t)} dt (u_0 as in large_p.py), times 3^p: it tends to 1/4,
while 3^p (R - lambda) tends to 3/16."""
import numpy as np
from math import lgamma, log, sqrt
from flint import arb
from bessel_remez import Approx
from large_p import g, wg

for k in (1, 2):
    P = Approx(arb(2 * k), 34); R0 = P.run()
    lim = arb(2 * k).gamma() * R0 / 2
    for e in ("0.01", "-0.01", "0.0001", "-0.0001"):
        p = (arb(2 * k) + arb(e)).mid(); A = Approx(p, 34); R = A.run()
        mu = R * p.gamma() * abs((arb.pi() * p / 2).sin()) / arb.pi()
        print(f"p={2*k}{'+' if e[0] != '-' else ''}{e}: mu/|p-2k| = {float(mu / abs(p - 2 * k)):.10f}, limit Gamma(2k)R(2k)/2 = {float(lim):.10f}", flush=True)
for p in (80., 160., 320., 640., 1280.):
    a, b = max(p - 13 * sqrt(p), p * 0.02), p + 16 * sqrt(p) + 20
    t = (a + b) / 2 + (b - a) / 2 * g; wt = (b - a) / 2 * wg
    W = np.exp(p * np.log(t) - t - lgamma(p + 1)); C = 1 / (t[:, None] + t[None, :]); tau = W / (t + p)
    for _ in range(300):
        tau = W * (C @ (wt * tau)); tau /= np.sum(wt * tau)
    x = t / 3
    hx = (1 / (x[:, None] + t[None, :])) @ (wt * tau); Hx = np.array([np.sum((wt * tau / (t - y))[t > 1.5 * y]) for y in x])
    print(f"p={p:.0f}: 3^p int gamma_p e^(-2u_0) = {np.sum(wt * np.exp((p - 1) * np.log(t) - t - lgamma(p)) * (hx / Hx) ** 2):.6f}", flush=True)
