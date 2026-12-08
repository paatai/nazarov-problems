"""Sanity checks (evidence only) for the explicit weights in constructor_B.md, Theorem 1 and Corollary 4.3.

Theorem 1:  Phi(z) = -(mu/8) (1 + z^M)^2  (alpha = 0).
  (a) Re Phi >= -mu/2 on the comb {cos(2 pi M s) > 0}, Re Phi >= 0 off it;
  (b) sup_{|z|<=1} |Phi'| <= mu M / 2;
  (c) Re Phi <= -mu/32 on |z| <= 2^(-1/M).
Corollary 4.3:  psi = (F_m - 1/(m gamma)) / (2m),  gamma = sin^2(pi l / 2),  m = ceil(6 / l^2),  Psi = Herglotz(psi).
  (d) psi <= 0 for l/2 <= |s| <= 1/2, psi <= 1/2 everywhere;
  (e) sup_{|z|<=1} |Psi'| <= m/6;
  (f) Re Psi >= 1/(12 m) on |z| <= 1/2.
Run: OMP_NUM_THREADS=1 python3 check_weights.py
"""
import math
import numpy as np

ok = True


def report(name, cond, detail):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}: {detail}")


mu = 1.0
for M in (1, 2, 3, 7):
    s = np.linspace(0, 1, 200001)
    z = np.exp(2j * np.pi * s)
    rePhi = np.real(-(mu / 8) * (1 + z**M) ** 2)
    comb = np.cos(2 * np.pi * M * s) > 0
    report(f"(a) M={M}", rePhi[comb].min() >= -mu / 2 - 1e-12 and rePhi[~comb].min() >= -1e-12,
           f"min on comb {rePhi[comb].min():.6f}, min off comb {rePhi[~comb].min():.2e}")
    dPhi = np.abs(-(mu / 4) * (1 + z**M) * M * z ** (M - 1))
    report(f"(b) M={M}", dPhi.max() <= mu * M / 2 + 1e-12, f"sup|Phi'| = {dPhi.max():.6f} vs {mu*M/2}")
    r0 = 2 ** (-1 / M)
    t = np.linspace(0, 1, 20001)
    worst = -np.inf
    for rr in np.linspace(0, r0, 401):
        w = (rr * np.exp(2j * np.pi * t)) ** M
        worst = max(worst, np.real(-(mu / 8) * (1 + w) ** 2).max())
    report(f"(c) M={M}", worst <= -mu / 32 + 1e-12, f"sup Re Phi on |z|<=r0: {worst:.6f} vs {-mu/32:.6f}")

for l in (1.0, 0.5, 0.25, 0.1):
    m = math.ceil(6 / l**2)
    gamma = math.sin(math.pi * l / 2) ** 2
    k = np.arange(1, m)
    ck = (1 - k / m) / m
    c0 = (1 - 1 / (m * gamma)) / (2 * m)
    s = np.linspace(-0.5, 0.5, 100001)
    psi = c0 + np.cos(2 * np.pi * np.outer(s, k)) @ ck if m < 100 else None
    if psi is None:
        Fm = np.where(np.abs(s) < 1e-12, m, np.sin(np.pi * m * s) ** 2 / (m * np.sin(np.pi * s) ** 2 + 1e-300))
        psi = (Fm - 1 / (m * gamma)) / (2 * m)
    off = np.abs(s) >= l / 2
    report(f"(d) l={l}, m={m}", psi[off].max() <= 1e-12 and psi.max() <= 0.5 + 1e-12,
           f"max off I {psi[off].max():.3e}, max {psi.max():.6f}")
    dmax = float(np.sum(k * ck))
    report(f"(e) l={l}, m={m}", dmax <= m / 6 + 1e-12, f"sum k c_k = {dmax:.6f} vs m/6 = {m/6:.6f}")
    t = np.linspace(0, 1, 4001)
    worst = np.inf
    for rr in np.linspace(0, 0.5, 51):
        zz = rr * np.exp(2j * np.pi * t)
        vals = c0 + np.real(np.polyval(np.concatenate((ck[::-1], [0.0])), zz))
        worst = min(worst, vals.min())
    report(f"(f) l={l}, m={m}", worst >= 1 / (12 * m) - 1e-12, f"min Re Psi on |z|<=1/2: {worst:.3e} vs {1/(12*m):.3e}")

print("ALL PASS" if ok else "SOME CHECK FAILED")
