# Compare G(t) = d log P(E_t)/d log t (zmc.c, equilibrium Monte Carlo in the space of zeros) with
#   pred = 2 sum_{k: lambda_k>lambda_m} (m-k)      (derivative of -T(t,m), finite-t form of the claim)
#   +-(p-q(p))^2 t^4, p=m/t^2                       (derivative of -Z_p t^4 at fixed m: leading order for alpha=2)
#   4b^2 (sign +-)                                  (derivative of -(2/3)|b|^3/t^2, b=m-t^2, leading order for t<<|b|<<t^2)
import sys, re, numpy as np
from bracket import loglam
from constants_check import q_of
def pred(t, m):
    K = int(8*t*t + 12*m + 100); k = np.arange(0, K+1, dtype=float)
    W = loglam(k, t) > loglam(float(m), t)
    return 2*(m-k[W]).sum(), int(W.sum())
rows = {}
for l in open(sys.argv[1] if len(sys.argv) > 1 else 'zmc_runs.txt'):
    g = re.match(r'Z m=(\d+) mode=(-?1) N=(\d+) t=([\d.]+) G=(-?[\d.]+) se=([\d.]+) meanin=([\d.]+).*drift=(\S+)', l)
    if g: rows.setdefault((int(g.group(1)), int(g.group(2))), []).append((float(g.group(4)), float(g.group(5)), float(g.group(6)), float(g.group(7)), g.group(8)))
allnodes = '--all' in sys.argv
print("  m   mode    t       b     b/t   |     G(MC)     se   |   pred    G/pred   | G/(p-q)^2t^4 |  +-4b^2   G/(+-4b^2)  | <n(t)>")
fin = {}
for (m, mode), L in rows.items():
    for i, (t, G, se, nin, dr) in enumerate(L):
        if not allnodes and i < len(L)-1: continue
        p, M = pred(t, m); b = m-t*t
        fin[(round(t, 3), m)] = (G, se)
        print(f"{m:5d}  {mode:2d}  {t:7.3f} {b:7.1f} {abs(b)/t:6.2f}   | {G:10.1f} {se:7.1f}  | {p:9.0f}  {G/p:7.4f}  |   {G/(np.sign(b)*float(m/t**2-q_of(m/t**2))**2*t**4):7.4f}    | {np.sign(b)*4*b*b:9.0f}  {G/(np.sign(b)*4*b*b):7.4f}     | {nin:.2f}")
print("\nsymmetrized over +-b:   t    b    b/t    (G_+ - G_-)/2 / (4 b^2)   se")
for (t, m) in sorted(fin):
    m2 = round(2*t*t-m)
    if m > t*t and abs(t-round(t)) < 1e-6 and (t, m2) in fin:
        b = m-t*t; a = (fin[(t, m)][0]-fin[(t, m2)][0])/2; s = np.hypot(fin[(t, m)][1], fin[(t, m2)][1])/2
        print(f"{t:26.1f} {b:6.0f} {b/t:6.2f}   {a/(4*b*b):10.4f}            {s/(4*b*b):.4f}")
