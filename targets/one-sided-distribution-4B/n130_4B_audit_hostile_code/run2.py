# Curated by Paata Ivanisvili
# loss of the hidden amplitude for larger |E||S|: dyadic pieces, lattices, random pieces
import time, math, sys, random
from hidden import *
n = int(sys.argv[1]); R = math.sqrt(n/math.pi)
ms = [int(x) for x in sys.argv[2].split(",")]
pts = [(-x*.5, -xi*.5) for x in range(4, 22, 1) for xi in range(4, 22, 1) if math.hypot(x*.5, xi*.5) < R-1.3]
def go(name, E, S, ms):
    t = time.time(); T = Test(E, S, n); out = []
    for m in ms:
        h = T.hid(m, pts); v, p = max(zip(h, pts))
        out.append(f"m={m}: {m+math.log(v):6.2f} ({(m+math.log(v))/m:.3f}) at {p}")
    print(f"{name:34s} n={n} |E||S|={T.kappa:.4g}  loss: "+" | ".join(out)+f" [{time.time()-t:.0f}s]", flush=True)
cen = lambda xs, e: [(-x-e/2, -x+e/2) for x in xs]
dy = [2.0, 2.8, 4.0, 5.6, 7.9]
for e in (0.05, 0.1, 0.2, 0.3):
    go(f"dyadic 5x5, length {e}", cen(dy, e), cen(dy, e), ms)
for e in (0.05, 0.1, 0.2):
    lat = [k for k in range(2, 10)]
    go(f"unit lattice 8x8, length {e}", cen(lat, e), cen(lat, e), ms)
random.seed(5)
for e in (0.05, 0.1, 0.2):
    xs = sorted(random.uniform(2, 9) for _ in range(8)); ys = sorted(random.uniform(2, 9) for _ in range(8))
    go(f"random 8x8, length {e}", cen(xs, e), cen(ys, e), ms)
