# Curated by Paata Ivanisvili
import time, math, sys
from hidden import *
flint.ctx.threads = 8
n = int(sys.argv[1]); R = math.sqrt(n/math.pi)
pts = [(-x, -xi) for x in (2, 3, 4, 5, 6, 7, 8) for xi in (2, 3, 4, 5, 6, 7, 8) if math.hypot(x, xi) < R-1.3]
def go(name, E, S, ms):
    t = time.time(); T = Test(E, S, n)
    for m in ms:
        h = T.hid(m, pts)
        w = [(v, p) for v, p in zip(h, pts)]
        v, p = max(w)
        print(f"{name:28s} n={n} |E||S|={T.kappa:.4g} m={m:3d} max hid={v:.3e} at {p}  log(1/hid)={-math.log(v):.2f} loss={m+math.log(v):.2f} loss/m={(m+math.log(v))/m:.3f}  [{time.time()-t:.0f}s]", flush=True)
ms = [int(x) for x in sys.argv[2].split(",")]
go("empty", [], [], ms)
go("one interval each, 0.1", [(-3.1, -3.0)], [(-3.1, -3.0)], ms)
go("four each, 0.05", [(-x-.05, -x) for x in (2.2, 3.1, 4.4, 6.2)], [(-x-.05, -x) for x in (2.2, 3.1, 4.4, 6.2)], ms)
