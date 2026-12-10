"""Exact rational checks of the constants used in Section 5 of the paper (Theorem C, Remark 5.5, Section 5.2)."""
from fractions import Fraction as Fr

D = 2 ** 20
V = 16382
I_in = Fr(17180790338, D)
I_cr = Fr(17178021817, D)
ex_in = I_in - V
ex_cr = I_cr - V
W = Fr(698525, 2 ** 19)
checks = []


def chk(name, cond, val=None):
    checks.append((name, bool(cond)))
    print(f"{'OK ' if cond else 'BAD'} {name}" + (f"   [{val}]" if val is not None else ""))


chk("int w = 8590395169/2^19", I_in == Fr(8590395169, 2 ** 19), I_in)
chk("excess inside = 1509153/2^19", ex_in == Fr(1509153, 2 ** 19), f"{float(ex_in):.12f}")
chk("excess crossing = 249785/2^20", ex_cr == Fr(249785, 2 ** 20), f"{float(ex_cr):.12f}")
chk("1509153/2^19 > 2.878", ex_in > Fr(2878, 1000))
chk("249785/2^20 > 0.2382", ex_cr > Fr(2382, 10000))
d_in = ex_in / V
d_cr = ex_cr / V
chk("relative excess inside ~ 1.7571e-4", abs(d_in - Fr(17571, 10 ** 8)) < Fr(1, 10 ** 8), f"{float(d_in):.8e}")
chk("int f/|V| > 1 + 1.4541e-5", d_cr > Fr(14541, 10 ** 9), f"{float(d_cr):.8e}")
chk("relative excess crossing ~ 1.4541176e-5", abs(d_cr - Fr(14541176, 10 ** 12)) < Fr(1, 10 ** 12))
# Remark 5.5: L > 2Dk(1+delta)/delta with D = 128
thr_in = 256 * (1 + d_in) / d_in
thr_cr = 256 * (1 + d_cr) / d_cr
chk("inside threshold 256(1+d)/d <= 1.4573e6", thr_in <= 1457300, f"{float(thr_in):.2f}")
chk("inside threshold > 1.4572e6 (stated value not too generous)", thr_in > 1457200)
chk("1.5e6 > inside threshold", 1500000 > thr_in)
chk("crossing threshold <= 1.7606e7", thr_cr <= 17606000, f"{float(thr_cr):.2f}")
chk("crossing threshold > 1.7605e7", thr_cr > 17605000)
# the old (v1-hostile m1) issue: 256/delta alone is too small
chk("256/d_in < 256(1+d_in)/d_in (Bernoulli needs the (1+d) factor)", 256 / d_in < thr_in, f"{float(256 / d_in):.2f}")
# Section 5.2
chk("1/16382 < 6.105e-5", Fr(1, V) < Fr(6105, 10 ** 8), f"{float(Fr(1, V)):.6e}")
# Theorem C(c), polycube
S = 385 * V + 128 ** 2
chk("|S_*| = 6323454", S == 6323454)
exS = 129 * ex_cr
chk("129 * 249785/2^20 > 30.72", exS > Fr(3072, 100), f"{float(exS):.6f}")
chk("30.72/6323454 > 4.85e-6", Fr(3072, 100) / S > Fr(485, 10 ** 8), f"{float(Fr(3072, 100) / S):.6e}")
chk("exact polycube excess ratio > 4.85e-6", exS / S > Fr(485, 10 ** 8), f"{float(exS / S):.6e}")
chk("Y=[128,257]: |Y| = 129, dist(Y, R minus (0,385)) = 128", (257 - 128 == 129) and min(128 - 0, 385 - 257) == 128)
# Theorem C(e)
chk("W = max f = 698525/2^19, (3/4) W <= 1", Fr(3, 4) * W <= 1, f"{float(W):.6f}")
chk("1/W = 0.750564...", abs(1 / W - Fr(750564, 10 ** 6)) < Fr(1, 10 ** 6), f"{float(1 / W):.8f}")
chk("1/W > 0.7505 and 1/W < 0.7506", Fr(7505, 10 ** 4) < 1 / W < Fr(7506, 10 ** 4))
kappa = Fr(1, 10 ** 6)
D0 = Fr(1, 2 ** 14)
chk("D0 + eps < 1e-4 (eps <= (3/4) kappa D0 / 24)", D0 + Fr(3, 4) * kappa * D0 / 24 < Fr(1, 10 ** 4))
r = Fr(1, 10 ** 4)
chk("512 r + 2((1+2r)^2 - 1) <= 522 r at r = 1e-4", 512 * r + 2 * ((1 + 2 * r) ** 2 - 1) <= 522 * r)
chk("... and for r = 1/4 (8 r^2 <= 2 r)", 512 * Fr(1, 4) + 2 * ((1 + Fr(1, 2)) ** 2 - 1) <= 522 * Fr(1, 4))
Emeas = (1 - kappa) * (I_cr - 522 * r * W)
chk("(1-kappa)(int f - 522e-4 W) >= 16382.152", Emeas >= Fr(16382152, 1000), f"{float(Emeas):.6f}")
chk("16382/16382.152 <= 1 - 9.2e-6", Fr(V) / Fr(16382152, 1000) <= 1 - Fr(92, 10 ** 7),
    f"1 - {float(1 - Fr(V) / Fr(16382152, 1000)):.6e}")
chk("1 - 9.2e-6 < 1 - 9e-6 (room for the factor (1+2l/L)^(n-2))", 1 - Fr(92, 10 ** 7) < 1 - Fr(9, 10 ** 6))
chk("1/(1-9e-6) - 1 < 1.454e-5 (indicator constant from C(e) is weaker than 1+1.454e-5)",
    1 / (1 - Fr(9, 10 ** 6)) - 1 < Fr(1454, 10 ** 8), f"{float(1 / (1 - Fr(9, 10 ** 6)) - 1):.6e}")
# V(96,12,1)
ex96 = Fr(603894075, 2 ** 16) - 9214
chk("V(96,12,1): 603894075/2^16 - 9214 = 0.6923...", abs(ex96 - Fr(6923, 10 ** 4)) < Fr(1, 10 ** 4), f"{float(ex96):.6f}")
print(f"\n{sum(ok for _, ok in checks)} of {len(checks)} checks OK")
