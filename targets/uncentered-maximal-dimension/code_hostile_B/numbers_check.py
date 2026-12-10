"""Hostile auditor B: exact arithmetic behind the thresholds of Lemma B6 and the parameters of Corollary B11."""
from fractions import Fraction as Fr
import json

area = 16382
in_sum = Fr(8590395169, 524288)
cr_sum = Fr(17178021817, 1048576)
d_in = in_sum / area - 1
d_cr = cr_sum / area - 1
out = dict(delta_in=float(d_in), delta_cr=float(d_cr))


def ok(delta, R, n):                      # (1+delta)(1-256/R)^(n-2) > 1 ?
    return (1 + delta) * (1 - Fr(256) / R) ** (n - 2) > 1


for name, delta, stated in (("inside", d_in, Fr(256) / Fr(1757, 10 ** 7)), ("crossing", d_cr, Fr(256) / Fr(1454, 10 ** 8))):
    rows = []
    for n in (3, 4, 5, 10):
        R_stated = stated * (n - 2)
        lo, hi = Fr(1), R_stated * 2          # smallest R with ok(): bisection on integers
        lo_i, hi_i = 1, int(hi) + 1
        while hi_i - lo_i > 1:
            mid = (lo_i + hi_i) // 2
            if ok(delta, Fr(mid), n):
                hi_i = mid
            else:
                lo_i = mid
        rows.append(dict(n=n, stated_threshold=float(R_stated), smallest_integer_R_that_works=hi_i,
                         stated_threshold_suffices=bool(hi_i <= int(R_stated) + 1),
                         bernoulli_threshold=float(256 * (n - 2) * (1 + delta) / delta),
                         summary_1p5e6_suffices=bool(ok(delta, Fr(15 * 10 ** 5 * (n - 2)) + 1, n)) if name == "inside" else None))
    out[name + "_B6"] = rows

t, gam, dl = Fr(3, 4), Fr(1, 10 ** 6), Fr(1, 2 ** 40)
s0 = dl * (1 + gam) / (2 * t * gam)
fmax = Fr(13323, 10000)
rho_max = t * Fr(13324, 10000) / (1 + gam)
layer = 520 * s0 + 8 * s0 ** 2
E_lb = t * cr_sum / (1 + gam) - layer
out["B11"] = dict(s0=float(s0), s0_lt_7em7=bool(s0 < Fr(7, 10 ** 7)), rho_max_bound=float(rho_max),
                  layer_area=float(layer), layer_lt_4em4=bool(layer < Fr(4, 10 ** 4)),
                  E_lower_bound=float(E_lb), t_times_area=float(t * area), margin=float(E_lb - t * area),
                  stated_0_75x0_2218=float(t * (cr_sum / (1 + gam) - area)))
t_max = 1 / Fr(13324, 10000)
out["B11"]["largest_t_with_rho_le_1_given_fmax_1.3324"] = float(t_max * (1 + gam))
print(json.dumps(out, indent=1))
