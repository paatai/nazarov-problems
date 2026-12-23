# Curated by Paata Ivanisvili
"""A proof in ball arithmetic of the planar inequality M(0; sin th, cos th) <= c_3, 0 <= th <= pi/2 (d = 3), without the sheet.  Needs table.bin.
(a) 1 deg <= th <= 90 deg: from the table, max(U_i,U_{i+1})/cos(0.5 deg) < c_3.
(b) 0 <= th <= 1 deg: W(th)=V(phi_1(th),phi_2(th)) of Lemma 3 with g_0=c_3, kappa=0.  W(0)=0 by the definition of c_3, W is even, and W''<0 on [0,1 deg]
(Taylor coefficients with ball coefficients, python-flint arb_series)."""
import numpy as np
from flint import arb, arb_series, ctx
ctx.prec = 120; ctx.cap = 3
NK = 3601; U = np.fromfile("table.bin", count=91 * NK).reshape(91, NK); cosf = 1 / np.cos(np.radians(0.5)) + 1e-12
m = [max(U[i, 600], U[i + 1, 600]) * cosf for i in range(1, 90)]
print("Curated by Paata Ivanisvili"); print("(a) largest bound for th>=1 deg: %.9f < c_3:" % max(m), bool(max(m) < 0.597082517 - 1e-9))
# c_3 as a ball: 3(t-sin t cos t)=cos^3 t, c_3=(3/4)cos t
lo, hi = arb("0.6"), arb("0.7"); F = lambda t: 3 * (t - t.sin() * t.cos()) - t.cos() ** 3
for _ in range(100):
    mid = arb(((lo + hi) / 2).mid())
    if F(mid) < 0: lo = mid
    elif F(mid) > 0: hi = mid
    else: break
c3 = (lo.union(hi)).cos() * 3 / 4; print("c_3 =", c3.str(20))


def W(th):
    """th: power series with ball coefficients"""
    s, c = th.sin(), th.cos(); f2 = th + ((4 * c3 - s) / 3).acos(); f1 = th - ((4 * c3 + s) / 3).acos()

    def P(f):
        a, b = f.sin(), f.cos(); a2 = a * a
        return s / 2 * (a2 * a2 / 4) + c * (f / 8 - (4 * f).sin() / 32) - c3 * (a2 * a / 3)

    def ch(x0, f, sg):
        d = f.sin() - x0; r = f.cos()
        return sg * r * r * (s / 2 * (arb(x0) * x0 / 2 + 2 * x0 * d / 3 + d * d / 4) + c * r * (arb(x0) / 3 + d / 4) - c3 * (arb(x0) / 2 + d / 3))
    return ch(1, f2, 1) + P(f2) - P(f1) + ch(-1, f1, -1)


w0 = W(arb_series([arb(0), 1])); print("W(0), W'(0), W''(0)/2 =", [w0[i].str(8) for i in range(3)])
deg = arb.pi() / 180; ok = True; worst = -9
for j in range(40):
    b = W(arb_series([(deg * j / 40).union(deg * (j + 1) / 40), 1]))[2]; ok &= bool(b < 0); worst = max(worst, float(b.mid()) + float(b.rad()))
print("(b) W''/2 < 0 on [0,1 deg]:", ok, "largest upper bound %.4f" % worst)
