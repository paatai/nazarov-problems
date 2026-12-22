# log P{n(r)>=m} (<=m) by integrating the exact derivative G(t) = d log P(E_t)/d log t measured by zmc.c
# (start: a radius where P(E_t) = 1 up to e^{-10}); comparison with split.c, with T(r,m) and with Z_p r^4.
import sys, re, numpy as np
from scipy.interpolate import PchipInterpolator
from bracket import loglam
from constants_check import Z_closed
def T(r, m):
    k = np.arange(0, int(8*r*r+12*m+100)+1, dtype=float); return np.maximum(loglam(k, r)-loglam(float(m), r), 0).sum()
rows = {}
for fn in sys.argv[1:]:
    for l in open(fn):
        g = re.match(r'Z m=(\d+) mode=(-?1) N=(\d+) t=([\d.]+) G=(-?[\d.]+) se=([\d.]+)', l)
        if g: rows.setdefault((int(g.group(1)), int(g.group(2)), int(g.group(3))), []).append((float(g.group(4)), float(g.group(5)), float(g.group(6))))
for (m, mode, N), L in rows.items():
    a = np.array(sorted(L)); x = np.log(a[:, 0]); r = a[0, 0] if mode > 0 else a[-1, 0]
    f = PchipInterpolator(x, a[:, 1]); I = f.integrate(x[0], x[-1])
    err = np.sqrt(np.sum((np.gradient(x)*a[:, 2])**2))
    start = 0.0 if mode > 0 else -a[0, 0]**2*(1 if m == 0 else 0)          # hole: log P{n(t)=0} = -t^2(1+o(1)) for small t
    lp = start - mode*I
    p = m/r**2; Z = float(Z_closed(p))*r**4
    print(f"event n({r:g}) {'>=' if mode>0 else '<='} {m}: log P = {lp:.2f} +- {err:.2f} (statistical);  -logP/T = {-lp/T(r,m):.4f};  -logP/(Z_p r^4) = {-lp/Z:.4f};  T/(Z_p r^4) = {T(r,m)/Z:.4f}")
