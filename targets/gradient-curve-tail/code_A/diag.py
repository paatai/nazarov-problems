"""Per-section diagnostics of the spiral crest (evidence only). Usage: python3 diag.py gap rho_in rho_out v.
Scans the full window |y| <= gap/2, so a shallower neighbouring turn can win the argmax; run_checks.py uses |y| <= 0.6."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from spiral import Spiral

args = [float(a) for a in sys.argv[1:]]
gap, rho_in, rho_out, v = (args + [3.5, 6.0, 20.0, 0.05][len(args):])[:4]
sp = Spiral(gap=gap, rho_in=rho_in, rho_out=rho_out, v=v)


def section(i, ny=81):
    t = sp.tang[i]
    n = 1j * t
    ys = np.linspace(-gap / 2, gap / 2, ny)
    Us = np.array([sp.U(sp.p[i] + y * n) for y in ys])
    j = int(np.argmax(Us))
    zc = sp.p[i] + ys[j] * n
    q = gap / 4
    gp, _ = sp.grad(zc + q * n)
    gm, _ = sp.grad(zc - q * n)
    tt = [np.real(-sp.grad(zc + y * n)[0] * np.conj(t)) for y in np.linspace(-q, q, 9)]
    return ys[j], np.real(-gp * np.conj(n)), np.real(gm * np.conj(n)), min(tt), max(tt), Us


bad = 0
for i in np.linspace(np.searchsorted(sp.s, 4.0), np.searchsorted(sp.s, sp.L - 4.0), 160).astype(int):
    ystar, Np, Nm, tmin, tmax, Us = section(i)
    ok = Np >= 1 and Nm >= 1 and v / 2 <= tmin and tmax <= 2 * v
    if not ok:
        bad += 1
        if bad <= 25:
            print(f"s={sp.s[i]:6.1f} |p|={abs(sp.p[i]):5.2f} y*={ystar:+.3f} Np={Np:+.2f} Nm={Nm:+.2f} "
                  f"tan=[{tmin:+.3f},{tmax:+.3f}] U(y*)={Us.max():+.2f} U(0)={Us[len(Us)//2]:+.2f} expect={-v*sp.s[i]+0.919:+.2f}")
print("bad sections:", bad, "of 160")
