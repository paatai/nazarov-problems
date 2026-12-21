"""(B1), (B2), Lemma 8.1 (lem:binary), Lemma 8.2 (lem:block), Remark 8.3 (rem:block).

Exact:   (B1), (B2) and v_k^{2^h} = -1 (k = 2^h + r) with Fractions for h <= 12;
         Lemma 8.1 equality |omega_k(v_k)|^2 = 4^{sigma_1(k)} and Lemma 8.2 for q <= 8 in Q(sqrt 2),
         DP cross-checked by brute force; canonical pair of V_{2^p}, p <= 3.
Numeric: Lemma 8.1 for k <= 2048 (50 digits at v_k; double precision on a 2^15-point grid of T
         and at random points of the disc), Lemma 8.2 for q <= 400 (40 digits) and q <= 2048
         (double precision, logarithms), Remark 8.3 (|L_{0,q}(v_{q-1})| = I_1(V_q)), canonical pairs.
"""
import math
import random
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

from common import (Q2, sigma1, theta, v_exact_q2, dp_min_sq, brute_min_sq, denominator_sq,
                    d2_pairs)

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")


# ----------------------------------------------------------------------------- (B1), (B2)
ok = True
for h in range(0, 13):
    vals = [theta(k) * 2 ** h for k in range(2 ** h)]
    ok &= all(v.denominator == 1 for v in vals) and sorted(int(v) for v in vals) == list(range(2 ** h))
report("(B1) k -> 2^h theta_k is a bijection of {0..2^h-1}, h <= 12", ok)

ok = True
for h in range(0, 12):
    for r in range(2 ** h):
        ok &= theta(2 ** h + r) == theta(r) + Fr(1, 2 ** (h + 1))
        x = theta(2 ** h + r) * 2 ** h
        ok &= (x - math.floor(x)) == Fr(1, 2)  # v_k^{2^h} = exp(2 pi i 2^h theta_k) = -1
report("(B2) theta_{2^h+r} = theta_r + 2^{-h-1} and v_{2^h+r}^{2^h} = -1, h <= 11", ok)

# ----------------------------------------------------------------------------- Lemma 8.1, exact k < 8
pts8 = [v_exact_q2(k) for k in range(8)]
d8 = d2_pairs(pts8)
ok = True
for k in range(8):
    prod = Q2(1)
    for j in range(k):
        prod = prod * d8(k, j)
    ok &= prod == Q2(4 ** sigma1(k))
report("Lemma 8.1: |omega_k(v_k)|^2 = 4^{sigma_1(k)} exactly in Q(sqrt2), k < 8", ok)

# ----------------------------------------------------------------------------- Lemma 8.1, numeric
mp.mp.dps = 50
K1 = 1024
vk = [mp.expjpi(2 * mp.mpf(theta(k).numerator) / theta(k).denominator) for k in range(K1 + 1)]
worst = mp.mpf(0)
for k in range(K1 + 1):
    s = mp.mpf(0)
    for j in range(k):
        s += mp.log(abs(vk[k] - vk[j]))
    worst = max(worst, abs(s / mp.log(2) - sigma1(k)))
report(f"Lemma 8.1: |omega_k(v_k)| = 2^sigma_1(k), k <= {K1}, 50 digits (max |log2 err| = {mp.nstr(worst, 3)})",
       worst < mp.mpf("1e-40"))

K1 = 2048
M = 2 ** 15
rng = np.random.default_rng(20261220)
phase = rng.random() / M
grid = np.exp(2j * np.pi * (np.arange(M) / M + phase))
inner = np.sqrt(rng.random(20000)) * np.exp(2j * np.pi * rng.random(20000))  # random points of D
zs = np.concatenate([grid, inner])
vk_np = np.exp(2j * np.pi * np.array([float(theta(k)) for k in range(K1 + 1)]))
S = np.zeros(zs.shape)
ok = True
worst_excess = -np.inf
best_attain = []
for k in range(K1 + 1):
    excess = S.max() / math.log(2) - sigma1(k)
    worst_excess = max(worst_excess, excess)
    ok &= excess < 1e-9
    best_attain.append(excess)
    S += np.log(np.abs(zs - vk_np[k]))
report(f"Lemma 8.1: max |omega_k| <= 2^sigma_1(k) on {M} points of T and 20000 random points of D, "
       f"k <= {K1} (max log2 excess {worst_excess:.2e})", ok)

# ----------------------------------------------------------------------------- Lemma 8.2
# exact, q <= 8, several tau (tau^2 rational), DP cross-checked by brute force
ok = True
for q in range(1, 9):
    V = [(Q2(0), Q2(0))] + [v_exact_q2(j) for j in range(q)]
    d2 = d2_pairs(V)
    den = denominator_sq(q, d2, one=Q2(1))
    ok &= den == Q2(1)
    for tau2 in (Fr(1), Fr(9, 25), Fr(1, 9)):
        F = dp_min_sq(q, d2, tau2inv=Q2(1 / tau2), one=Q2(1))
        B, _ = brute_min_sq(q, d2, tau2inv=Q2(1 / tau2), one=Q2(1))
        ok &= F == B == Q2(4 ** sigma1(q - 1) / tau2)
report("Lemma 8.2: I_tau(V_q)^2 = tau^{-2} 4^{sigma_1(q-1)} exactly, q <= 8, tau in {1, 3/5, 1/3} (DP = brute force)", ok)

# 40 digits, q <= 400
mp.mp.dps = 40
ok = True
worst = mp.mpf(0)
Qmax = 400
pts = [mp.mpc(0)] + [mp.expjpi(2 * mp.mpf(theta(j).numerator) / theta(j).denominator) for j in range(Qmax)]
for tau in (mp.mpf(1), mp.mpf("0.6"), mp.mpf("0.3")):
    t2i = 1 / tau ** 2
    # one DP over the longest configuration gives F(s) for every prefix: V_q is the prefix of length q+1
    q = Qmax
    F = [mp.mpf(1)] + [None] * q
    for s in range(1, q + 1):
        best = None
        prod = mp.mpf(1)
        for sp in range(s - 1, -1, -1):
            prod *= abs(pts[s] - pts[sp]) ** 2
            c = F[sp] * prod * t2i
            if best is None or c < best:
                best = c
        F[s] = best
        target = t2i * mp.mpf(4) ** sigma1(s - 1)  # denominator is 1
        err = abs(F[s] / target - 1)
        worst = max(worst, err)
        ok &= err < mp.mpf("1e-30")
report(f"Lemma 8.2: I_tau(V_q) = tau^-1 2^sigma_1(q-1), q <= {Qmax}, tau in (1, 0.6, 0.3), 40 digits "
       f"(max rel err {mp.nstr(worst, 3)})", ok)

# double precision logarithms, q <= 2048, tau = 1
Qmax = 2048
z = np.concatenate([[0], np.exp(2j * np.pi * np.array([float(theta(j)) for j in range(Qmax)]))])
F = np.full(Qmax + 1, np.inf)
F[0] = 0.0
ok = True
worst = 0.0
for s in range(1, Qmax + 1):
    lg = np.log(np.abs(z[s] - z[:s]))           # log|y_s - y_j|, j < s
    suffix = np.cumsum(lg[::-1])[::-1]           # sum_{j = sp}^{s-1}
    F[s] = np.min(F[:s] + suffix)
    err = abs(F[s] / math.log(2) - sigma1(s - 1))
    worst = max(worst, err)
    ok &= err < 1e-8
report(f"Lemma 8.2: log2 I_1(V_q) = sigma_1(q-1), q <= {Qmax}, double precision (max err {worst:.1e})", ok)

# ----------------------------------------------------------------------------- Remark 8.3
mp.mp.dps = 40
ok = True
vpts = [mp.expjpi(2 * mp.mpf(theta(j).numerator) / theta(j).denominator) for j in range(300)]
for q in range(1, 300):
    nodes = [mp.mpc(0)] + vpts[:q - 1]
    x = vpts[q - 1]
    L0 = mp.mpf(1)
    for j in range(1, q):
        L0 *= abs(x - nodes[j]) / abs(nodes[0] - nodes[j])
    ok &= abs(L0 / 2 ** sigma1(q - 1) - 1) < mp.mpf("1e-30")
report("Remark 8.3: |L_{0,q}(v_{q-1})| = 2^sigma_1(q-1) = I_1(V_q) for the nodes 0, v_0..v_{q-2}, q < 300", ok)

# Leja property of 0, v_0, v_1, ... in the closed disc: max_{D}|z omega_k| = |v_k omega_k(v_k)|
# follows from Lemma 8.1 (checked above): |z omega_k(z)| <= |omega_k(z)| <= 2^sigma_1(k) on D.

# canonical pair of V_{2^p}: exact for p <= 3, numeric for 4 <= p <= 12
ok = True
for p in (1, 2, 3):
    q = 2 ** p
    V = [(Q2(0), Q2(0))] + [v_exact_q2(j) for j in range(q)]
    d2 = d2_pairs(V)
    Dst2 = max((d2(0, i) for i in range(1, q + 1)), key=float)
    Dl2 = min((d2(i, j) for i in range(q) for j in range(i + 1, q)), key=float)
    # exact confirmation of max/min
    assert all(d2(0, i) <= Dst2 for i in range(1, q + 1)) and all(Dl2 <= d2(i, j) for i in range(q) for j in range(i + 1, q))
    expect = Q2(1) if p in (1, 2) else Q2(2, -1)  # (2 sin(pi/8))^2 = 2 - sqrt2
    ok &= Dst2 == Q2(1) and Dl2 == expect
    print(f"   p = {p}: D*^2 = {Dst2}, Delta*^2 = {Dl2}")
for p in range(4, 13):
    q = 2 ** p
    V = np.concatenate([[0], np.exp(2j * np.pi * np.array([float(theta(j)) for j in range(q)]))])
    head = V[:q]
    dd = np.abs(head[:, None] - head[None, :])
    dmin = dd[np.triu_indices(q, 1)].min()
    Dst = np.abs(V[1:] - V[0]).max()
    ok &= abs(dmin - 2 * math.sin(math.pi / q)) < 1e-12 and abs(Dst - 1) < 1e-12
report("Remark 8.3: canonical pair of V_{2^p}: D* = 1, Delta* = 1 for p = 1, 2 and 2 sin(pi 2^-p) for p >= 3 "
       "(exact p <= 3, numeric p <= 12)", ok)

print("RESULT check_binary:", "PASS" if ok_all else "FAIL")
