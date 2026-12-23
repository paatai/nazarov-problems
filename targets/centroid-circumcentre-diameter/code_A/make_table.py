# Curated by Paata Ivanisvili
"""Certified upper bounds (ball arithmetic) for the planar maximum M(kappa; sin th, cos th) at the nodes kappa_j=(j-600)/1000, 0<=j<=3600,
th_i=i degrees, 0<=i<=90, and for the mass m(kappa)=int_{D(kappa)} r ds dr; the slope inequality (S).  Output: table.bin (doubles, row by row), table_log.txt.

(1) enclosure of c_3;  (2) M(kappa_j;th_i)<=U_ij for all nodes except (0,0), where U=c_3 is Theorem D (|c_mu(Q)|<=c_3 for Q in D(0));
(3) (S): M(kappa; sin th, cos th) <= c_3+0.7 kappa for 0<=kappa<=0.15 and all th."""
import sys, time
import numpy as np
from flint import arb, ctx
from planar import ends, Vfan, slope_minus, is_bound
NK, K0, HK = 3601, 600, 1000
t0 = time.time(); log = open("table_log.txt", "w")


def say(*a):
    print(*a, flush=True); print(*a, file=log, flush=True)


say("Curated by Paata Ivanisvili")
zero = arb(0)
V0 = lambda g: Vfan(g, zero, zero, *ends(g, zero, zero))
lo, hi = arb("0.597082517"), arb("0.597082518")
assert V0(lo) > 0 and V0(hi) < 0
C3 = lo.union(hi)
say("c_3 in [0.597082517, 0.597082518]")
deg = arb.pi() / 180


def Vf(g, kap, th):
    """floating point version of sup_Q (vectorised), used only to guess U"""
    R = np.sqrt(1 + kap * kap); ve, ta = np.sin(th), np.cos(th)
    xL = ((4 * g + ve) / 3 - kap * ta) / R; xR = ((4 * g - ve) / 3 - kap * ta) / R
    pm = np.arccos(-kap / R); fR = np.minimum(th + np.arccos(np.clip(xR, -1, 1)), pm); fL = np.maximum(th - np.arccos(np.clip(xL, -1, 1)), -pm)

    def F(f):
        s, c = np.sin(f), np.cos(f); s2 = s * s; s3 = s2 * s
        return (ve * R * R / 2 * (kap * (-c + c ** 3 / 3) + R * s2 * s2 / 4) + ta * R * (kap * kap * (f - s * c) / 2 + 2 * kap * R * s3 / 3 + R * R * (f / 8 - np.sin(4 * f) / 32))
                - g * R * (kap * (f - s * c) / 2 + R * s3 / 3)) * R

    def ch(x0, f, sg):
        d = R * np.sin(f) - x0; r = kap + R * np.cos(f)
        return sg * r * r * (ve / 2 * (x0 * x0 / 2 + 2 * x0 * d / 3 + d * d / 4) + ta * r * (x0 / 3 + d / 4) - g * (x0 / 2 + d / 3))
    return np.where(xL >= 1, -1.0, ch(1.0, fR, 1) + F(fR) - F(fL) + ch(-1.0, fL, -1))


kaps = (np.arange(NK) - K0) / HK
U = np.zeros((91, NK)); bad = 0
for i in range(91):
    th = np.radians(i); a = np.zeros(NK) + 0.05; b = np.full(NK, 1.0) + 2 * np.abs(kaps) + 0.5
    for _ in range(45):
        m = (a + b) / 2; pos = Vf(m, kaps, th) > 0; a = np.where(pos, m, a); b = np.where(pos, b, m)
    U[i] = b + 1e-7
    tha = deg * i
    for j in range(NK):
        if i == 0 and j == K0: U[i, j] = 0.597082518; continue
        k = arb(j - K0) / HK; ok = False
        for inc in (0, 1e-6, 1e-5, 1e-4, 1e-3):
            if is_bound(arb(float(U[i, j] + inc)), k, tha): U[i, j] += inc; ok = True; break
        if not ok: bad += 1; U[i, j] = 9.0
say("nodes: %d, not certified: %d, time %.0f s" % (91 * NK, bad, time.time() - t0))
# mass of D(kappa) (upper bounds)
ms = np.zeros(NK)
for j in range(NK):
    k = arb(j - K0) / HK; R = (1 + k * k).sqrt(); pm = (-k / R).acos()
    m = -(Vfan(arb(2), k, zero, -pm, pm) - Vfan(arb(1), k, zero, -pm, pm)); ms[j] = float(m.mid()) + float(m.rad()) + 1e-12
say("mass at kappa=0: %.12f (exact 2/3)" % ms[K0], " monotone:", bool(np.all(np.diff(ms) > 0)))
with open("table.bin", "wb") as f: U.astype("f8").tofile(f); ms.astype("f8").tofile(f)
# (S): nodes for kappa>=0.03; derivative for 0<=kappa<=0.033, th<=25 degrees
c3hi = 0.597082518; k15 = K0 + 150
cosf = 1 / np.cos(np.radians(0.5)) + 1e-12
ok1 = all(max(U[i, j + 1], U[min(i + 1, 90), j + 1]) * cosf <= 0.597082517 + 0.7 * kaps[j] - 1e-9 for i in range(90) for j in range(K0 + 33, k15))
ok2 = all(max(U[i, K0 + 33], U[min(i + 1, 90), K0 + 33]) * cosf <= 0.597082517 - 1e-9 for i in range(25, 90))
say("(S) for 0.033<=kappa<=0.15 from the nodes:", ok1, "; for kappa<=0.033, th>=25 deg:", ok2)
a = arb("0.7"); worst = -1; allok = True; nk, nt = 66, 500
for i in range(nk):
    kap = (arb(i) * arb("0.0005")).union(arb(i + 1) * arb("0.0005"))
    for j in range(nt):
        th = (deg * 25 * j / nt).union(deg * 25 * (j + 1) / nt)
        g = C3 + a * kap; e = ends(g, kap, th)
        if e in (None, False): allok = False; say("undecided", i, j); continue
        s = slope_minus(g, kap, th, *e, a); allok &= bool(s < 0); worst = max(worst, float(s.mid()) + float(s.rad()))
say("(S) for kappa<=0.033, th<=25 deg: d/dkappa V* < 0 on all boxes:", allok, " largest upper bound %.4f" % worst)
say("time %.0f s" % (time.time() - t0)); log.close()
