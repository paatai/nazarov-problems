"""Perturbed copies of the delta = 0.08, M = 256 body (exact decimal arithmetic), for negative tests of rigorous_defect.py.
P1: c_2 += 1e-60.   P2: c_256 += 1e-85.   P3: all free R-odd modes c_6, c_10, ..., c_254 set to 0 (c_2 kept).
P8: c_4 += 1e-3 (a gross perturbation of an R-even mode).
"""
from decimal import Decimal, getcontext

getcontext().prec = 400
src = "../../code_A/hp_gn_coeffs_d0.08_M256.txt"
rows = [ln.split() for ln in open(src) if ln.strip() and not ln.startswith("#")]
c = {int(k): Decimal(v) for k, v in rows}


def write(name, cc, note):
    with open(f"hp_gn_coeffs_{name}.txt", "w") as f:
        f.write(f"# perturbed copy of hp_gn_coeffs_d0.08_M256.txt: {note}\n")
        for k in sorted(cc):
            f.write(f"{k} {cc[k]}\n")


p = dict(c); p[2] += Decimal("1e-60"); write("P1", p, "c_2 += 1e-60")
p = dict(c); p[256] += Decimal("1e-85"); write("P2", p, "c_256 += 1e-85")
p = {k: (v if (k % 4 == 0 or k == 2) else Decimal(0)) for k, v in c.items()}; write("P3", p, "free R-odd modes c_6..c_254 set to 0")
p = dict(c); p[4] += Decimal("1e-3"); write("P8", p, "c_4 += 1e-3")
